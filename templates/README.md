# Templates

Short, warm, original, written in Allen's (ChunkieBeatz) voice. **Each venue type has its own folder and its own style** - see `STYLE_GUIDE.md`.

## Layout

```
templates/
  STYLE_GUIDE.md                  tone/length/subject/lead/proof/CTA/timing per venue type
  nightclubs/                     01_opener, 02-04 follow-ups, 05_instagram_dm
  bars-lounges/                   same 5 files
  promoters-collectives/          same 5 files
  festivals/                      same 5 files
  corporate-planners/             same 5 files
  private-wedding-planners/       same 5 files
  breweries-restaurants/          same 5 files
  fellow-djs/                     same 5 files
  shared/
    email_footer.md               appended to every email (CAN-SPAM)
    reply_after_they_answer.md    what to send when a lead answers the question
    fill_in_availability.md       cover/last-minute offer to warm contacts
    post_gig_thank_you_rebook.md  send within 48h of a gig
    after_event_message.md        warm touch after attending their event
    after_meeting_in_person.md    follow-up email after meeting in person
```

## How the AI uses them
1. **Classify the lead's venue type first** (see `AGENT_INSTRUCTIONS.md`), then open that type's folder.
2. Replace every `{{placeholder}}` from `profile/dj_profile.yaml` (see `profile/example_chunkiebeatz.md` for a sample) and the lead's research notes. If a value is missing, ask the human; never invent.
3. Each email needs one genuine, verifiable personalization hook. No hook = downgrade or skip the lead.
4. Match the type's tone, length and timing from `STYLE_GUIDE.md`.
5. Append `shared/email_footer.md` (name, postal address, opt-out line).
6. Links only, no attachments. Save to `drafts/` for human approval. The AI never sends.

## Placeholders
`{{venue_name}}` `{{night_name}}` `{{contact_first_name}}` `{{promoter_name}}` `{{festival_name}}` `{{company_name}}` `{{event_type}}` `{{day_of_week}}` `{{season}}` `{{year}}` `{{next_year}}` `{{city}}` `{{primary_genre}}` `{{a_genre_dj}}` `{{personal_hook}}` `{{new_value_line}}` `{{mix_link}}` `{{epk_link}}` `{{recent_gig}}` `{{date_window}}` `{{first_contact_date}}` `{{insurance_clause}}` `{{other_artist}}` `{{booking_email}}` `{{phone}}` `{{sender_postal_address}}` `{{ig_handle}}` `{{event_date}}` `{{meeting_date}}`
