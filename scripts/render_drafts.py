#!/usr/bin/env python3
"""Fill the templates for each lead from profile/dj_profile.yaml + the lead's CSV row.

For every lead whose status is in --statuses (default: qualified), pick the template folder from `venue_type`,
render subject + body, and write them into draft_subject / draft_body with status=drafted.
Rows with unresolved {{placeholders}} are NOT marked drafted; they are reported so you can fill the gap.
Nothing is sent. Standard library only.

Usage:
  python scripts/render_drafts.py                       # render leads with status=qualified (opener)
  python scripts/render_drafts.py --kind followup_1 --statuses followup_due
  python scripts/render_drafts.py --lead L0007 --kind opener --subject-index 1
"""
import argparse
import datetime as dt
import re
import sys

from common import TEMPLATES_DIR, load_profile, read_leads, write_leads, parse_extra_vars

KIND_FILE = {
    "opener": "01_opener.md",
    "followup_1": "02_followup_1.md",
    "followup_2": "03_followup_2.md",
    "followup_3": "04_followup_3_final.md",
    "dm": "05_instagram_dm.md",
}
PLACEHOLDER = re.compile(r"\{\{\s*([a-zA-Z0-9_]+)\s*\}\}")
FOOTER_MARK = "+ `"  # template footer notes are outside code blocks, so never rendered


def parse_template(path):
    text = path.read_text(encoding="utf-8")
    subjects = []
    m = re.search(r"\*\*Subject options\*\*\n((?:- .*\n)+)", text)
    if m:
        subjects = [s[2:].strip() for s in m.group(1).strip().splitlines()]
    blocks = re.findall(r"```\n(.*?)\n```", text, flags=re.S)
    return subjects, blocks


def build_context(profile, row):
    ctx = dict(profile)
    name = (row.get("contact_name") or "").strip()
    ctx.update({
        "contact_first_name": name.split()[0] if name else "there",
        "venue_name": row.get("venue_or_org_name", ""),
        "night_name": row.get("night_or_event_name", "") or row.get("venue_or_org_name", ""),
        "personal_hook": row.get("personalization_hook", ""),
        "city": row.get("city", "") or profile.get("home_city", ""),
        "first_contact_date": row.get("first_contact_date", ""),
        "festival_name": row.get("venue_or_org_name", ""),
        "company_name": row.get("venue_or_org_name", ""),
        "promoter_name": row.get("venue_or_org_name", ""),
        "other_artist": name or row.get("venue_or_org_name", ""),
        "year": str(dt.date.today().year + (1 if dt.date.today().month >= 9 else 0)),
        "next_year": str(dt.date.today().year + 1),
        "ig_handle": profile.get("instagram_handle", ""),
        "epk_link": profile.get("epk_link", ""),
        "mix_link": profile.get("mix_link", ""),
        "recent_gig": profile.get("recent_gig", ""),
        "phone": profile.get("phone", ""),
        "booking_email": profile.get("booking_email", ""),
        "insurance_clause": profile.get("insurance_clause", ""),
    })
    genre = (profile.get("primary_genre") or "").strip()
    if genre:
        ctx["primary_genre"] = genre.lower()
        ctx["a_genre_dj"] = f"{'an' if genre[0].lower() in 'aeiou' else 'a'} {genre.lower()} DJ"
    ctx.update(parse_extra_vars(row.get("extra_vars", "")))
    return ctx


def fill(text, ctx):
    missing = set()

    def sub(m):
        key = m.group(1)
        val = ctx.get(key)
        if val is None or (val == "" and key != "insurance_clause"):
            missing.add(key)
            return m.group(0)
        return val

    return PLACEHOLDER.sub(sub, text), missing


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--kind", default="opener", choices=[k for k in KIND_FILE if k != "dm"])
    ap.add_argument("--statuses", default="qualified", help="comma list of statuses to render")
    ap.add_argument("--lead", default=None, help="render only this lead_id")
    ap.add_argument("--subject-index", type=int, default=0, help="which subject option to use (0 = first)")
    args = ap.parse_args()

    profile = load_profile()
    if not profile:
        sys.exit("No profile/dj_profile.yaml found. Run the interview in START_HERE.md first.")
    rows, fields = read_leads(args.csv)
    statuses = {s.strip() for s in args.statuses.split(",")}
    done = problems = 0
    for row in rows:
        if args.lead and row["lead_id"] != args.lead:
            continue
        if not args.lead and row.get("status") not in statuses:
            continue
        vtype = (row.get("venue_type") or "").strip()
        tpl = TEMPLATES_DIR / vtype / KIND_FILE[args.kind]
        if not tpl.exists():
            print(f"[{row['lead_id']}] no template folder for venue_type={vtype!r}; fix venue_type")
            problems += 1
            continue
        subjects, blocks = parse_template(tpl)
        if not blocks:
            print(f"[{row['lead_id']}] template has no body block: {tpl}")
            problems += 1
            continue
        ctx = build_context(profile, row)
        body, miss_b = fill(blocks[0], ctx)
        subject, miss_s = "", set()
        if args.kind == "opener":
            if not subjects:
                print(f"[{row['lead_id']}] opener template missing subject options")
                problems += 1
                continue
            idx = min(args.subject_index, len(subjects) - 1)
            subject, miss_s = fill(subjects[idx], ctx)
        missing = miss_b | miss_s
        if missing:
            print(f"[{row['lead_id']}] NOT drafted, missing values: {', '.join(sorted(missing))}")
            problems += 1
            continue
        row.update({
            "draft_kind": args.kind,
            "draft_subject": subject,
            "draft_body": body.strip(),
            "recommended_template": f"{vtype}/{KIND_FILE[args.kind][:-3]}",
            "status": "drafted",
        })
        done += 1
        print(f"[{row['lead_id']}] drafted {args.kind} ({vtype}) -> {row.get('contact_email')}")
    write_leads(rows, fields, args.csv)
    print(f"\nDrafted {done}; {problems} need attention. Review drafts, then set status=approved on the ones you approve.")


if __name__ == "__main__":
    main()
