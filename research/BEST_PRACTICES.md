# Best Practices: Booking DJs by Email and DM (what the research says)

Sources are cited as [S#] and listed in `../SOURCES.md`. Research window: Nov 2026. These are practices published by working DJs, promoters, deliverability vendors, regulators, and open-source projects, plus tips Allen supplied from a public Instagram post [S34]. It is not legal advice.

## 1. The method: ask first, offer later
The core idea from the Instagram tips [S34], confirmed by independent sources:
1. **Ask a sincere question** about how they source artists instead of pitching. Promoters get a flood of "can I play?" messages [S34, S37, S39].
2. **Know what they do and what vibe they want** before writing [S8, S46, S48]. Promoters book "people they know or a trusted contact vouches for"; the job is to be a recognizable face first [S39].
3. **Frame what you offer so *they* profit**: a fuller room, an easier night, a dependable opener or cover [S39, S42, S4].
4. **Keep it simple**: short, one link, one small ask [S39, S2, S46].
5. **Even a "no reply" has value**: they now know your name. Re-approach in ~3 months with something new [S5, S39].
6. **Network with other artists**: artists book artists and need subs [S34]; DJs one level above you show which promoters book your sound [S2].
Allen's source reports up to 30 emails/day and many bookings [S34]. Treat that as an upper bound reached gradually, not a day-one target (see section 9).

## 2. Reality check: email alone is not enough
Honest findings from DJs and promoters (Reddit r/DJs, promoters on DJ blogs):
- Many promoters say cold mix-link emails get ignored; people book people they have met or who are vouched for [S37, S38, S39]. Some r/DJs replies say venues book *promoters*, so email the promoter of the night, not the generic venue [S37].
- Promoters across London/NY/Hackney told Pioneer DJ they appreciate in-person intros, and that a **follow-up email after a short in-person chat** is useful [S45].
- Digital DJ Tips: visit the venue repeatedly, learn the nights/staff/owner, *then* ask; the cold ask is the last step [S41].
**What this means for the engine:** the AI should rank leads by *warmth* (`cold`, `warm_engaged`, `met_in_person`, `referred`) and recommend a **warm-up ladder** before any cold send (section 3). The question-first email is the best cold approach, but never the only channel.

## 3. The warm-up ladder (before and alongside email)
1. Follow, like, and leave one genuine comment on the promoter's/venue's posts over several days [S6, S39].
2. Go to one of their nights (buy a ticket); be a recognizable regular. Take notes on sound, crowd, who plays when [S41, S39].
3. Say hi in person; don't ask for a gig the first time [S41]. Then send the question-first email referencing the night you attended (a true hook).
4. After a big night: message the promoter, "I came down, it was loads of fun. If you've got slots next year, I'd love to be considered", giving them time to recover [S45]. See `templates/shared/after_event_message.md`.
5. Ask resident DJs or friends for intros; "a warm intro beats any cold email" [S1].

## 4. Target the right person
- Find the named talent buyer / promoter / events manager, not `info@` [S1, S2]. Flyers, venue Instagram tags, LinkedIn, and resident DJs reveal who books [S1].
- Many nights are run by promoters who rent the venue; the venue may not book DJs at all [S37].
- Check whether they list a booking email/form and follow instructions; use that channel [S40, S3].
- Research the night before writing: recent lineups, resident DJs, sound, crowd, capacity, usual start time [S8, S46, S48].

## 5. Message anatomy and length
- **Length:** under ~120-150 words for openers [S39, S46, S2]; Backline suggests 150-250 for peer-to-peer professional contexts [S3]; our templates use 60-150 depending on venue type (`templates/STYLE_GUIDE.md`).
- **Structure that repeats across sources:** their name + their night -> one line on you/genre -> why you fit (proof) -> **one** small ask [S1, S2, S47].
- **Subject lines:** specific and honest beats clever. 6-12 words [S3]; "Subject line about them, not you" [S1]; avoid vague ("Collaboration?"), all-caps urgency, fake "Re:" [S3, S48].
- **Links not attachments.** No MP3/PDF attachments; they trigger spam filters and require action [S1, S3, S49].
- Phone-readable. Promoters read between other things [S46].
- Use their name; change at least the first two lines per recipient [S46].
- Don't paste bios or origin stories; bios should stick to facts and avoid hype [S44].

## 6. Proof and draw
- Promoters are reducing risk: "does this night lose money?" Give proof they can check: one mix, real photo, past venues, upcoming dates, how to book you [S4, S46].
- Real numbers beat adjectives: "brought 30 paid through the door" [S4]. Never inflate; the AI must only use numbers in the profile.
- Ministry of Sound reportedly looks for DJs who can draw around 100 people; promote your own parties to get noticed [S43].
- Short crowd-reaction clips (15-30s) are the most valuable social proof [S6]. Follower count matters less than how you present and what you post [S45].
- Capture contacts at gigs with consent (text-in keyword / QR) so you can later point to a real list [S4].

## 7. What to ask for: slot types
- Ask for a **warm-up, opener, support, or specific month**, not a headline [S1, S2, S6, S48].
- In larger clubs, aim at smaller rooms/bars first [S43]. Offer quieter nights, public holidays, sports-event nights, between live acts [S41].
- Festivals/clubs may program 6-12 months ahead; reach out early and after events [S45].
- Own your night: team up with a few DJs, rent a small room, book yourselves. It builds footage, experience, and relationships [S2].
- Beware **pay-to-play** (ticket-sale requirements, placement fees) [S52].

## 8. Proof assets: EPK and mixes
See `../EPK_CHECKLIST.md`. Highlights: one genre-matched 20-45 min mix that plays instantly, 3-5 real photos, 3-4 sentence bio (facts, no hype), past venues, upcoming dates, rider, one clean link [S2, S32, S44, S46, S48]. Open the EPK on your phone and logged out before sending [S32, S46].

## 9. Cold email volume, warm-up and deliverability
| Topic | Finding | Source |
|---|---|---|
| New sending account ramp | Start 1-2 new prospects/day, ramp over ~4 weeks toward 10-15 new/day; keep total sends (incl. follow-ups) in view | [S26, S25] |
| Per-inbox daily caps (cold) | Commonly 30-50 total/day on a *warmed* inbox; 15-25 on new domains | [S25, S28] |
| Warm-up | 2-4 weeks, 5-10/day rising gradually before real cold sends | [S24, S25] |
| Free Gmail / Workspace limits | ~500/day (free), ~2,000/day (Workspace), rolling 24h | [S31] |
| Authentication | SPF + DKIM for everyone; DMARC (at least `p=none`) for bulk senders; From domain aligned | [S18, S19] |
| Spam complaints | Keep below 0.3%; Google recommends staying well below (0.1%) | [S18, S36] |
| One-click unsubscribe | Required for bulk marketing mail (5,000+/day); good practice to offer an opt-out line anyway | [S18, S19] |
| Behavior | Business-hours sends in recipient time zone; randomized gaps; stop on reply and on bounce | [S25] |
| Format | Plain text, no heavy HTML/images, no attachments, no tracking pixels for 1:1 outreach | [S1, S3, S49] |

**Decision in this repo:** `scripts/send_emails.py` ramps 5 -> 10 -> 15 -> 20 -> your `DAILY_LIMIT` (default 25, hard cap 30) counted from your first send, random 60-240 s delays, stop on opt-out. Allen's 30/day tip is treated as the ceiling, reachable after ~4 weeks with a healthy domain. Use your own-domain mailbox with SPF/DKIM/DMARC; if sending from a personal Gmail, stay at the low end. Watch for bounces/complaints; if replies drop or mail lands in spam, halve volume.

## 10. Follow-up cadence: what sources say vs what we do
| Source | Recommendation |
|---|---|
| Greenhitz [S1] | One follow-up 4-5 days later |
| Backstage.dj [S46] | One follow-up after 7 days |
| BookedKit [S5, S48] | One follow-up after 7-10 days; stop; return in 3-4 months |
| Faded Community [S39] | Follow up once; remind at 10-14 days; return in 3 months |
| Backline [S3] | First follow-up day 10-14 |
| Cold-email benchmarks [S27, S28] | 58% of replies on touch 1, ~24% touch 2, ~12% touch 3, then diminishing; stop after 3-4 touches |
**Our default:** touch 1 (question) -> follow-up 1 at ~day 7 -> follow-up 2 at ~day 14 (new value, never "just checking in") -> optional final close at ~day 28 for high-fit leads -> pause ~90 days. DJ-specific sources say 1-2 follow-ups is the norm; the third is a short courtesy and skipped for lower-fit leads. Always reply in the same thread; stop at the first reply; make it easy to say no.

## 11. Timing
- Send Tue-Thu, mid-morning (avoid Monday backlog and Fri/weekend when bookers run events) [S1, S5].
- Nightlife/bars: afternoons work better for people who work late (heuristic; track your own reply rates).
- Lead times: clubs/festivals 6-12 months out [S45]; corporate 6-12 weeks (heuristic); weddings 6-12+ months (heuristic).

## 12. Instagram DM best practices
- Short, specific, one link, ask a clear question about slots [S6, S2].
- Warm up first (follow/like/comment) [S6]. Professional/creator account; city + genre + contact in bio; pinned proof clips [S6].
- Max ~5-10 targeted DMs per session; Wed is a good outreach day in one routine [S6].
- One follow-up max after ~7-10 days; then engage with their content instead [S6, S39].
- **No automation.** Instagram's terms prohibit automated access/collection without permission, and bulk DM tools risk action blocks or disabled accounts; Meta's official API only supports replies to people who contacted you [S29, S30]. In this repo, a human sends all DMs.
- DM vs email: use email when a booking email is listed or you need a paper trail; DM first between peers; don't force work onto a promoter's personal account [S3].

## 13. Tracking and follow-up discipline
One row per contact: name, venue/night, source, status, last contact, next action, next follow-up date, notes; filter by overdue dates; update after every message [S7, S35]. See `../tracker/`. Log real outcomes (draw, door, fee) to build a case for higher fees [S4].

## 14. Legal basics (US; not legal advice)
- **CAN-SPAM** covers all commercial email, including B2B, and applies even to non-bulk, one-to-one commercial messages [S21]. Requirements: accurate From/To/Reply-To; no deceptive subject lines; identify the message as an ad if it is one; include a valid physical postal address (street address, USPS-registered PO Box, or registered private mailbox); a clear opt-out; honor opt-outs within 10 business days; opt-out must work for 30 days after sending; no fee or extra info required to opt out; don't sell/transfer opted-out addresses. Penalties up to $40,654 per violating email [S21, S22, S23].
- A purely sincere question email may not be "commercial advertising", but we include the footer on every outreach email anyway: it's cheap protection and it's courteous. Do not use a question as a pretext for a hidden ad; keep subject lines honest.
- **California:** B2B cold email is generally allowed if it follows CAN-SPAM; CCPA doesn't ban cold email but business contacts' info can be personal information, and the B2B exemption expired in 2023; CCPA obligations only apply if you meet its thresholds (e.g., revenue above ~$26.6M) [S20].
- **Texting** promoters/fans needs prior consent (TCPA); don't mass text [S4].
- **Don't buy scraped lists or guess personal emails.** Use public booking contacts and keep a source URL per lead.
- **Honor platform rules:** Gmail/Yahoo sender requirements [S18, S19]; Instagram terms [S29]; platform ToS when scraping listings (RA, Posh, Dice, Eventbrite).

## 15. Ethics and quality guardrails (borrowed from open-source booking agents)
Open-source AI booking tools converge on the same guardrails; this repo adopts them [S50-S53]:
- Drafts only; **a human approves every external send** (`closed_until_human_yes`) [S51].
- Never invent credentials, plays, relationships, or availability; distinguish confirmed facts from assumptions [S50, S52].
- Never guess private contact emails; keep source links; verify official contact paths [S50, S53].
- Never accept bookings, negotiate final terms, or confirm fees alone [S50].
- Classify leads as research-only / warm-intro / do-not-contact [S51]; flag pay-to-play [S52].
- Opt-out scanning of replies (IMAP) and weekend blocker ideas [S49] are implemented here as `check_replies.py` and the Tue-Thu guidance.
