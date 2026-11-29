#!/usr/bin/env python3
"""Look for replies from leads (IMAP, read-only) so you never follow up on someone who answered,
and catch unsubscribes. Standard library only. Uses the same app password as SMTP (IMAP must be enabled in Gmail).

What it does:
  * For each lead with status sent/followup_due/approved/drafted, search INBOX for mail FROM that address.
  * Found a reply  -> status=replied, next_followup_date cleared, snippet saved in reply_summary.
  * Reply contains stop words (unsubscribe, remove me, stop, no thanks, not interested, ...) -> opt_out=TRUE.
  * Prints each reply so a human reads it and decides the next step. It never answers for you.

Usage: python scripts/check_replies.py [--since 14]
"""
import argparse
import datetime as dt
import email
import imaplib
import os
import re
from email.header import decode_header, make_header

from common import is_true, load_env, read_leads, write_leads

STOP = re.compile(r"\b(unsubscribe|remove me|stop (emailing|email|contacting)|do not (contact|email)|don'?t (contact|email)|"
                  r"no thanks|no thank you|not interested|take me off|opt.?out)\b", re.I)
WATCH = {"sent", "followup_due", "approved", "drafted", "no_response_paused"}


def text_of(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                return part.get_payload(decode=True).decode(part.get_content_charset() or "utf-8", "replace")
        return ""
    return (msg.get_payload(decode=True) or b"").decode(msg.get_content_charset() or "utf-8", "replace")


def main():
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--since", type=int, default=30, help="look back N days")
    args = ap.parse_args()
    user, pw = os.environ.get("SMTP_USER"), os.environ.get("SMTP_APP_PASSWORD")
    if not (user and pw):
        raise SystemExit("Needs SMTP_USER and SMTP_APP_PASSWORD in .env. (With Gmail API only, check your inbox manually "
                         "or use your AI's Gmail connector, and record results with send_emails.py --opt-out.)")
    rows, fields = read_leads(args.csv)
    imap = imaplib.IMAP4_SSL(os.environ.get("IMAP_HOST", "imap.gmail.com"))
    imap.login(user, pw)
    imap.select("INBOX", readonly=True)
    since = (dt.date.today() - dt.timedelta(days=args.since)).strftime("%d-%b-%Y")
    found = 0
    for r in rows:
        addr = (r.get("contact_email") or "").strip()
        if not addr or r.get("status") not in WATCH or not r.get("first_contact_date"):
            continue
        typ, data = imap.search(None, f'(FROM "{addr}" SINCE {since})')
        if typ != "OK" or not data[0]:
            continue
        last = data[0].split()[-1]
        typ, msgdata = imap.fetch(last, "(RFC822)")
        msg = email.message_from_bytes(msgdata[0][1])
        subj = str(make_header(decode_header(msg.get("Subject", ""))))
        body = " ".join(text_of(msg).split())
        snippet = body[:300]
        found += 1
        r["reply_summary"] = f"{dt.date.today()}: {snippet}"
        r["next_followup_date"] = ""
        if STOP.search(body[:600]) and not is_true(r.get("opt_out")):
            r.update({"opt_out": "TRUE", "opt_out_date": dt.date.today().isoformat(), "status": "opted_out",
                      "next_action": "NEVER contact again"})
            flag = "OPT-OUT recorded"
        else:
            r["status"] = "replied"
            r["next_action"] = "HUMAN: read and respond"
            flag = "REPLY - needs you"
        print(f"[{r['lead_id']}] {addr} | {subj} | {flag}\n    {snippet}\n")
    imap.logout()
    write_leads(rows, fields, args.csv)
    print(f"{found} lead(s) replied. Spreadsheet updated. Read each reply yourself before responding.")


if __name__ == "__main__":
    main()
