# 11 - Reply after they answer your question

**Triggered when:** a lead replies to a question-first opener. **Response time:** within a day, in the same thread.
Thank them, use what they told you, then offer value with a tiny ask. Do not pitch a wall of text.

## A. They described how they book
```
Thanks so much for the detail, {{contact_first_name}}, that's really helpful.

Since you {{what_they_said_they_do}}, here's what I'd bring: {{one_line_fit}}. Quick listen if you want it: {{mix_link}} ({{epk_link}} has photos and a bio).

If it makes sense, I'd love to be considered for {{date_window}} or a slot like {{slot_type}}. If not, no worries, and thanks again.

Allen
```

## B. They said "we're not booking right now"
```
Totally understand, thank you for the honest answer. I'll keep supporting {{night_name}}. If anything opens up or you ever need a cover, I'm easy to reach: {{booking_email}}.

Allen
```
(Set `revisit_date = +90 days`.)

## C. They pointed to someone else
```
Thank you, {{contact_first_name}}. I'll reach out to {{other_person}} now. Mind if I mention you pointed me their way?
```

## D. They asked for rates
Do NOT quote. Draft a reply with `[HUMAN: quote needed]` and flag it in the review queue.

## E. They said "stop" / "no thanks"
Do not reply with another pitch. Set `opt_out = TRUE`. Optionally send one line: "Understood, thanks for letting me know. Take care." Then never contact again.
