#!/usr/bin/env python3
"""Send approved outreach emails from tracker/leads.csv. DRY RUN by default.

Safety rules baked in:
  * Dry run is the default. A real send needs --send AND --approve-hash <hash printed by the dry run>,
    so only the exact batch you previewed can go out.
  * Only rows with status=approved, a draft_subject/draft_body and a contact_email are considered.
  * Skips opt_out=TRUE rows, rows already contacted (for openers), duplicate email addresses, and bad addresses.
  * Daily cap: warm-up ramp (5 -> 10 -> 15 -> 20 -> DAILY_LIMIT) counted from your first logged send,
    never above HARD_CAP (30). Counts openers + follow-ups together.
  * Random delay between sends. Footer (name, postal address, opt-out line) is appended automatically.
  * Logs every send to logs/send_log.csv and writes results back to the leads CSV, then schedules the follow-up.
  * Passwords/tokens come from .env / scripts/token.json (gitignored). Never put them in code or the repo.

Usage:
  python scripts/send_emails.py                       # preview (dry run) -> prints batch + hash
  python scripts/send_emails.py --send --approve-hash 1a2b3c4d5e6f
  python scripts/send_emails.py --auth                # one-time Gmail API OAuth sign-in
  python scripts/send_emails.py --opt-out jamie@example.com   # record an unsubscribe immediately
  python scripts/send_emails.py --test-to you@gmail.com       # send ONE test email to yourself
"""
import argparse
import base64
import csv
import datetime as dt
import hashlib
import os
import random
import re
import smtplib
import ssl
import sys
import time
from email.message import EmailMessage
from email.utils import formatdate, make_msgid

from common import LOG_DIR, ROOT, is_true, load_env, read_leads, write_leads

HARD_CAP = 30
FOLLOWUP_DAYS = {  # days after the previous touch, by venue_type (matches templates/STYLE_GUIDE.md)
    "nightclubs": [7, 14, 28],
    "bars-lounges": [7, 14, 28],
    "promoters-collectives": [7, 14, 28],
    "festivals": [14, 30],
    "corporate-planners": [7, 14, 30],
    "private-wedding-planners": [7, 14, 30],
    "breweries-restaurants": [7, 14, 28],
    "fellow-djs": [10],
}
REVISIT_DAYS = 90
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
KINDS = ["opener", "followup_1", "followup_2", "followup_3"]
SCOPES_SEND = ["https://www.googleapis.com/auth/gmail.send"]


# ----------------------------------------------------------------------------- helpers
def today():
    return dt.date.today()


def warmup_cap(first_send_date, daily_limit):
    daily_limit = min(daily_limit, HARD_CAP)
    if first_send_date is None:
        return min(5, daily_limit)
    age = (today() - first_send_date).days
    ramp = 5 if age < 7 else 10 if age < 14 else 15 if age < 21 else 20 if age < 28 else daily_limit
    return min(ramp, daily_limit)


def read_log():
    path = LOG_DIR / "send_log.csv"
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def append_log(entry):
    LOG_DIR.mkdir(exist_ok=True)
    path = LOG_DIR / "send_log.csv"
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["timestamp", "lead_id", "to", "kind", "subject", "provider", "result"])
        if new:
            w.writeheader()
        w.writerow(entry)


def sent_today(log):
    t = today().isoformat()
    return sum(1 for r in log if r["timestamp"].startswith(t) and r["result"] == "sent")


def first_send_date(log):
    ds = [r["timestamp"][:10] for r in log if r["result"] == "sent"]
    return dt.date.fromisoformat(min(ds)) if ds else None


def footer():
    name = os.environ.get("SENDER_NAME", "")
    addr = os.environ.get("SENDER_POSTAL_ADDRESS", "").strip()
    opt = os.environ.get("OPT_OUT_LINE", 'Not interested? Reply "no thanks" and I won\'t email again.')
    sig = os.environ.get("SIGNATURE", "")
    parts = []
    if sig:
        parts.append(sig)
    parts.append("\n".join(x for x in [name, addr] if x))
    parts.append(opt)
    return "\n\n" + "\n\n".join(p for p in parts if p)


def validate_environment(need_send):
    problems = []
    if not os.environ.get("SENDER_EMAIL"):
        problems.append("SENDER_EMAIL missing in .env")
    addr = os.environ.get("SENDER_POSTAL_ADDRESS", "").strip()
    if not addr or "{{" in addr:
        problems.append("SENDER_POSTAL_ADDRESS missing in .env (CAN-SPAM requires a valid physical postal address)")
    if need_send:
        prov = os.environ.get("SEND_PROVIDER", "smtp")
        if prov == "smtp" and not (os.environ.get("SMTP_USER") and os.environ.get("SMTP_APP_PASSWORD")):
            problems.append("SMTP_USER / SMTP_APP_PASSWORD missing in .env")
    return problems


def eligible(rows):
    """Return (batch, skipped[(lead_id, reason)])."""
    batch, skipped, seen = [], [], set()
    contacted = {(r.get("contact_email") or "").lower() for r in rows
                 if int(r.get("touch_count") or 0) > 0}
    optouts = {(r.get("contact_email") or "").lower() for r in rows if is_true(r.get("opt_out"))}
    for r in rows:
        if r.get("status") != "approved":
            continue
        lid, email = r["lead_id"], (r.get("contact_email") or "").strip().lower()
        kind = r.get("draft_kind") or "opener"
        if kind not in KINDS:
            skipped.append((lid, f"unknown draft_kind {kind!r}"))
        elif is_true(r.get("opt_out")) or email in optouts:
            skipped.append((lid, "opted out"))
        elif not EMAIL_RE.match(email):
            skipped.append((lid, "missing/invalid email"))
        elif not r.get("draft_subject", "").strip() and kind == "opener":
            skipped.append((lid, "no draft_subject"))
        elif not r.get("draft_body", "").strip():
            skipped.append((lid, "no draft_body"))
        elif "{{" in r.get("draft_body", "") + r.get("draft_subject", ""):
            skipped.append((lid, "unresolved {{placeholder}} in draft"))
        elif kind == "opener" and (int(r.get("touch_count") or 0) > 0 or email in contacted):
            skipped.append((lid, "already contacted"))
        elif kind != "opener" and not r.get("message_id"):
            skipped.append((lid, "follow-up but no original message_id (was the opener sent by this script?)"))
        elif email in seen:
            skipped.append((lid, "duplicate address in this batch"))
        else:
            seen.add(email)
            batch.append(r)
    return batch, skipped


def build_message(row, kind):
    msg = EmailMessage()
    sender_name, sender_email = os.environ.get("SENDER_NAME", ""), os.environ["SENDER_EMAIL"]
    msg["From"] = f'"{sender_name}" <{sender_email}>' if sender_name else sender_email
    msg["To"] = row["contact_email"].strip()
    if kind == "opener":
        msg["Subject"] = row["draft_subject"].strip()
    else:  # genuine reply in the same thread (headers below), so "Re:" is honest
        base = row.get("thread_subject") or row.get("draft_subject") or ""
        msg["Subject"] = base if base.lower().startswith("re:") else f"Re: {base}"
        msg["In-Reply-To"] = row["message_id"]
        msg["References"] = row["message_id"]
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain=sender_email.split("@")[-1])
    msg["List-Unsubscribe"] = f"<mailto:{sender_email}?subject=unsubscribe>"
    body = row["draft_body"].strip()
    addr = os.environ.get("SENDER_POSTAL_ADDRESS", "").strip()
    if addr and addr not in body:
        body += footer()
    msg.set_content(body)
    return msg


def batch_hash(batch):
    h = hashlib.sha256()
    for r in batch:
        h.update("|".join([r["lead_id"], r["contact_email"], r.get("draft_subject", ""), r["draft_body"]]).encode())
    return h.hexdigest()[:12]


# ----------------------------------------------------------------------------- providers
class SmtpSender:
    name = "smtp"

    def __init__(self):
        self.host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
        self.port = int(os.environ.get("SMTP_PORT", "465"))
        self.user = os.environ["SMTP_USER"]
        self.pw = os.environ["SMTP_APP_PASSWORD"]
        self.server = None

    def connect(self):
        if os.environ.get("SMTP_SSL", "1") == "0":
            self.server = smtplib.SMTP(self.host, self.port)
            if os.environ.get("SMTP_STARTTLS", "0") == "1":
                self.server.starttls(context=ssl.create_default_context())
        else:
            self.server = smtplib.SMTP_SSL(self.host, self.port, context=ssl.create_default_context())
        if self.user and self.pw and os.environ.get("SMTP_NOAUTH") != "1":
            self.server.login(self.user, self.pw)

    def send(self, msg):
        self.server.send_message(msg)
        return {"message_id": msg["Message-ID"], "thread_id": ""}

    def close(self):
        if self.server:
            self.server.quit()


class GmailApiSender:
    name = "gmail_api"

    def __init__(self):
        self.service = None

    def connect(self):
        self.service = gmail_service(SCOPES_SEND)

    def send(self, msg):
        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
        res = self.service.users().messages().send(userId="me", body={"raw": raw}).execute()
        return {"message_id": msg["Message-ID"], "thread_id": res.get("threadId", "")}

    def close(self):
        pass


def gmail_service(scopes):
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("Gmail API option needs: pip install -r scripts/requirements.txt")
    cred_file = ROOT / os.environ.get("GMAIL_CREDENTIALS_FILE", "scripts/credentials.json")
    token_file = ROOT / os.environ.get("GMAIL_TOKEN_FILE", "scripts/token.json")
    creds = None
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), scopes)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not cred_file.exists():
                sys.exit(f"Missing {cred_file}. Follow the Gmail API steps in docs/GMAIL_SETUP.md")
            creds = InstalledAppFlow.from_client_secrets_file(str(cred_file), scopes).run_local_server(port=0)
        token_file.write_text(creds.to_json())
        os.chmod(token_file, 0o600)
    return build("gmail", "v1", credentials=creds)


def make_sender():
    prov = os.environ.get("SEND_PROVIDER", "smtp")
    return GmailApiSender() if prov == "gmail_api" else SmtpSender()


# ----------------------------------------------------------------------------- scheduling
def schedule_next(row, kind):
    vtype = row.get("venue_type", "")
    cadence = FOLLOWUP_DAYS.get(vtype, [7, 14, 28])
    n = int(row["touch_count"])  # touches sent so far, including this one
    idx = n - 1  # index of the gap that follows this touch
    if idx < len(cadence):
        row["next_followup_date"] = (today() + dt.timedelta(days=cadence[idx])).isoformat()
        row["next_action"] = f"followup_{n} due (draft it, get approval)"
        row["status"] = "sent"
    else:
        row["next_followup_date"] = ""
        row["status"] = "no_response_paused"
        row["revisit_date"] = (today() + dt.timedelta(days=REVISIT_DAYS)).isoformat()
        row["next_action"] = "Paused. Re-approach only with something new."


def mark_due_followups(rows):
    """Flag sent leads whose follow-up date has arrived. Never sends anything."""
    n = 0
    for r in rows:
        if r.get("status") == "sent" and r.get("next_followup_date") and not is_true(r.get("opt_out")):
            if r["next_followup_date"] <= today().isoformat():
                r["status"] = "followup_due"
                n += 1
    return n


# ----------------------------------------------------------------------------- commands
def cmd_opt_out(email):
    rows, fields = read_leads()
    hit = 0
    for r in rows:
        if (r.get("contact_email") or "").strip().lower() == email.strip().lower():
            r.update({"opt_out": "TRUE", "opt_out_date": today().isoformat(), "status": "opted_out",
                      "next_followup_date": "", "next_action": "NEVER contact again"})
            hit += 1
    write_leads(rows, fields)
    print(f"Marked {hit} row(s) opted out for {email}.")


def cmd_test(to):
    problems = validate_environment(True)
    if problems:
        sys.exit("Fix first:\n- " + "\n- ".join(problems))
    row = {"contact_email": to, "draft_subject": "Test from your DJ booking engine",
           "draft_body": "This is a test email to yourself. If you can read this and the footer below, sending works."}
    msg = build_message(row, "opener")
    s = make_sender()
    s.connect()
    s.send(msg)
    s.close()
    print(f"Test email sent to {to}. Check the inbox AND spam folder, and that the footer looks right.")


def main():
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default=None, help="leads CSV (default tracker/leads.csv)")
    ap.add_argument("--send", action="store_true", help="actually send (also needs --approve-hash)")
    ap.add_argument("--approve-hash", default=None, help="hash printed by the dry-run preview of this exact batch")
    ap.add_argument("--limit", type=int, default=None, help="send at most N this run")
    ap.add_argument("--auth", action="store_true", help="one-time Gmail API OAuth sign-in")
    ap.add_argument("--opt-out", metavar="EMAIL", help="mark an address as opted out right now")
    ap.add_argument("--test-to", metavar="EMAIL", help="send a single test email to yourself")
    args = ap.parse_args()

    if args.auth:
        gmail_service(SCOPES_SEND)
        print("Gmail API authorized. Token saved to scripts/token.json (gitignored).")
        return
    if args.opt_out:
        return cmd_opt_out(args.opt_out)
    if args.test_to:
        return cmd_test(args.test_to)

    problems = validate_environment(args.send)
    if problems:
        sys.exit("Fix these first:\n- " + "\n- ".join(problems))

    rows, fields = read_leads(args.csv)
    due = mark_due_followups(rows)
    if due:
        write_leads(rows, fields, args.csv)
        print(f"{due} lead(s) have a follow-up due. Draft them (render_drafts.py --kind followup_N --statuses followup_due), review, approve.\n")

    log = read_log()
    daily_limit = int(os.environ.get("DAILY_LIMIT", "25"))
    cap = warmup_cap(first_send_date(log), daily_limit)
    remaining = max(0, cap - sent_today(log))
    if args.limit is not None:
        remaining = min(remaining, args.limit)

    batch, skipped = eligible(rows)
    for lid, why in skipped:
        print(f"  skip {lid}: {why}")
    batch = batch[:remaining]
    print(f"\nDaily cap today: {cap} (already sent today: {sent_today(log)}, hard cap {HARD_CAP}). "
          f"Batch size: {len(batch)}")
    if not batch:
        print("Nothing to send. (Need status=approved rows within today's cap.)")
        return

    h = batch_hash(batch)
    print("\n================ PREVIEW (nothing sent yet) ================")
    for r in batch:
        kind = r.get("draft_kind") or "opener"
        msg = build_message(r, kind)
        print(f"\n--- {r['lead_id']} | {kind} | {r.get('venue_type')} ---")
        print(f"To: {msg['To']}\nSubject: {msg['Subject']}\n\n{msg.get_content().strip()}")
    print("\n============================================================")
    print(f"Batch hash: {h}")

    if not args.send:
        print("\nDRY RUN. To send exactly this batch:\n"
              f"  python scripts/send_emails.py --send --approve-hash {h}")
        return
    if args.approve_hash != h:
        sys.exit("Refusing to send: --approve-hash does not match this batch. Re-run the preview, read it, "
                 "and use the new hash (the batch changed or no hash was given).")

    sender = make_sender()
    sender.connect()
    mn, mx = int(os.environ.get("MIN_DELAY_SECONDS", "60")), int(os.environ.get("MAX_DELAY_SECONDS", "240"))
    sent = 0
    try:
        for i, r in enumerate(batch):
            kind = r.get("draft_kind") or "opener"
            msg = build_message(r, kind)
            try:
                info = sender.send(msg)
                result = "sent"
            except Exception as e:  # keep going; record failure, no retries that could double-send
                print(f"  FAILED {r['lead_id']}: {e}")
                info, result = {}, f"failed: {e}"
            append_log({"timestamp": dt.datetime.now().isoformat(timespec="seconds"), "lead_id": r["lead_id"],
                        "to": r["contact_email"], "kind": kind, "subject": msg["Subject"],
                        "provider": sender.name, "result": result})
            if result != "sent":
                r["notes"] = (r.get("notes", "") + f" | send failed {today()}").strip(" |")
                continue
            sent += 1
            r["touch_count"] = str(int(r.get("touch_count") or 0) + 1)
            r["last_contact_date"] = today().isoformat()
            if kind == "opener":
                r["first_contact_date"] = today().isoformat()
                r["thread_subject"] = msg["Subject"]
                r["message_id"] = info["message_id"]
                r["thread_id"] = info.get("thread_id", "")
            schedule_next(r, kind)
            r["draft_kind"] = r["draft_subject"] = r["draft_body"] = ""
            write_leads(rows, fields, args.csv)  # save after each send: crash-safe, no double sends
            print(f"  sent {r['lead_id']} -> {r['contact_email']}")
            if i < len(batch) - 1:
                delay = random.randint(mn, mx)
                print(f"  waiting {delay}s ...")
                time.sleep(delay)
    finally:
        sender.close()
    print(f"\nDone. Sent {sent}/{len(batch)}. Logged to logs/send_log.csv. Run check_replies.py before the next batch.")


if __name__ == "__main__":
    main()
