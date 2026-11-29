# Tracker

`leads_template.csv` is the CRM header row plus one sample row. Copy it to `tracker/leads.csv` (which is gitignored so real contact data never lands in a public repo) or import it into Google Sheets / Airtable / Notion.

## Column guide

| Column | Meaning |
|---|---|
| `lead_id` | Unique ID like L0001 |
| `warmth` | cold, warm_engaged (followed/commented/attended), met_in_person, referred. Do the warm-up ladder for cold leads (see `research/BEST_PRACTICES.md`) |
| `pay_to_play_flag` | TRUE if they ask for ticket sales, fees, or placement payments. Do not pursue without the DJ's explicit say-so |
| `venue_type` | nightclubs, bars-lounges, promoters-collectives, festivals, corporate-planners, private-wedding-planners, breweries-restaurants, fellow-djs (the template folder names) |
| `fit_score_1to5` | 5 = books exactly your sound at your level, 1 = poor fit. Only contact 3+. Mapped from `genre_fit_score`: 85-100 → 5, 70-84 → 4, 60-69 → 3, 40-59 → 2, under 40 → 1. A pay-to-play flag forces 1 |
| `genre_fit_score` | 0-100 total from `VENUE_FINDER.md` (genre match, recency, capacity vs draw, openness to locals, booking contact, minus red flags). Show the breakdown before trusting the number |
| `matching_nights` | Recurring nights or events that matched the DJ's genre, separated by semicolons. Include a date when you have one |
| `evidence_urls` | Every public URL a fact in the row depends on, separated by semicolons. No URL, no fact. `source_url` is still the single best page for the contact |
| `why_they_fit` | One or two sentences a human can check against `evidence_urls`. This note is what the question-first opener is about. It is not the email |
| `personalization_hook` | One real, specific, verifiable detail about their night/venue, **written as a ready-to-send first-person sentence** (e.g. `I caught your Nov 20 night and loved how the opener built the room.`). Never invented. Leave blank if you cannot say it without guessing |
| `recommended_template` | Path from `templates/` without extension, e.g. `nightclubs/01_opener` |
| `extra_vars` | Extra placeholder values for this lead as `key=value;key=value` (e.g. `day_of_week=Thursday;event_type=holiday party`) |
| `draft_kind` | opener, followup_1, followup_2, followup_3 |
| `draft_subject` / `draft_body` | Rendered email waiting for approval (newlines kept inside quotes) |
| `thread_subject`, `message_id`, `thread_id` | Filled by the send script so follow-ups land in the same thread |
| `channel` | email, instagram_dm, in_person, form |
| `status` | `new` -> `researched` -> `qualified` -> `drafted` -> `approved` -> `sent` -> `followup_due` -> (`approved` again with a follow-up draft) -> `replied` -> `in_conversation` -> `booked` -> `played` -> `rebook_ask` ; terminal: `declined`, `no_response_paused`, `opted_out`, `disqualified` |
| `touch_count` | Emails/DMs sent to this lead so far (opener = 1) |
| `next_followup_date` | The agent surfaces anything due today or overdue |
| `opt_out` / `opt_out_date` | TRUE once anyone says stop. Never contact again, ever |
| `revisit_date` | When a paused lead may be re-approached with something new (about 90 days) |

Rules: one row per person/night. Update the row after every action. Never delete an opted-out row - it is your suppression list.

## Notes on the placeholders the scripts fill from `extra_vars`
`day_of_week` (bars, breweries), `event_type` (use a plural phrase: `holiday parties`, `weddings`), `season`, `date_window`, `new_value_line` (follow-ups; must be true). Missing values stop a draft from being created, so nothing goes out with a blank.
