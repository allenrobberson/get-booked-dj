"""Shared helpers: .env loading, flat-YAML profile loading, CSV read/write. Standard library only."""
import csv
import os
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEADS_CSV = ROOT / "tracker" / "leads.csv"
PROFILE_PATH = ROOT / "profile" / "dj_profile.yaml"
TEMPLATES_DIR = ROOT / "templates"
LOG_DIR = ROOT / "logs"

REQUIRED_COLUMNS = [
    "lead_id", "venue_type", "venue_or_org_name", "night_or_event_name", "contact_name",
    "contact_email", "contact_instagram", "personalization_hook", "status", "first_contact_date",
    "last_contact_date", "touch_count", "next_followup_date", "opt_out", "opt_out_date",
    "revisit_date", "notes", "extra_vars", "draft_kind", "draft_subject", "draft_body",
    "thread_subject", "message_id", "thread_id", "reply_summary", "recommended_template",
]


def load_env(path=None):
    """Load KEY=VALUE lines from .env into os.environ (without overriding real env vars)."""
    path = Path(path) if path else ROOT / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        v = v.strip().strip('"').strip("'")
        os.environ.setdefault(k.strip(), v.replace("\\n", "\n"))


def load_profile(path=None):
    """Parse the flat `key: value` profile file into a dict."""
    path = Path(path) if path else PROFILE_PATH
    data = {}
    if not path.exists():
        return data
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = re.sub(r"\s+#.*$", "", v.strip()) if not v.strip().startswith(('"', "'")) else v.strip()
        if v[:1] in "\"'" and v[-1:] == v[:1] and len(v) >= 2:
            v = v[1:-1]
        elif v[:1] in "\"'":
            # quoted value followed by a trailing comment
            m = re.match(r'^(["\'])(.*?)\1', v)
            if m:
                v = m.group(2)
        data[k.strip()] = v
    return data


def read_leads(path=None):
    path = Path(path) if path else LEADS_CSV
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    for col in REQUIRED_COLUMNS:
        if col not in fields:
            fields.append(col)
    return rows, fields


def write_leads(rows, fields, path=None):
    """Atomic write so a crash never corrupts the tracker."""
    path = Path(path) if path else LEADS_CSV
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".csv")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fields})
    os.replace(tmp, path)


def is_true(value):
    return str(value).strip().lower() in {"true", "1", "yes", "y"}


def parse_extra_vars(s):
    out = {}
    for part in (s or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
    return out
