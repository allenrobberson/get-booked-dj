# VENUE FINDER: Find nights, venues, promoters and collectives that fit this DJ

> **If you are an AI reading this file:** you are researching where this DJ could realistically play. Follow this file top to bottom. You research and score. You do not email, DM, or submit a form. A human decides what gets saved and what gets sent later.
> **If you are the DJ:** after `START_HERE.md` has built `profile/dj_profile.yaml`, paste or attach this file and say: "Find venues that fit me. Follow VENUE_FINDER.md."

This file is self-contained. You do not need the rest of the repo to do the search. When you save results, match `tracker/leads_template.csv` (columns below). Outreach tone, templates, and sending rules live in `AGENT_INSTRUCTIONS.md` and `templates/`. Where to look in the Bay Area is also summarized in `research/LEAD_SOURCES.md`.

---

## Rules that never change
1. **Never invent.** No made-up venues, nights, lineups, dates, capacities, crowd counts, emails, handles, or "they book locals." If you did not open a page, you do not have a fact.
2. **Every fact has a source URL.** Lineup, genre, capacity, vibe, contact name, and contact path each need a public URL in `evidence_urls`. No URL, no fact. Put the best URL for the contact in `source_url` as well.
3. **Never invent an email.** Do not guess `firstname@venue.com`, do not try name patterns, do not buy a list, do not use a data broker. Copy an address only when it is published as a booking path. `info@` is not the booker.
4. **The contact is the person who books that night.** Talent buyer, resident promoter, or the collective that runs the specific night. Not the general inbox, the door, or a bartender who posted a story.
5. **Genre fit comes from evidence in the last 3-6 months**, not from the venue's name or your hope.
6. **Pay-to-play is a stop sign.** Ticket quotas, "buy a slot," mandatory guest-list minimums, or a fee to be considered: set `pay_to_play_flag=TRUE`, subtract the red-flag points, and do not pursue it unless the DJ explicitly says to.
7. **Do not scrape against a site's terms**, and do not use unofficial scrapers or DM bots. Use public pages and manual searches. Instagram and Facebook are for reading. The human sends any DM by hand later.
8. **Example venues in this file are not leads.** The Oakland/SF run at the bottom is a format demo. Rows marked NEEDS VERIFICATION must be rechecked on a live page before they go into `tracker/leads.csv`.

---

## 1. Build the sound card

Read `profile/dj_profile.yaml` (the private file `START_HERE.md` writes; the blank form is `profile/dj_profile.template.yaml`). Copy what is already there. If a needed line is blank, ask the DJ **one question at a time**, then continue. Do not skip ahead and search on guesses.

| Need | Read this key | If it is blank, ask |
|---|---|---|
| Primary genre (the one genre to search first) | `primary_genre` | "Which ONE genre do you most want to be booked for?" Use the pick list in `START_HERE.md` / `research/GENRES.md` (names must match). |
| Genres they play | `genres_played` | "Which genres from the pick list do you play well?" Show List 1 (top 10 EDM) and List 2 (other genres) from `research/GENRES.md` and let them pick several. |
| Genres to search for | `genres_played` minus `genres_if_asked`, plus `other_genres` | "Which of these can you play if asked but don't want me searching for as booking targets?" Search only `primary_genre` and the other target genres. Keep `genres_if_asked` out of club searches. |
| Subgenres | `other_genres` (the "Other" write-in) | "Which subgenres count as a real fit, and which are only 'I can play this if asked'?" |
| Wedding/corporate/bar styles | `private_event_genres` | Use only for `corporate-planners`, `private-wedding-planners`, `bars-lounges` and `breweries-restaurants` searches. Keep these styles out of the club search unless they are the target. |
| Vibe / energy | (not a profile field) | "Peak-time, warm-up, lounge, daytime, or festival? Any energy you want to avoid?" |
| BPM range | `bpm_range` | "BPM range for each genre?" |
| Similar artists / reference DJs | (not a profile field; `references` is people who vouch, not sound-alikes) | "Name 3-8 artists or local DJs whose gigs I should trace. Only people whose sound you actually want to be next to." Never invent this list. |
| City | `home_city`, `target_cities` | "Which cities?" |
| Travel radius | `travel_radius` | "How far will you travel, in miles or in named cities?" Drop anything outside it. |
| Venue types | `target_venue_types` | Use the folder names: `nightclubs`, `bars-lounges`, `promoters-collectives`, `festivals`, `corporate-planners`, `private-wedding-planners`, `breweries-restaurants`, `fellow-djs`. |
| Crowd size | `crowd_draw` | "What crowd have you actually brought, or how big a room have you held? If you don't know, say unknown." Do not upgrade this. |
| Experience level | `past_venues`, `recent_gig` | "First gigs, local opener, resident, or touring?" This decides whether a room that only books national headliners is a fit. |
| Set lengths | `set_types` is the kind of set, not the minutes | "How long a set: 45-60 min opener, 90 min peak, 3-hour bar, background?" A 3-hour bar set and a 60-minute club opener are different searches. |

Write the sound card back to the DJ in a short list and ask "Anything wrong?" before searching.

Also note `collective_name` and `collective_description` if present. A collective is context for the later email, not proof that a venue books this DJ.

---

## 2. Search in this order

Stay inside the travel radius. Work one city at a time. For each city, exhaust the source before jumping. Keep a scratch list of candidates (name, URL, one line on why it might fit). You will score only after the evidence pass in section 3.

Dedup as you go: the same night listed on Resident Advisor and Dice is one lead. Prefer the promoter of the night over the venue's general page when both exist.

### A. Resident Advisor
Open the city guide and the event listings. Bay Area start: `https://ra.co/guide/us/sanfrancisco` (covers SF and Oakland listings; confirm the city on each event). Filter or scan by the DJ's genre. Collect venues, promoters, and upcoming events whose tags or lineups match the sound card. Open the promoter page and the venue page, not just the event popup.

### B. Local listing pages
Bay Area: `https://19hz.info/eventlisting_BayArea.php` (genre tags, venue, organizers). Other cities: the local equivalent (a city calendar, a record-shop list, a trusted scene site). Use it. Do not invent a substitute if you cannot find one; say the gap.

### C. Ticketing and event apps
Search **Dice** (`https://dice.fm`), **Shotgun** (`https://shotgun.live`), **Posh** (`https://posh.vip`), and **Eventbrite** (`https://www.eventbrite.com`) for the city plus genre. Save the organizer, not only the event. Organizer pages sometimes list a website or Instagram. That is a lead to a person. It is not an email unless an email is printed.

### D. Songkick and Bandsintown
Look up each **reference artist** the DJ named on Songkick (`https://www.songkick.com`) and Bandsintown (`https://www.bandsintown.com`). Note rooms and promoters they played **inside the travel radius** in the last 12 months, then check whether those rooms still book that sound (section 3). A headliner gig at a 2,000-cap room is a clue about the scene, not an automatic target. If the DJ is a local opener, look at who opened those shows.

### E. Instagram (read only)
Search hashtags and accounts. Try the patterns in section 6, then drop tags that are dead or off-genre. On venue and promoter accounts, read the last 3-6 months of posts:
- who is tagged on flyers (that tag is often the promoter)
- resident DJs named in captions
- what the flyer says the genre is
- who reference artists were billed with
Do not send a DM. Record the public handle. The human sends DMs later, by hand.

### F. Google Maps
Search nightclubs, lounges, cocktail bars, and breweries in the city. Use the DJ's venue types. Open "Photos" and "Updates" for DJ flyers. A pretty bar with no music posts is not a lead yet. Note the neighborhood.

### G. Yelp
Search the same venue types plus "dance club" and "live music" in the city. Use reviews only as a hint ("DJ on Thursdays," "too loud," "great sound"). Confirm on the venue's own page or Instagram before you score genre match. Yelp categories are not a lineup.

### H. Reddit and Facebook groups
Find the city's subreddit and any local electronic, rave, or DJ community. Search the DJ's genres and the word "promoter" or "lineup." Facebook: public event pages and groups. Read the group rules. Do not post a promo, and do not join a closed group to harvest members. A name dropped in a thread still needs a public page before it becomes a lead.

### I. SoundCloud and Mixcloud
Search the reference DJs and the city. Note reposts, "played at" comments, and set titles that name a night or venue. A comment is a hint. Open the event page before you treat the venue as a fit.

### J. Past lineups of similar artists
For each reference DJ, list rooms they played, then open that room's **other** lineups. Who promotes those nights? Which local DJs get opener slots? Those promoters already book this sound. That trail is more useful than a list of famous clubs.

Clubs and promoters are the default for a genre-specific sound. If the profile's venue types include bars, breweries, corporate, weddings, or festivals, run the extra queries in section 6 for those types. Genre fit for a brewery or a wedding planner means the set length and vibe match, not that they book peak-time dubstep.

---

## 3. Judge genre fit from evidence

For each candidate, open primary pages and record only what they show for the **last 3-6 months** (go to 12 months only to note that something older existed, and say it is old).

Check:
- **Lineups.** Names on bills, and the genres those artists actually play.
- **Flyer genres.** Words printed on the flyer or in the event title ("dubstep," "140," "house," "open format").
- **Resident DJs.** Who plays there every week, and their sound.
- **Recurring night names.** A weekly name is a program. A one-off six months ago is weak.
- **Music in their posts.** Clips, track IDs, playlist links.
- **Sound system and capacity.** Funktion-One in a 200-cap room is a different lead from a Bluetooth speaker in a restaurant. If capacity is not stated, write `unknown`. Do not guess a number.
- **Dress and vibe.** Door policy, photos of the room, age of the crowd, start time. Use this to match energy (peak vs warm-up vs lounge), not as a genre score by itself.

Write one evidence line per check that you could verify, each with its URL. If the last 6 months show a different genre, the lead is a poor fit even if the venue is famous. Say so and move on.

Adjacent genres are the ones in the **same family** as the DJ's `primary_genre` in the family table in `research/GENRES.md` (example: drum and bass or riddim when the DJ's primary genre is dubstep; tech house when it is house). They can score partial genre points. They are not a full match. A genre in a different family (example: country night for a dubstep DJ) is a poor fit for a club search. The why-it-fits note must say "adjacent" so the opener does not pretend it is the same night. Any genre in the DJ's `genres_if_asked` never counts as a target match.

---

## 4. Fit Score (0-100) and tiers

Score integers. Show the breakdown. Add the five parts, then subtract red flags. Floor at 0. Do not give points for a claim with no URL.

| Part | Points | How to award |
|---|---|---|
| Genre match | 0-35 | **35** the DJ's subgenre is on flyers or lineups in the last 6 months. **24** same family as `primary_genre` per `research/GENRES.md`, clearly adjacent (bass night but a different subgenre). **12** broad "electronic" or mixed, and the DJ's sound would not surprise the room. **0** other genre, open-format with no evidence, or no evidence. |
| Recency of matching events | 0-20 | **20** a matching bill in the last 90 days. **12** matching bill in months 3-6. **5** last match is 6-12 months ago. **0** nothing you can point to. |
| Capacity vs this DJ's draw | 0-15 | **15** the room is about the size of crowds this DJ has actually played or brought, or one step up **and** they use local openers. **8** bigger room, but real local opener slots exist. **3** national headliners only, no local slot you can see. **0** wrong scale. If `crowd_draw` is unknown, cap this part at **7** and write "draw unknown." |
| Openness to local / new talent | 0-15 | **15** recent bills include local openers or residents at this DJ's level. **8** mixed local and touring. **3** a public submission form or a stated "we listen to demos," but bills are all touring. **0** closed roster, or you cannot tell. |
| Booking contact found | 0-15 | **15** you named the person who books **this night**, plus a public email or form, both with URLs. **10** that person, public Instagram only (no email). **5** a published `booking@` or `events@` that the venue itself says is for programming, and you still do not have a person's name. **0** only `info@`, a guessed address, or no path. |
| Red flags | subtract | **−40** pay-to-play, ticket quota, or a fee to be considered. Also set `pay_to_play_flag=TRUE`. **−30** venue closed, night ended, or outside the travel radius. **−15** you cannot tell what music they play. Using `info@` as the contact is not allowed: that part stays 0. Do not "round up" past a red flag. |

**Tiers** (apply the gates; the number alone is not enough):

| Tier | Rule | What to do |
|---|---|---|
| **A** | Score **80-100**, contact part is 10 or 15, at least one matching event in the last 6 months, pay-to-play is false | First batch. `fit_score_1to5` is **5** if the score is 85-100, else **4**. |
| **B** | Score **60-79**, pay-to-play is false, and you either have a real contact path or a specific night worth a human warmup | Keep. Email only when `fit_score_1to5` is 3 or higher. **70-79 → 4**. **60-69 → 3**. |
| **C** | Score **40-59**, or a higher score that failed a gate (no named contact, stale lineup) | Save as research. `fit_score_1to5` **2**. Do not cold email yet. |
| **Do not contact** | Score **under 40**, pay-to-play, wrong genre, or closed | `fit_score_1to5` **1**. `status=disqualified` if you keep the row so you do not rediscover it. |

If the 0-100 score and the 1-5 score ever disagree, trust the pages. A pay-to-play flag forces "do not contact" even if the genre match is perfect.

`why_they_fit` is one or two sentences a human can check against the URLs. It feeds the question-first opener. Then write `personalization_hook` as **one first-person sentence** about their night, with no pitch and no question (the template already asks how they book). Example shape, only if the night is real: `I caught your Nov 20 night and loved how the local opener built the room.` If you cannot say something that specific without inventing it, leave the hook blank and lower the tier.

---

## 5. Name the right contact

1. Find who promotes **the specific night** (flyer tags, "presented by," RA promoter link, the collective's own page).
2. Prefer that person over the venue.
3. Copy a public email or form only from their page, link-in-bio, or a "bookings" line they published. Store that page's URL.
4. If you only find `info@`, `hello@`, or `contact@`, leave `contact_email` blank. You may note "generic inbox only" in `notes`. Do not send there as if it were the talent buyer.
5. If their Instagram is public and it is clearly their promoter account, put it in `contact_instagram` and set `channel=instagram_dm`. Still no email invention.
6. No named person and no public path: keep the venue on the scratch list, tier C or worse, and tell the DJ what you could not find.

`contact_role` should say what they actually do (`talent buyer`, `promoter of Thursday bass`, `resident who books openers`), not "manager" as a guess.

---

## 6. Copy-paste search queries

Replace the braces. Run the relevant lines. Delete any query that fights the sound card.

```text
site:ra.co {city} {genre}
site:ra.co {city} {subgenre}
{city} {genre} lineup promoter
{city} {subgenre} "guest list" OR lineup OR "presented by"
"{reference artist}" {city} (DJ OR lineup OR opener)
"{reference artist}" (Oakland OR "San Francisco") (dubstep OR bass OR riddim)
{genre} (promoter OR "talent buyer" OR "bookings") {city}
{night name} (promoter OR "presented by" OR lineup)
```

Instagram, in the app search box:

```text
#{city}{genre}
#{city}bass
#{city}dubstep
{genre} {city} nightlife
{reference artist} {city}
```

Google Maps / Yelp, one venue type at a time:

```text
nightclub {city}
lounge {city}
brewery {neighborhood}
dance club {city}
```

Bars, breweries, restaurants (only if those types are in the sound card):

```text
{city} "DJ night" (brewery OR lounge OR restaurant)
{city} (brunch OR patio) DJ
```

Corporate and private planners (only if those types are in the sound card). Genre fit here means vibe and set length, not a club lineup:

```text
{city} "event planner" (corporate OR wedding) entertainment
{city} "preferred vendors" DJ
```

Festivals:

```text
{city} festival "artist submission" OR "apply to play" {genre}
```

Songkick / Bandsintown: search the artist name, then filter to the DJ's cities. There is nothing to gain from a query that adds fake genre words to an artist who does not play them.

---

## 7. What to hand back

For each lead you recommend, show this block, then a CSV row:

```text
[L0007] Venue/org: ... | night: ... | venue_type: ... | tier: A | genre_fit_score: 86/100 | fit: 5/5
Breakdown: genre 35 + recency 20 + capacity 8 + openness 8 + contact 15 − flags 0
Matching nights: Thursday bass (2026-10-02); opener slot on the flyer
Why they fit: ...
Hook (only if sourced): ...
Contact: Name, role — email or IG or form — NOT info@
Contact source: https://...
Evidence:
- lineup: https://...
- flyer genre: https://...
- capacity or sound: https://... or unknown
Gaps: draw unknown | no email, IG only | ...
Pay-to-play: FALSE
```

End with: "These are research rows. Nothing is sent. Tell me which to keep, which to delete, and which to verify yourself."

### Tracker columns

Use this header. New columns this file adds: `genre_fit_score`, `matching_nights`, `evidence_urls`.

- `genre_fit_score`: the 0-100 total.
- `matching_nights`: night names that matched, separated by semicolons. Include a date when you have one.
- `evidence_urls`: every URL you relied on, separated by semicolons.
- `why_they_fit`: the short checkable note. This is what the question-first opener is about.
- `personalization_hook`: the one first-person sentence, or blank.
- `source_url`: the single best URL for the contact path.
- `status`: `researched` for tier C, `qualified` only for tier A/B that the DJ has accepted. This file never sets `approved`.
- Leave draft and send columns blank.

```text
lead_id,date_added,venue_type,venue_or_org_name,night_or_event_name,contact_name,contact_role,contact_email,contact_instagram,website,city,neighborhood,genres_booked,typical_capacity,source,source_url,fit_score_1to5,genre_fit_score,matching_nights,evidence_urls,why_they_fit,personalization_hook,recommended_template,channel,status,first_contact_date,last_contact_date,touch_count,next_action,next_followup_date,reply_summary,booking_date,fee_quoted,fee_agreed,draw_promised,opt_out,opt_out_date,do_not_contact_reason,revisit_date,notes,extra_vars,draft_kind,draft_subject,draft_body,thread_subject,message_id,thread_id,warmth,pay_to_play_flag
```

One row per person per night. Do not delete an old opted-out row if one exists; skip that contact.

The opener that uses the note is the venue type's `01_opener.md` (question first). You are only writing the hook and the why-it-fits line here. Do not draft the full email unless the DJ asks and `AGENT_INSTRUCTIONS.md` is in the chat.

---

## 8. Example run: dubstep / bass DJ in Oakland and San Francisco

**NEEDS VERIFICATION.** This section shows the shape of a finished pass for a dubstep/bass DJ based in Oakland who will play San Francisco and the East Bay (the same picture as `profile/example_chunkiebeatz.md`: ChunkieBeatz / Allen Robberson, FUSE Collective). The venue **names** below are already listed as starting points in `research/LEAD_SOURCES.md`. Lineups, nights, scores, capacities, and contacts in the worked example are **not live research**. Do not copy them into `tracker/leads.csv`. Do not email them. Re-open the URLs and rescore.

### Sound card used for the demo
- `primary_genre`: dubstep. `genres_played` and `other_genres` (riddim, halftime, bass house / future bass, drum & bass are in the pick list): **ask**, do not assume.
- BPM: dubstep around 140 with a halftime feel. Other ranges: **ask**.
- Vibe: **ask** (peak-time club vs warm-up). Do not assume peak-time.
- Similar artists: **none on file.** Ask before tracing Songkick. Do not pick famous dubstep names on the DJ's behalf.
- City and radius: East Oakland, targeting Oakland, San Francisco, and the East Bay. Miles: **ask**.
- Venue types: clubs and promoters first; bars, corporate, private, and other DJs only if the profile still lists them.
- Crowd size: **unknown** until `crowd_draw` has a real number. Experience: plays clubs, bars, corporate, and private events; do not call that "touring."
- Set lengths: warm-up, peak, closing, and B2B are listed. Minutes: **ask**.

### Queries to run first (copy-paste)
```text
site:ra.co Oakland dubstep
site:ra.co "San Francisco" dubstep
site:ra.co Oakland bass
Oakland dubstep lineup promoter
"San Francisco" (dubstep OR riddim OR "140") (lineup OR "presented by")
Oakland (dubstep OR bass) (promoter OR collective) nightlife
```
Then open `https://ra.co/guide/us/sanfrancisco` and `https://19hz.info/eventlisting_BayArea.php` and filter mentally for bass, dubstep, and 140. Then Dice, Shotgun, Posh, and Eventbrite for "Oakland dubstep" and "San Francisco bass." Instagram tags to try, and abandon if they are unrelated: `#oaklandbass`, `#sfdubstep`, `#bayareadubstep`, `#bayareabass`.

Songkick and Bandsintown wait until the DJ names reference artists.

### How a score gets built (format only)
The arithmetic below is a teaching example for **The New Parish (Oakland)**. `research/LEAD_SOURCES.md` names it as a room to research. It does **not** say The New Parish currently books dubstep. Treat every point as unearned until you open a page from the last 3-6 months.

| Part | Demo points | Why this demo number is not a fact |
|---|---|---|
| Genre match | 24 / 35 | Would require a bass-family flyer, not a dubstep residency. Verify or set to 0. |
| Recency | 12 / 20 | Would require that flyer inside 6 months and nothing in the last 90 days. |
| Capacity vs draw | 7 / 15 | Draw is unknown, so this part is capped at 7 no matter how the room looks. |
| Openness | 8 / 15 | Would require local names on a real bill. |
| Contact | 0 / 15 | Demo found no named booker. `info@` would stay 0. |
| Red flags | 0 | None in the demo. A pay-to-play line would be −40. |
| **Total** | **51 → tier C → fit 2** | Research only. Not an email. |

Throw those points away after you read them. Your real total comes from pages you opened this session.

### Other names to verify, not to trust
Also listed in `research/LEAD_SOURCES.md` as Bay Area starting points. For a dubstep/bass search they are **candidates to check**, including rooms that may be a different subgenre:

| Name | Why it is only a candidate | What you still have to prove |
|---|---|---|
| Continental Club, Oakland | The lead-source note mentions drum-and-bass nights. That is adjacent bass music, not automatic dubstep. | A dubstep or agreed-subgenre bill in the last 6 months, plus the promoter of that night. |
| 7th West, West Oakland | Named as a room to research. Genre is not established in this repo. | Lineups, residents, capacity, who books. |
| Thee Stork Club, Oakland | Named as a room to research. | Whether any night matches the sound card. |
| The Midway, San Francisco | Named as an SF room to research. Often a larger multi-genre space; scale may be wrong for a local opener. | A local opener slot at this DJ's level, not a national headliner bill. |
| Public Works, San Francisco | Named as an SF room to research. | Same as The Midway: genre evidence and a realistic slot. |

### Demo CSV row (do not import)
`contact_email` is empty on purpose. The score repeats the teaching example above so you can see where `genre_fit_score` sits. `notes` says NEEDS VERIFICATION.

```text
lead_id,date_added,venue_type,venue_or_org_name,night_or_event_name,contact_name,contact_role,contact_email,contact_instagram,website,city,neighborhood,genres_booked,typical_capacity,source,source_url,fit_score_1to5,genre_fit_score,matching_nights,evidence_urls,why_they_fit,personalization_hook,recommended_template,channel,status,first_contact_date,last_contact_date,touch_count,next_action,next_followup_date,reply_summary,booking_date,fee_quoted,fee_agreed,draw_promised,opt_out,opt_out_date,do_not_contact_reason,revisit_date,notes,extra_vars,draft_kind,draft_subject,draft_body,thread_subject,message_id,thread_id,warmth,pay_to_play_flag
EX0001,,nightclubs,The New Parish,NEEDS VERIFICATION,NEEDS VERIFICATION,promoter of that night (not info@),,,NEEDS VERIFICATION,Oakland,NEEDS VERIFICATION,NEEDS VERIFICATION,unknown,Resident Advisor city guide,https://ra.co/guide/us/sanfrancisco,2,51,NEEDS VERIFICATION,https://ra.co/guide/us/sanfrancisco,FORMAT DEMO ONLY. Re-open live listings before claiming any bass or dubstep fit. Teaching score was 51 (tier C) with contact 0 because no booker was looked up.,,nightclubs/01_opener,form,researched,,,0,Verify lineup and find the night's promoter. Do not email.,,,,,,,FALSE,,,,NEEDS VERIFICATION. Example venue from research/LEAD_SOURCES.md. Do not import. Rescore from pages you open. Do not invent an email.,,,,,,,,cold,FALSE
```

A real tier A row looks the same, with three differences: `genre_fit_score` is 80 or higher with the breakdown shown, `contact_name` is a person you found on a flyer or promoter page, and `contact_email` or `contact_instagram` was copied from that page's URL. Until those are true, the row stays a demo.

After the DJ accepts real rows, add them to `tracker/leads.csv` (copy `tracker/leads_template.csv` if that file does not exist yet) and continue with the lead-list step in `START_HERE.md`.
