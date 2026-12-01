# Book download plan: Arienzo and its neighbours

Written 28 November 2026. **Nothing has been downloaded or fetched for this plan.** Counts come from files already on disk
(`data/*tribunale*.tsv`, the Atlas's volume list, the shared cache `Family Projects/_scans/`).
Method: the `familysearch-volume-sweep` skill, section 1a (private local leaf cache; never committed or published).

## Start conditions (all of them)
1. The Blažević index run has finished or is paused (at 07:53 on 28 Nov it had saved 1,001 of 14,103 images; it estimated about 7 hours).
2. No other session is reading FamilySearch on this account (ask; the Defranceski session was running on 28 Nov).
3. `check-session.js` answers 200. David signs in if not.
4. David's go on the download, wave by wave.

Stop at the first 401, 403 or 429, record the resume image, and tell David. The Blažević index run was refused with 403 on
27 November (`_scans/_index-run/STOP.txt`). Pace: aim at about 400 leaves an hour, under the 700-1,100 an hour that cache
filled at on 26-27 November. That figure is a precaution, not a known safe limit.

## Waves

| Wave | Books | Waypoints | Images | About |
|---|---|---|---:|---:|
| 0 | Pilot: 3 leaves, ingest, verify, read | MC55-VNL | 3 | |
| 1 | Arienzo civil 1866-1910 | MC55-VNL, MC55-FNT, MC55-RM9 | 5,471 | 15 GB, 14 h |
| 2 | Santa Maria a Vico 1866-1894 | MC5R-M2Q, MC5R-Q23 | 5,169 | 14 GB, 13 h |
| 3 | Santa Maria a Vico 1894-1910 | MC5R-4Z3, MC5R-C6D | not counted | |
| 4 | San Felice a Cancello 1866-1910 | MC55-BPD, MC5R-Q2S, MC5R-43J, MC5R-CNL, MC5R-8M9 | not counted | |
| 5 | Forchia, Arpaia 1861-1910 (Benevento, collection 2475030) | from the Atlas list | not counted | |
| 6 | Paolisi, Moiano 1861-1910 | from the Atlas list | not counted | |
| 7 | Arienzo parish baptisms, film 007959561 | **no waypoint recorded** | 2,246 | 6 GB, 6 h |
| 8 | Arienzo before 1866 (collection 2718545): deaths indexes, birth tavole, marriages first | from the Atlas list | not counted | |
| 9 | Arienzo marriage annexes 1896-1910 | MC55-BM9, MC5R-9WL | 4,413 | 12 GB, 11 h |
| 10 | Forchia, Arpaia, Paolisi, Moiano 1809-1865 | from the Atlas list | not counted | |
| 11 | Neighbours, end to end: Airola, Durazzano, Montesarchio (Benevento) | from the Atlas list | not counted | |
| 12 | Neighbours, end to end: Cervino, Valle di Maddaloni, Maddaloni (Caserta) | from the Atlas list | not counted | |
| Ask first | Bonea, Bucciano, Rotondi | from the Atlas list | not counted | |

## Books per town (Atlas volume list, civil registers only; diversi, citizenship and annexes left out)

| Town | Up to 1865 | 1866-1910 |
|---|---:|---|
| Arienzo | 349 | 3 books, 5,471 images |
| Santa Maria a Vico | about 290 | 4 books |
| San Felice a Cancello | 12 (1863-1865) | 5 books |
| Forchia | 350 (two collections) | 39 |
| Arpaia | 202 | 40 (to 1904) |
| Paolisi | 212 | 38 |
| Moiano | 179 | 55 |
| Airola | 208 | 39 (to 1904) |
| Durazzano | 106 | 42 |
| Montesarchio | 253 | 45 |
| Cervino | 319 | several multi-year books |
| Valle di Maddaloni | 15 | few |
| Maddaloni | 338 | several multi-year books |

Entries are the list's, not checked against the film; two collections can hold the same year. Sant'Agata de' Goti was not found
under that name in the list (not proof that it has no books).

## Status, 28 November, 21:55
The Blazevic index run completed (53 books, 14,103 images). An image download was still filing leaves into the cache (864 in
84 minutes; 3,242 listed images not yet held, about 5 hours at that rate). Which session was running it was not established.

Sizes assume 2.8 MB a leaf, the average of the 17,089 leaves in the cache today (all other archives' volumes). The pilot replaces it.
Disk free on 28 Nov: 639 GB.

## Per volume
    S=~/.claude/skills/familysearch-volume-sweep/scripts
    python3 $S/scans.py find WP                 # before any fetch
    python3 $S/scans.py arks WP LIST.json       # ark list, no 3:1: prefix, loaded into the pane in chunks
    # pane: leafPaced, then leafGrab in batches of 75 (100 made a 110 MB result)
    python3 $S/scans.py ingest WP --rm
    python3 $S/scans.py missing WP --ranges
    python3 $S/scans.py verify WP

## Cautions
- Ark lists are stored for all twelve step 2 books (29 Nov). Later waves still need theirs; the Arienzo annex lists are in `data/arienzo-fs-tribunale-images.tsv`.
- Film 007959561 has no waypoint; the cache folders are keyed by waypoint, so that needs one first (or an agreed folder name).
- Benevento volumes run to 1942. Take 1861-1910 only; later years can name living people.
- The Atlas list shows no Forchia births 1897 and no Arpaia births 1895 (the same two years Antenati lacks). That is the list, not proof they do not exist.
- A downloaded book is not a read book. `walked` still needs every leaf looked at; reading from the cache costs no FamilySearch request.
- `tools/antenati.py` sends a browser User-Agent and Referer because the host refuses curl's own identity. Do not use it for bulk downloads.

## The run, started 29 November 2026, 21:01 (David: "yes run the pilot then step 2")

Pilot passed: MC55-VNL images 1820-1822 filed and verified; 2872x2151, about 0.8 MB a leaf, the 1892-1898 index page legible
(so a leaf is far smaller than the 2.8 MB assumed above). Live ark lists matched the stored ones for the five books already
listed. Step 2 (towns 1-3, 1866-1910) is **27,228 images**, about 68 hours at 400 an hour:

| Order | Waypoint | Town | Images |
|---|---|---|---:|
| 1 | MC55-VNL | Arienzo | 2,898 |
| 2 | MC55-FNT | Arienzo | 1,236 |
| 3 | MC55-RM9 | Arienzo | 1,337 |
| 4 | MC5R-M2Q | Santa Maria a Vico | 2,156 |
| 5 | MC5R-Q23 | Santa Maria a Vico | 3,013 |
| 6 | MC5R-4Z3 | Santa Maria a Vico | 2,991 |
| 7 | MC5R-C6D | Santa Maria a Vico | 851 |
| 8 | MC55-BPD | San Felice a Cancello | 3,070 |
| 9 | MC5R-Q2S | San Felice a Cancello | 3,041 |
| 10 | MC5R-43J | San Felice a Cancello | 3,011 |
| 11 | MC5R-CNL | San Felice a Cancello | 2,998 |
| 12 | MC5R-8M9 | San Felice a Cancello | 626 |

**Progress.** Book 1, MC55-VNL, finished 30 November about 05:00: 2,898 of 2,898 filed, `verify` reports 0 bad or missing,
no two files identical, 2.4 GB. No request failed or was refused; about 365 leaves an hour.

**Correction, 30 November: books 1-3 had already been read.** `private/reads/fullwalk/` marks every image of `MC55-FNT`
(1-1236), `MC55-VNL` (1-2898) and `MC55-RM9` (1-1337) read on 12-15 November (searched.json rows too; FNT's and VNL's
are `walked: false`). Work list row 102's "about 70% unwalked" counts only rows marked `walked: true`, and this plan and
earlier messages repeated it. Books 4-12 are unread or nearly so in this archive's records (M2Q 122 images named in rows,
Q23 173, C6D 1, the rest 0).
Spot check from the cache the same day, 4 random VNL leaves (658, 821, 1764, 2617; 12 acts, none of them Falco):
act numbers, principals and "no Falco" agreed with the walk log; five details did not (ages at 658 act 22 and 2617 act 65
twice, a mother's forename at 821 act 192, a surname at 1764 act 30). See the end of `fullwalk/sightings.md`.
Books 2-12 (**24,330 images**, about 67 hours at that rate) are not started: the run was stopped after book 1 until
David says how to share the account's daily limit with the Defranceski session.
Shortly after 05:00 on 30 November the Defranceski session reported that its sign-in check returned 401 (signed out; cause
not known; it downloaded nothing at that time). Later it reported 2,150 images taken on 30 November with no 401, 403 or 429, so
the account's total for the day is about 3,950 with Falco's 1,800 or so. Next book: MC55-FNT from image 1, not before
1 December if the day is kept near 4,000, after David's go-ahead and a fresh sign-in check.
David, 30 November about 10:55: "go for 1 December" (this book only). Planned start 05:05 AEST on 1 December; sign-in check
answered 200 at 10:59 on 30 November, to be repeated before starting.
**Changed, 30 November about 11:10** (David: "swap to Santa Maria a Vico"): on 1 December take **`MC5R-M2Q` images
1-1236** (the same count as agreed with the Defranceski session) instead of `MC55-FNT`, then stop. Images 1237-2156 are
not approved for that day.

All twelve ark lists are in `_scans/<WP>/arks.json`. Resume point = `scans.py missing WP --ranges`.
In the pane: paste the leaf functions from the skill's `leaf-cache.js`, load `window._A[WP]`, then
`leafPaced(WP,WP,a,b,9000,skip)`, `leafGrab(WP,75)` about every 11 minutes, `leafStat()`; `scans.py ingest WP <result file> --rm`.
`leafPaced` stops at the first failed leaf: read `halt.catalogue`; 401, 403 or 429 means stop and tell David.

**1 December, 05:32 AEST: not started.** The sign-in check answered 401 (signed out), as it had at 00:14; nothing was
fetched. The Defranceski session reported the same on its side at 00:14. `scans.py missing MC5R-M2Q` still shows
1-2156. To run: David signs in, then a fresh sign-in check, then images 1-1236 as approved.

**1 December, 11:52 AEST: done.** `MC5R-M2Q` images 1-1236 are held (2.4 GB); `verify` reports 0 bad or missing and no
two files are identical. No 401, 403 or 429 stopped a fetch. Along the way: started 06:56 after David signed in; image
786 passed the 40-second timeout once (sign-in 200, resumed); the app quit twice while batches were being saved; after
the second quit the pane was signed out until David signed in again. Resume point for the rest of the book: image 1237
(1237-2156 not approved). The book is downloaded, not read.

**1 December, 21:15 AEST: `MC55-FNT` and `MC55-RM9` downloaded.** Asked for by David the same day. `MC55-FNT` 1,236 of
1,236 held (1.1 GB) and `MC55-RM9` 1,337 of 1,337 (1.3 GB); for each, `verify` reports 0 bad or missing and no two files
are identical. No 401, 403 or 429 stopped a fetch. With the morning's `MC5R-M2Q` leaves, Falco took 3,809 leaves on
1 December. A hidden Browser pane slowed the page timers to about one leaf a minute; the shared skill's `leaf-cache.js` now
times with a Web Worker, at the same 9-second gap. Downloading is not reading (see the 30 November correction above).
Not started: `MC5R-M2Q` 1237-2156 and books 5-12.
