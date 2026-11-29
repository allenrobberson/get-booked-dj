# Genre Reference (pick list used by the interview, the venue finder and the agent)

`START_HERE.md` shows this list to the DJ (it is repeated there so it is visible without opening this file). The numbers and names below must stay identical in both places. The DJ can pick several genres, name one **primary** genre, and add an **Other** write-in.

## How the choices are saved (`profile/dj_profile.yaml`)
| Key | Meaning | Example (Allen / ChunkieBeatz) |
|---|---|---|
| `primary_genre` | The ONE genre you most want to be booked for. Used in email lines like "a dubstep DJ" and as the first thing the venue finder searches | `dubstep` |
| `genres_played` | Everything you play well, picked from the list (comma-separated names) | `dubstep, riddim, bass house / future bass` (Allen confirms his own) |
| `genres_if_asked` | Picked genres you can play on request but do NOT want searched for as booking targets | `hip-hop, pop / top 40 / open format` |
| `private_event_genres` | Which picked genres you would play at weddings, corporate and bar events | `house, disco / funk, pop / top 40 / open format` |
| `other_genres` | Your "Other" write-in genres or subgenres that aren't on the list | free text |

Use the names exactly as written in the list below (lowercase is fine) so scripts, the venue finder and the agent all read the same words. Subgenre detail (e.g. "melodic dubstep", "UK garage-leaning tech house") goes in `other_genres`.

## List 1: Top 10 EDM genres
Chosen by judgment from what the electronic scene and DJ bookings run on today: Beatport's 2025 annual genre ranking (tech house #1, house #2, melodic house & techno #3, drum & bass #4, techno #5, dance/pop #6, Afro house #7, deep house #8, minimal/deep tech #9, progressive house #10) [S56, S57, S58], plus the genres that dominate festival and club lineups (dubstep/bass, trance, hard dance). Afro house, minimal/deep tech and dance/pop rank in Beatport's top 10 by sales too; Afro house is in List 2 and the rest are covered by "house", "tech house" and "pop".

| # | Genre | Typical BPM |
|---|---|---|
| 1 | House | 120-128 |
| 2 | Tech house | 124-130 |
| 3 | Techno | 128-140 |
| 4 | Deep house | 118-124 |
| 5 | Melodic house & techno / progressive house | 120-130 |
| 6 | Drum & bass | 170-176 |
| 7 | Dubstep | 140 (halftime feel) |
| 8 | Bass house / future bass | 125-150 |
| 9 | Trance | 130-142 |
| 10 | Hardstyle | 150-160 |

## List 2: Other genres commonly played at concerts, clubs and events
| # | Genre |
|---|---|
| 11 | Hip-hop |
| 12 | R&B |
| 13 | Pop / Top 40 / open format |
| 14 | Latin / reggaeton |
| 15 | Afrobeats / amapiano / Afro house |
| 16 | Disco / funk / nu-disco |
| 17 | UK garage / UK bass / grime |
| 18 | Trap |
| 19 | Riddim |
| 20 | Moombahton / Latin bass |
| 21 | Reggae / dancehall / soca |
| 22 | Rock / indie dance |
| 23 | Country |
| 24 | K-pop |
| 25 | Hard techno / hard dance |
| 26 | Breaks / jungle / breakbeat |
| 27 | Electro / big room / mainstage |
| 28 | Jersey club / baile funk |
| 29 | Throwbacks (80s / 90s / 2000s) |
| 30 | Salsa / bachata / cumbia |
| 31 | Chill / downtempo / lounge / jazz & soul (background sets) |
| 32 | **Other** (write in) |

## Genre families (used for "adjacent" fit in `VENUE_FINDER.md`)
A night that books a genre in the **same family** as the DJ's primary genre counts as *adjacent* (partial genre points), never as a full match. A different family is a poor fit for a club search.

| Family | Genres |
|---|---|
| Bass | dubstep, riddim, bass house / future bass, trap, moombahton / Latin bass, UK garage / UK bass / grime, breaks / jungle / breakbeat, drum & bass |
| House | house, tech house, deep house, disco / funk / nu-disco, Afro house (in Afrobeats / amapiano / Afro house), melodic house & techno / progressive house, Jersey club / baile funk |
| Techno and hard | techno, hard techno / hard dance, hardstyle, trance, electro / big room / mainstage |
| Urban and open format | hip-hop, R&B, pop / Top 40 / open format, Afrobeats / amapiano, reggae / dancehall / soca, throwbacks, K-pop |
| Latin | Latin / reggaeton, salsa / bachata / cumbia, moombahton |
| Live-band and roots | rock / indie dance, country |
| Background | chill / downtempo / lounge / jazz & soul |

Notes: a genre can sit in two families (drum & bass is Bass but often shares rooms with jungle and breaks; moombahton is Bass and Latin). When unsure, the AI scores it as adjacent and says so; the DJ decides.

## Which venue types usually fit which genres (starting guide, not a rule)
| Venue type | Usually books |
|---|---|
| Nightclubs, promoters/collectives | The EDM list, plus hip-hop, Latin and afro nights |
| Bars and lounges | House, deep house, disco / funk, hip-hop, R&B, open format, chill |
| Breweries and restaurants | Deep house, disco / funk, chill, throwbacks, open format |
| Festivals | Whatever the festival's lineup shows; check their site |
| Corporate and private/wedding | Open format, pop / Top 40, throwbacks, house, disco / funk, hip-hop, R&B, Latin |
| Fellow DJs | Any |
