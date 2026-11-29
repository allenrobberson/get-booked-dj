# DJ Booking Engine

**Get booked by clubs, bars, promoters, festivals, corporate planners and private-event planners, using an AI assistant, short honest emails, and a simple spreadsheet. Free, open, and built for DJs.**

Created for **ChunkieBeatz (Allen Robberson)**, bass/dubstep DJ and founder of **FUSE Collective** (50+ Bay Area DJs), but it works for any DJ or genre. Defaults and examples use the Bay Area.

> ### 👉 New here? Load **[START_HERE.md](START_HERE.md)** into your AI (ChatGPT, Claude, Grok, Cursor...) and answer its questions. It sets everything up for you. Step-by-step instructions are below.

---

## Table of contents
1. [What this is (and isn't)](#1-what-this-is-and-isnt)
2. [The method: ask first, offer later](#2-the-method-ask-first-offer-later)
3. [What you need before you start](#3-what-you-need-before-you-start)
4. [Step 1: Get the repo](#4-step-1-get-the-repo)
5. [Step 2: Load START_HERE.md into an AI (copy-paste prompts)](#5-step-2-load-start_heremd-into-an-ai-copy-paste-prompts)
6. [Step 3: The interview](#6-step-3-the-interview)
7. [Step 4: Venue-type styles](#7-step-4-venue-type-styles)
8. [Step 5: Find venues that fit your sound](#8-step-5-find-venues-that-fit-your-sound)
9. [Step 6: Build your lead list](#9-step-6-build-your-lead-list)
10. [Step 7: Connect Gmail](#10-step-7-connect-gmail)
11. [Step 8: Preview and send (dry run first, then real)](#11-step-8-preview-and-send-dry-run-first-then-real)
12. [Daily limits and warm-up](#12-daily-limits-and-warm-up)
13. [Follow-up cadence](#13-follow-up-cadence)
14. [Tracking stages](#14-tracking-stages)
15. [When someone replies](#15-when-someone-replies)
16. [Legal basics (CAN-SPAM and more)](#16-legal-basics-can-spam-and-more)
17. [FAQ and troubleshooting](#17-faq-and-troubleshooting)
18. [File map](#18-file-map)
19. [Credits, license and disclaimer](#19-credits-license-and-disclaimer)

---

## 1. What this is (and isn't)
It's a **playbook plus tools**:
- Markdown instructions that turn any AI into a careful booking assistant (finds leads, researches them, drafts personalized emails and DMs, schedules follow-ups, keeps a tracker).
- **Templates in 8 venue-type folders**, each with its own tone and style.
- A **tracker** spreadsheet (CSV) and small Python scripts that fill templates, send approved emails safely through Gmail, and check replies.

It **is not** a spam cannon. A human (you) approves every message before it goes out, the volume is capped, opt-outs are honored forever, and nothing is invented. That's what keeps your name and your email account in good standing.

It recreates, in an original way, what paid "DJ booking engine" guides sell (outreach templates, follow-up scripts, networking tips, EPK checklists) using public information and best practices from working DJs and promoters. See [SOURCES.md](SOURCES.md).

## 2. The method: ask first, offer later
Promoters, club managers and bar owners get pitched constantly, and everyone hates being advertised to. So:
1. **Ask a sincere question** first: "How do you usually find artists for your night?" instead of "Book me."
2. **Know what they do** and what vibe they want. Mention something true and specific.
3. **Offer something that helps them** later: a fuller room, an easier night, a dependable opener or cover.
4. **Keep it short and simple.** One link, one small ask.
5. **Even if they don't book you, they now know your name.** Check back in about 3 months with something new.
6. **Network with other DJs.** Artists book artists, and they need someone to step in when they can't make it.

Tip from the research: the question email works best when you've also shown up in their world (followed them, commented, attended a night). Many promoters say they book people they know. The AI will suggest a "warm-up ladder" for leads you want most. Details: [research/BEST_PRACTICES.md](research/BEST_PRACTICES.md) and [research/WHAT_OTHER_DJS_DO.md](research/WHAT_OTHER_DJS_DO.md).

## 3. What you need before you start
| Need | Why | If you don't have it yet |
|---|---|---|
| A **Gmail** (or Google Workspace) account you'll send from | Sending emails | Make one just for booking, e.g. `chunkiebeatz.booking@gmail.com`, or better, an address on your own domain |
| **One good mix** (20-45 min) on SoundCloud/Mixcloud/YouTube | Proof of your sound | Record a live-style set in your best genre. Include a warm-up mix if you can |
| An **EPK** link (press page) | The one link that proves you're legit | Walk through [EPK_CHECKLIST.md](EPK_CHECKLIST.md). A simple one-page site or public folder is fine |
| **Instagram** with city + genre + booking email in the bio | Promoters will check it | Switch to a professional account and pin 3 clips |
| **A mailing address** for the email footer (a PO Box or mailbox works) | Required by law (CAN-SPAM) | A USPS PO Box or registered private mailbox keeps your home address private |
| **Real numbers** you can share (past venues, crowd draw, followers) | Honest proof | Even small gigs count. Leave blank if unsure; the AI won't invent them |
| **An AI app** (ChatGPT, Claude, Grok, Cursor, etc.) | Does the research and drafting | A free tier is enough to start |
| *(Optional)* **Python 3.9+** | For the send/render scripts | https://www.python.org/downloads/ (not needed if you use Gmail drafts only) |
| About **30-60 minutes** for setup, then ~20 min/day | | |

## 4. Step 1: Get the repo
**Easiest (no coding): download it.**
1. Open the repo page on GitHub (`https://github.com/allenrobberson/get-booked-dj`; if you made your own copy, use that URL).
2. Click the green **Code** button > **Download ZIP**.
3. Unzip it to a folder you'll find again (e.g. Documents/get-booked-dj).

**Or clone it** (if you use git):
```bash
git clone https://github.com/allenrobberson/get-booked-dj.git
cd get-booked-dj
```

**Make it yours privately:** keep your real leads and profile **out of any public repo**. This is already handled: `tracker/leads.csv`, `profile/dj_profile.yaml`, `.env`, `logs/` and `drafts/` are in `.gitignore`. If you fork the repo, keep it private if you'll store anything personal in it.

## 5. Step 2: Load START_HERE.md into an AI (copy-paste prompts)
`START_HERE.md` is a file that tells an AI how to onboard you. You just give it to the AI and answer questions.

### A. ChatGPT, Claude, Grok, Gemini (chat apps)
1. Open a **new chat**.
2. Attach `START_HERE.md` (paperclip / "+" button), or open the file, select all, and paste it into the chat.
3. Paste this prompt:

```text
You are my DJ booking assistant. I've attached START_HERE.md (and will paste other files from the repo if you ask for them). Follow START_HERE.md exactly, starting with Phase 1: interview me ONE question at a time. Never invent facts about me, never send anything without my explicit approval, and never ask me to paste passwords into this chat. If you can't save files, show me each file in a code block so I can save it myself. Begin with question 1.
```
4. When it asks for other files (like `AGENT_INSTRUCTIONS.md`, `templates/STYLE_GUIDE.md`, a venue-type folder), open them and paste them in. Tip: Claude Projects and ChatGPT Projects let you upload the whole repo folder once.

### B. Cursor (or any AI code editor that can see your folder)
1. In Cursor: **File > Open Folder** and open the `get-booked-dj` folder.
2. Open the AI chat (Agent mode) and paste:

```text
Read START_HERE.md in this repo and follow it from Phase 1. Interview me one question at a time. Save my answers to profile/dj_profile.yaml (copy profile/dj_profile.template.yaml). Read AGENT_INSTRUCTIONS.md and templates/STYLE_GUIDE.md for how to work. You may run the scripts in scripts/ in dry-run mode, but never send any email without my explicit approval of the exact batch.
```

### C. An AI that can browse the web (no download needed)
After the repo is on GitHub, paste:
```text
Read https://raw.githubusercontent.com/allenrobberson/get-booked-dj/main/START_HERE.md and follow it from Phase 1. Interview me one question at a time. Never send anything without my explicit approval.
```
(Also have it read `AGENT_INSTRUCTIONS.md` and `templates/STYLE_GUIDE.md` from the same repo.)

### D. Use it as a standing system prompt (for daily work)
After setup, paste `AGENT_INSTRUCTIONS.md` as the system prompt / custom instructions, upload your `profile/dj_profile.yaml` and `tracker/leads.csv`, and each day say: **"Daily booking run."**

## 6. Step 3: The interview
The AI asks about 45 short questions, one at a time, in six groups:
1. **Identity:** legal name, DJ name, collective (FUSE), city, travel radius, your voice.
2. **Sound and gear:** pick your genres from a list (top 10 EDM genres, 20+ other club/concert/event genres, plus "Other"), choose one primary genre, then BPM, Rekordbox, equipment, set types.
3. **Proof:** mix links, EPK, Instagram, SoundCloud, past venues, recent gig, crowd draw (true numbers only), references, insurance (yes/no).
4. **Business:** rates (shared only when asked), availability, calendar link.
5. **Contact and compliance:** booking email, phone, **mailing address**, signature.
6. **Outreach plan:** target venue types and cities, daily send limit, send days, how you'll send (Gmail drafts, app password, or API).

Answers are saved in `profile/dj_profile.yaml` (private). You can skip any question and come back. At the end the AI shows you the whole profile to double-check, then previews one sample email per venue type so you can adjust your voice.

## 7. Step 4: Venue-type styles
A club email and a corporate email should never read alike. The AI first **classifies each lead by venue type**, then uses that type's tone, length, subject style, proof, call-to-action, timing and templates (all in [templates/STYLE_GUIDE.md](templates/STYLE_GUIDE.md)).

| Type | Folder | Feels like | Length |
|---|---|---|---|
| Nightclubs | `templates/nightclubs/` | Nightlife-savvy, short; their night + your genre fit + crowd draw | 60-85 words |
| Bars & lounges | `templates/bars-lounges/` | Neighborly, practical; a fuller slow night; offer a trial | 70-95 |
| Promoters & collectives | `templates/promoters-collectives/` | Peer-to-peer; respect their brand; collab ideas | 60-90 |
| Festivals | `templates/festivals/` | Professional, factual; follow their submission process | 110-150 |
| Corporate planners | `templates/corporate-planners/` | Polished and formal; reliability, early sound check, gear, insurance (if real) | 90-120 |
| Private & wedding planners | `templates/private-wedding-planners/` | Warm, service-minded; ease and flexibility | 85-115 |
| Breweries & restaurants | `templates/breweries-restaurants/` | Relaxed, community; daytime/weekend/brunch vibe | 70-95 |
| Fellow DJs | `templates/fellow-djs/` | Casual, genuine, no pitch; mix swaps, B2B, cover list | 50-80 |

Each folder has: `01_opener`, `02_followup_1`, `03_followup_2`, `04_followup_3_final`, `05_instagram_dm`. Shared templates (`templates/shared/`): footer, "they replied" responses, fill-in/cover offer, post-gig thank-you/rebook, after-event message, after meeting in person.

## 8. Step 5: Find venues that fit your sound
The interview tells the AI who you are. This step tells it where you actually fit. Load **[VENUE_FINDER.md](VENUE_FINDER.md)** into the same AI (attach it, or paste it) and say:

```text
Read VENUE_FINDER.md and follow it. Use my profile/dj_profile.yaml. If a field it needs is blank, ask me one question at a time. Search public sources only, score every lead with the Fit Score, and show me the breakdown. Do not invent emails, lineups, or capacities. Mark anything you could not verify. Do not email anyone.
```

It looks up nights, promoters, collectives, and rooms that match your genre and set length, then scores each one from 0-100 (tier A/B/C). The short why-it-fits note is what the question-first opener will be about. Example venues in that file are labeled NEEDS VERIFICATION. They are not a lead list.

## 9. Step 6: Build your lead list
Say to your AI:
```text
Build my first lead list from the VENUE_FINDER.md rows I kept. Target venue types: <e.g. nightclubs, bars-lounges, promoters-collectives>. Cities: <e.g. Oakland, Berkeley, San Francisco>. Genres: <your genres>. Use research/LEAD_SOURCES.md for any source you have not opened yet. For each lead: classify venue_type, name the booker of that night (not info@), find a public contact, write genre_fit_score, matching_nights, evidence_urls, why_they_fit, and ONE true personalization hook, map the score to fit 1-5, and add a row to tracker/leads.csv. Don't guess email addresses. Give me 15 high-fit leads first.
```
Where leads come from (procedure in [VENUE_FINDER.md](VENUE_FINDER.md), source notes in [research/LEAD_SOURCES.md](research/LEAD_SOURCES.md)): **Resident Advisor** (city guide and genre listings), **19hz.info** in the Bay Area, **Dice/Shotgun/Posh/Eventbrite**, **Songkick/Bandsintown** for where similar artists played, venue websites and Instagram, **Google Maps** and **Yelp**, local subreddits, SoundCloud/Mixcloud, **LinkedIn** for corporate planners, wedding directories, and festival submission pages. Quality beats quantity: 10 thoughtful messages beat 100 copy-pastes.

**Copy the tracker:** `cp tracker/leads_template.csv tracker/leads.csv` (or import it into Google Sheets). Delete the sample row.

## 10. Step 7: Connect Gmail
Choose **one**. Full click-by-click steps are in [docs/GMAIL_SETUP.md](docs/GMAIL_SETUP.md). Summary:

### Option A: Gmail connector in your AI tool (easiest; drafts only)
1. In your AI app's settings, find **Connectors / Integrations / Apps / MCP** and connect **Gmail** (sign in, approve permissions).
2. Test: "Create a Gmail draft to myself with the subject 'test'." Check Gmail > Drafts.
3. Tell the AI: "Use drafts only. I'll review and press Send."
4. Daily: the AI makes up to your daily limit of drafts, you read each one and press Send (spaced out).

### Option B: Gmail + App Password + the send script
1. Turn on **2-Step Verification** in your Google Account.
2. Go to `https://myaccount.google.com/apppasswords`, create an app password named "dj-booking", copy the 16 characters.
3. In the repo: `cp .env.example .env`, then open `.env` and fill `SENDER_NAME`, `SENDER_EMAIL`, `SENDER_POSTAL_ADDRESS`, `SMTP_USER`, `SMTP_APP_PASSWORD`. **Never share or commit `.env`.**
4. Test: `python scripts/send_emails.py --test-to you@gmail.com`. Check inbox and spam, confirm the footer.

### Option C: Gmail API (OAuth, no password)
1. `pip install -r scripts/requirements.txt`
2. In Google Cloud Console: new project > enable **Gmail API** > OAuth consent screen (External, add yourself as a test user) > Credentials > **OAuth client ID** > **Desktop app** > download JSON.
3. Save it as `scripts/credentials.json`; in `.env` set `SEND_PROVIDER=gmail_api` plus the sender fields.
4. `python scripts/send_emails.py --auth` (browser sign-in), then the `--test-to` test.

## 11. Step 8: Preview and send (dry run first, then real)
This is the daily loop for Options B and C (Option A: the AI makes drafts and you send from Gmail).

1. **Draft:** set leads to `status=qualified` and run
   ```bash
   python scripts/render_drafts.py
   ```
   This fills each lead's venue-type opener from your profile and writes `draft_subject`/`draft_body`. Any lead missing a value is skipped and listed (nothing goes out with a blank).
2. **Read the drafts.** Edit the CSV or ask the AI to improve any. For the ones you approve, change `status` from `drafted` to **`approved`** (the AI can do it only when you tell it which).
3. **Dry run (default, sends nothing):**
   ```bash
   python scripts/send_emails.py
   ```
   It prints every email exactly as it would be sent, today's cap, any skipped leads and why, and a **batch hash** such as `4f1306d68ce4`.
4. **Real send, only after you've read the preview:**
   ```bash
   python scripts/send_emails.py --send --approve-hash 4f1306d68ce4
   ```
   If the batch changed since you previewed it, the hash won't match and it refuses to send. The script waits a random 1-4 minutes between emails, logs to `logs/send_log.csv`, updates the CSV, and schedules the follow-up date.
5. **Check replies before the next batch:** `python scripts/check_replies.py` (needs the app password from Option B and IMAP enabled), or read your Gmail. Never follow up on someone who replied.
6. **Opt-outs:** `python scripts/send_emails.py --opt-out someone@example.com`.

The script never sends unapproved rows, opted-out contacts, duplicates, or contacts who were already emailed.

## 12. Daily limits and warm-up
A new email account that suddenly sends lots of cold mail gets flagged. So the script **ramps up**:

| Days since your first send | Max emails/day |
|---|---|
| 1-7 | 5 |
| 8-14 | 10 |
| 15-21 | 15 |
| 22-28 | 20 |
| 29+ | your `DAILY_LIMIT` (default 25, **hard cap 30**) |

Counts include openers, follow-ups and tests. Allen's inspiration, "up to 30 emails a day," is the **ceiling** you reach after about 4 weeks. Research says to start tiny, keep spam complaints well under 0.3%, use plain text with links (no attachments), set up SPF/DKIM/DMARC on your domain, and send Tue-Thu. If replies drop or emails land in spam, cut volume in half. Details: [research/BEST_PRACTICES.md](research/BEST_PRACTICES.md) section 9.

## 13. Follow-up cadence
Most replies come after a nudge, but too many nudges burn bridges. Default:
- **Day 0:** question-first opener.
- **Day ~7:** short follow-up in the same thread (no new links).
- **Day ~14:** follow-up with something new and true (new mix, recent gig, FUSE event).
- **Day ~28-30:** optional graceful close for high-fit leads.
- **Then pause ~90 days.** Come back with something new.
Festivals: day 14 and 30, then wait for the next submission window. Fellow DJs: one bump at ~10 days, then just engage. The script flags due follow-ups as `followup_due`; you draft (`render_drafts.py --kind followup_1 --statuses followup_due`), review, approve, send. Stop the moment someone replies.

## 14. Tracking stages
Everything lives in `tracker/leads.csv` (column guide: [tracker/README.md](tracker/README.md)).

`new` > `researched` > `qualified` > `drafted` > `approved` > `sent` > `followup_due` > `replied` > `in_conversation` > `booked` > `played` > `rebook_ask`
Ends: `declined`, `no_response_paused`, `opted_out`, `disqualified`.

Also track `warmth` (cold / warm_engaged / met_in_person / referred), `genre_fit_score` (0-100 from [VENUE_FINDER.md](VENUE_FINDER.md)), `matching_nights`, `evidence_urls`, `fit_score_1to5`, `personalization_hook`, `next_followup_date`, and real results (fee, draw). After each gig, log what actually happened; real numbers are your best proof next time.

## 15. When someone replies
1. **Read it yourself.** The AI summarizes and suggests; you decide.
2. **They answered your question** ("we book through X", "send us a mix"): reply within a day using `templates/shared/reply_after_they_answer.md`. Thank them, use what they said, offer a mix and one small ask.
3. **"Not right now":** thank them, set a reminder for ~90 days.
4. **They point you to someone:** thank them, ask if you can mention them, add the new lead as `referred`.
5. **They ask about rates or dates:** the AI leaves it to you. Quote and confirm yourself.
6. **"Stop," "no thanks," "unsubscribe":** mark `opt_out=TRUE` right away. Never email again. (This is also the law.)
7. **They book you:** confirm details in writing, then after the gig send the thank-you/rebook email within 48 hours.

## 16. Legal basics (CAN-SPAM and more)
*General information, not legal advice.*
- **CAN-SPAM** (US) covers commercial email, including B2B and one-to-one messages. For each email: accurate From/To/Reply-To, no deceptive subject lines, a **valid physical postal address** (street address, USPS-registered PO Box, or registered private mailbox), a clear **opt-out**, and honor opt-outs within **10 business days** (this playbook: same day). No fees or extra steps to opt out. Penalties can be up to about $40,000 *per email*.
- The footer in `templates/shared/email_footer.md` and the send script handle the address and opt-out line. The script refuses to run without `SENDER_POSTAL_ADDRESS`.
- **Don't buy lists or guess emails.** Use public booking contacts; keep a source URL.
- **California privacy law (CCPA)** doesn't ban B2B cold email, and applies only to businesses above its thresholds, but treat contacts' info with care and delete on request.
- **Texting** needs prior consent (TCPA). Don't mass text.
- **Instagram's terms** prohibit automated access and bulk DM tools; send DMs by hand.
- **Gmail/Yahoo rules:** authenticate your domain, keep spam complaints low.
Sources: [SOURCES.md](SOURCES.md).

## 17. FAQ and troubleshooting
**Do I have to use Python?** No. With Option A (Gmail connector) the AI makes drafts and you send from Gmail. The scripts are optional helpers.

**The AI wants me to paste my app password.** Don't. Put it only in your local `.env` file. A real assistant never needs it in chat.

**My AI can't save files.** Ask it to show each file in a code block and save them yourself, or use Cursor / a Project with file access.

**`render_drafts.py` says "missing values".** A needed value (like `day_of_week` or your `mix_link`) isn't filled. Add it to `profile/dj_profile.yaml` or the lead's `extra_vars` (e.g. `day_of_week=Thursday`). `event_type` should be plural (`holiday parties`).

**"Refusing to send: --approve-hash does not match".** The batch changed since your preview. Re-run the dry run, read it, use the new hash.

**"SENDER_POSTAL_ADDRESS missing".** Add a valid mailing address to `.env`. Required by law.

**Gmail SMTP login fails.** App passwords need 2-Step Verification, the 16-character code (spaces optional), and the same account as `SMTP_USER`. Some work/school accounts don't allow app passwords. Use Option C.

**Gmail API sign-in expires weekly.** Google may expire sign-ins for apps in Testing mode after ~7 days. Re-run `python scripts/send_emails.py --auth`.

**Emails go to spam.** Check SPF/DKIM/DMARC, lower volume, send plain text with one link, remove links to unknown domains, make sure the address is real and the From name matches you, and don't attach files. Warm up slowly.

**Nobody replies.** Normal at first. Improve fit (right sound, right level), use a better hook, warm up in person/Instagram, keep it short, check your EPK on your phone, and re-approach in 3 months. Many promoters book people they've met.

**Can the AI send DMs?** It drafts; you send them by hand.

**Can I use this for other genres or cities?** Yes: change `primary_genres`, `target_cities`, and the examples in `templates/`.

**Is it OK to email about the question without pitching?** Yes, it's the method. Keep the question genuine, and keep the footer.

## 18. File map
```
get-booked-dj/
  README.md                     <- you are here (full guide)
  START_HERE.md                 <- load this into an AI to onboard you (interview, fill templates, connect Gmail)
  VENUE_FINDER.md               <- after the interview, before the lead list: find nights that fit, score 0-100, name the booker
  AGENT_INSTRUCTIONS.md         <- full system prompt: classify, find, research, qualify, draft, follow up, log
  EPK_CHECKLIST.md              <- what to put in your press kit
  SOURCES.md                    <- all research sources
  LICENSE                       <- MIT
  .env.example                  <- copy to .env (never commit .env)
  .gitignore
  profile/
    dj_profile.template.yaml    <- fill in via the interview (saved as dj_profile.yaml, gitignored)
    example_chunkiebeatz.md     <- sample filled profile for Allen / FUSE
  templates/
    STYLE_GUIDE.md              <- style rules per venue type
    README.md
    nightclubs/ bars-lounges/ promoters-collectives/ festivals/
    corporate-planners/ private-wedding-planners/ breweries-restaurants/ fellow-djs/
        01_opener.md  02_followup_1.md  03_followup_2.md  04_followup_3_final.md  05_instagram_dm.md
    shared/                     <- footer, reply_after_they_answer, fill_in_availability,
                                   post_gig_thank_you_rebook, after_event_message, after_meeting_in_person
  research/
    GENRES.md                   <- genre pick list (top 10 EDM + other genres) and genre families
    LEAD_SOURCES.md             <- where to find leads (RA, 19hz, Posh/Dice, Google Maps, LinkedIn...)
    BEST_PRACTICES.md           <- cold email, deliverability, DMs, legal, ethics
    WHAT_OTHER_DJS_DO.md        <- public advice from DJs, promoters, blogs, open-source projects
  tracker/
    leads_template.csv          <- CRM columns, including genre_fit_score, matching_nights, evidence_urls (copy to leads.csv)
    README.md                   <- column and status guide
  scripts/
    render_drafts.py            <- fill templates for leads from your profile
    send_emails.py              <- safe sender: dry run, approve hash, caps, delays, logging, follow-up dates
    check_replies.py            <- find replies and opt-outs via IMAP
    common.py  requirements.txt
  docs/
    GMAIL_SETUP.md              <- Options A/B/C step by step
  drafts/  logs/                <- local only (gitignored)
```

## 19. Credits, license and disclaimer
- Original work by Allen Robberson (ChunkieBeatz) and contributors, released under the **MIT License**.
- Inspired by the public ask-first tips shared by DJ/producer kcokoye_ and the public description of his paid "DJ Booking Engine"; **none of his paid material was used or copied.** Research credit to the DJ blogs, promoters, open-source projects and regulators in [SOURCES.md](SOURCES.md).
- Not legal advice. Venue information changes; verify before you send. You are responsible for the emails you send under your name.
