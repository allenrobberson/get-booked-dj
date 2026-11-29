# Connect Gmail: 3 Options, Step by Step

Pick ONE. Option A is the safest and easiest. Never put a password or token in this repo: secrets live in `.env` and `scripts/token.json`, both gitignored.

| Option | Best for | Sends automatically? | Difficulty |
|---|---|---|---|
| **A. Gmail connector in your AI app (drafts)** | Beginners; Claude / Cursor / Grok / ChatGPT apps that have Gmail | No: the AI creates **drafts**, you press Send | Easiest |
| **B. Gmail SMTP + app password** | Using `scripts/send_emails.py` with the least setup | Yes, via the script, after your approval | Easy (10 min) |
| **C. Gmail API (OAuth)** | Most "proper" setup, no app password | Yes, via the script, after your approval | Medium (20 min) |

Sending limits: free Gmail accounts can send up to about 500 emails/day, Google Workspace up to about 2,000/day (rolling 24 h) [Gmail Help]. This playbook stays far below that (max 30/day) because *reputation*, not the quota, is the real limit.

---

## Option A: Gmail connector / MCP in your AI tool (drafts only)

1. In your AI app, open its integrations/connectors/tools settings (name varies: "Connectors", "Apps", "MCP servers", "Integrations").
2. Find **Gmail** (or **Google Workspace**) and click **Connect / Authorize**. Sign in with the Gmail account you'll send from and approve the permissions it asks for.
3. Test it: tell the AI "Create a Gmail draft to myself with subject 'test'." Open Gmail > Drafts to confirm.
4. Tell the AI (in START_HERE): "Use Option A. Create drafts only. I will review and press Send myself."
5. Daily flow: AI creates up to your daily cap of drafts > you open Gmail > read each > press Send (add a few minutes between sends, don't blast them in 60 seconds).
6. If your tool has no Gmail connector, use Option B or C.

Pros: nothing to install; you read every email in Gmail itself. Cons: sending is manual; the follow-up scheduling lives in the tracker.

---

## Option B: Gmail SMTP with an App Password (works with `scripts/send_emails.py`)

An *App Password* is a 16-character password Google generates just for this script. You can delete it at any time. (Not available if 2-Step Verification is off, or on some work/school accounts or Advanced Protection accounts. If it isn't available, use Option C.)

1. Turn on **2-Step Verification**: Google Account > Security > 2-Step Verification.
2. Create the app password: go to `https://myaccount.google.com/apppasswords`, name it `dj-booking`, click **Create**, and copy the 16 characters (spaces optional).
3. In the repo, copy `.env.example` to `.env` (`cp .env.example .env`) and fill in:
   ```
   SEND_PROVIDER=smtp
   SENDER_NAME=Allen Robberson (ChunkieBeatz)
   SENDER_EMAIL=you@gmail.com
   SENDER_POSTAL_ADDRESS=PO Box ..., City, CA ZIP
   SMTP_USER=you@gmail.com
   SMTP_APP_PASSWORD=abcdefghijklmnop
   ```
4. Install nothing else: SMTP mode uses only Python's standard library (Python 3.9+).
5. Send yourself a test: `python scripts/send_emails.py --test-to you@gmail.com`. Check inbox AND spam, and confirm the footer shows your name, address and opt-out line.
6. Optional (reply checking): in Gmail > Settings > See all settings > Forwarding and POP/IMAP, make sure **IMAP is enabled**. Then `python scripts/check_replies.py` works with the same app password.
7. If you stop using this, revoke the app password at the same Google page.

---

## Option C: Gmail API with OAuth (no password stored)

1. Install Python 3.9+ and the libraries: `pip install -r scripts/requirements.txt`.
2. Open `https://console.cloud.google.com/` and sign in with the sending Gmail account. Create a **new project** (name: `dj-booking`).
3. **Enable the API:** APIs & Services > Library > search **Gmail API** > **Enable**.
4. **OAuth consent screen:** APIs & Services > OAuth consent screen. Choose **External** (personal Gmail) > fill app name `dj-booking`, your email > **Test users: add your own Gmail address** > Save. (Leave it in "Testing". Google may expire sign-ins for Testing apps after about 7 days, so you might need to re-run `--auth` weekly.)
5. **Create credentials:** APIs & Services > Credentials > Create credentials > **OAuth client ID** > Application type **Desktop app** > Create > **Download JSON**.
6. Save that file as `scripts/credentials.json` (gitignored).
7. In `.env` set `SEND_PROVIDER=gmail_api`, plus `SENDER_NAME`, `SENDER_EMAIL`, `SENDER_POSTAL_ADDRESS` (see `.env.example`).
8. Authorize once: `python scripts/send_emails.py --auth`. A browser opens: sign in, click Continue past the "unverified app" notice (it's your own app), allow **send email**. A token is saved at `scripts/token.json` (gitignored).
9. Test: `python scripts/send_emails.py --test-to you@gmail.com`.
10. Replies: this script requests send-only permission. To check replies, read your inbox, or use your AI's Gmail connector (Option A for read only), or use IMAP with an app password. Record opt-outs with `python scripts/send_emails.py --opt-out them@example.com`.

---

## Before you send anything real (all options)
- Use a mailbox you control, ideally on your own domain (`booking@yourdomain.com`) with **SPF, DKIM and DMARC** set up (Google Workspace and most domain hosts walk you through it). See `research/BEST_PRACTICES.md`.
- New mailbox? Follow the warm-up ramp. The script enforces it.
- Put a valid postal address (street, USPS PO Box or registered private mailbox) in `SENDER_POSTAL_ADDRESS`. The script refuses to run without it.
