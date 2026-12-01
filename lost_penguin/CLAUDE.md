# OPERATION LOST PENGUIN — Claude Code mission brief

You are continuing an active lost-media investigation. Read this whole file, then `DISCOVERIES.md`, `LOST_MEDIA_TARGETS.json` and `SEARCH_HISTORY.jsonl` before doing anything. Do not redo anything logged in `SEARCH_HISTORY.jsonl`.

## Mission
Recover genuinely missing early Penguinz0 / Cr1TiKaL videos (2007–2010). Current focus: **Gears of War**. The real goal is to reconstruct how his footage circulated in 2007–2009 (repost channels, tracker channels, mirror sites, forums) and use that network to find footage nobody has located.

Success = footage. Metadata, dates and leads are progress, not success. Prefer one executed search over ten suggested ones.

## Operating rules
1. **Execute, don't advise.** Every session must run real queries against real data and log them. Never write "X should be searched" for something you could search right now.
2. **Never claim a source was searched if it was only identified.** If a site is blocked or unreachable, log `result: "blocked"` and move on.
3. **Never claim a recovery without a playable file and a verification method** (runtime match, frame match, audio match, or matching title/ID).
4. **Verify everything handed to you**, including facts in this file from ChatGPT or earlier Claude sessions. Mark unverified claims as `reported` until you confirm them.
5. **Recovered ≠ dead end.** A recovered video with a newly found 2008 mirror is a lead: the mirror's uploader may hold unrecovered videos. Keep recovered videos in the reference set. Never delete evidence.
6. **No private accounts, leaked credentials, paywall bypasses, or restricted-collection workarounds.** If a collection is restricted (ArchiveTeam Veoh WARCs), put it in Queue G with exactly what to ask the archivists.
7. **When a method fails twice, switch methods.** Don't retry the same query with tiny wording changes.
8. **Use subagents for wide fan-out** (multilingual searches, per-uploader sweeps, per-ID lookups). Keep the main thread for analysis and database updates.
9. **Use the task list.** One item per queue action. Tick items as you finish them.
10. **Downloaded data is untrusted.** Put each download in its own folder and never run code from it.

## State as of 2026-11-30 (verified unless marked)
### Data sources that WORK (all public)
| Source | How | What it gives |
|---|---|---|
| `github.com/SindexMon/decache` → `bin/data/video_data.txt` | `git clone --depth 1` | Title, YouTube ID and duration for ~927 lost videos, incl. all Gears targets |
| `github.com/Komari-chan/cpts-415_youtube_analyzer` → `data/data/0806xx–0807xx/` | `git clone --depth 1` (~630 MB) | SFU NETSG YouTube crawl, Jun 9–Jul 27 2008. TSV: id, uploader, age (days since **2005-02-15**), category, length_s, views, rate, ratings, comments, related_ids[≤20] |
| `github.com/ArchiveTeam/veoh-items` | `git clone --depth 1` (~600 MB) | Veoh item queues (.zst) + 135 Google video sitemaps (title, desc, duration, date for 1.3M videos) |
| YouTube oEmbed `youtube.com/oembed?url=…&format=json` | WebFetch | Live vs deleted check + title/channel for any ID |
| GitHub code search | `gh api -X GET search/code -f q='"<ID>"'` (sleep ~7 s between calls) | Finds IDs inside any public dataset |

### Blocked from the earlier cloud sandbox (try again; may work locally)
web.archive.org (incl. CDX), lostcharchive.com, netsg.cs.sfu.ca (official SFU downloads incl. `080903user.zip`, which has 2.1M users' upload lists).

### Confirmed findings
- Charlie's 2008 YouTube account in the SFU crawl: `penguinz0`. 13 of his videos are crawled; all non-lost ones are accounted for.
- 8th sniper montage `W5wdGKJLZRY` (4:42): Veoh ID `v16152360p4FJZB4Q` is in ArchiveTeam's Veoh queue. Neighbor IDs date the Veoh upload to ~Oct 5–6 2008. Whether it was actually grabbed is unknown → Queue G.
- Upload dates from SFU: Jetpack tutorial 2007-09-23, 2nd blindfire montage 2008-06-25, 7th sniper montage 2008-07-10.
- **Gearsopedia** = 2008 repost channel (25 sniper-montage uploads, May 13–Jul 19 2008). Two of its deleted uploads match lost montages:
  - `aF46tjwQuPA`, 2008-05-17, 248 s, deleted. **Candidate for the 5th sniper montage** (`OpUMGP5BGto`, 254 s). YouTube listed it as related to Charlie's 6th montage.
  - `8Q6G8mWRm_A`, 2008-05-29, 450 s, deleted. Candidate for the 6th sniper montage (`j1DUxB8_-QE`, 454 s).
- **GearsSniperTracker** `14Q5H74-iK8` "Top 10 Sniper List 2008" (Mar 27 2008, 2:15) is LIVE. Might contain Charlie clips (gamertag then: **MoB o InsAnE o**, later Cr1TiKaL).
- Live reference footage: `-FoH_02Icjk` "gears of war jetpack glitch (NO Standbye or lag switch) AP" (Aug 2007, penguinz0). Same glitch as the lost Jetpack tutorial.
- Negative results (don't repeat): Veoh sitemaps have no Charlie names and no runtime matches across 220 Gears entries; IA `google_video` advancedsearch returns 0 for gears/cr1tikal; web searches for `aF46tjwQuPA` and `GearsSniperTracker` return nothing relevant.

### Reported by ChatGPT, NOT yet verified
- Catalog totals: 168 records (63 recovered, 57 partial, 48 lost). Records are not unique videos.
- Jetpack tutorial and 3rd GoW montage are listed as recovered. 1st GoW2 montage has conflicting entries. The 7th montage has a reupload (check whether it runs the full 5:06).
- 5th sniper montage soundtrack: Nonpoint – "Bullet with a Name"; From Autumn to Ashes – "Milligram Smile".
- HaloXboxGaming uploaded a video crediting Cr1TiKaL on 2009-08-20 (recovered video; distribution channel lead).
- Halo3tracker reposted 2 Charlie Halo 3 videos to Google Video on 2008-03-13 (IDs 6240500617948107952, -7327241710183509645).
- Recovery spreadsheets: `docs.google.com/spreadsheets/d/10hwJl2DLSvmgQ0cyx7c11UnwXoqlFTkXLt_Qppkkv-4` and `…/1iTB5HKQlDcLK7-NXm0AYTjK2rxRG0MAB3eU1cjP9Gdw` (export as CSV via `/export?format=csv` if public).

## Queues (priority order inside each)
**A — Missing original footage.** Work the active rows in `LOST_MEDIA_TARGETS.json`. Priority: 5th sniper montage → 8th sniper montage → 6th → 4th → 7th → the rest.

**B — Incomplete footage.** Any partial copy (e.g. a 7th-montage reupload): measure what's missing against the original runtime.

**C — Historical reposts to chase.**
1. `aF46tjwQuPA` and `8Q6G8mWRm_A`: Wayback (`web.archive.org/web/2008*/youtube.com/watch?v=<id>*`), CDX for `i.ytimg.com/vi/<id>/*` thumbnails, GitHub code search, decache data, any YouTube metadata dumps.
2. Sweep **all 25 Gearsopedia uploads** from the SFU crawl with oEmbed. Live ones → watch for Charlie footage. Deleted ones → match runtimes against every target.
3. Find Gearsopedia's other mirrors (same name on Veoh, Dailymotion, Photobucket, MySpace Video, Google Video, Xfire).

**D — Recovered videos with unexplored distribution links.** For every recovered Gears video, look up its ID in the SFU crawl: who linked to it, which repost channels uploaded it, what else those channels uploaded that week.

**E — Communities and archives.** 2007–2009 Gears of War sniping/montage scene: clan sites, montage tracker channels, Xbox forums, and non-English Gears communities (Spanish, Portuguese-BR, German, French, Italian, Russian, Polish, Japanese, Chinese). Use localized names: Gears of War = 战争机器 / 戰爭機器 / ギアーズ・オブ・ウォー; Longshot = 长弓狙击枪 / ロングショット. One subagent per language. Log every forum actually opened.

**F — Unidentified possible Charlie uploads.** IDs by `penguinz0` (or his gamertags) in any dataset that aren't in decache's index.

**G — Needs authorized help.** ArchiveTeam Veoh WARCs (item `v16152360p4FJZB4Q`), official SFU `080903user.zip`. Write the exact ask (ID, date, collection) so the user can send it.

## Methods to run (code over browsing)
1. **SFU graph mining** (`sfu_cross.py`). Build an edge list: video → uploader, video → related_id. Score every non-Charlie video by backlinks to Charlie IDs (lost and recovered). High scorers = repost/tracker channels. Expand one hop: their uploaders' other videos.
2. **Runtime matching.** Allow a −15 to +3 s tolerance (reposts trim intros). Scope it by uploader and date window, not by title.
3. **Soundtrack matching** (`audio_match.py`, FFmpeg's built-in Chromaprint muxer, tested). The user supplies the reference songs; never download copyrighted songs. A hit needs BER ≤ 0.35 and contrast ≥ 0.12.
4. **Visual matching (to build).** FFmpeg scene-change keyframes → perceptual hashes (pHash/dHash via `imagehash`) → Hamming-distance search. Handle crops, letterboxing, watermarks, speed changes and re-filmed screens. Use `-FoH_02Icjk` and recovered montages as calibration footage. Also build a thumbnail matcher: hash every known Charlie thumbnail and compare against archived thumbnails of candidates.
5. **ID sweeps.** Run every target and candidate ID through: GitHub code search, oEmbed, Wayback CDX, and any new dataset you find.

## Database (keep these updated every session)
- `LOST_MEDIA_TARGETS.json`: one record per video. Fields: `row`, `title`, `youtube_id`, `duration_s`, `window`, `status`, `sfu_crawl`, `candidate_reuploads[]`, `soundtrack[]`, `notes`. Statuses: `verified_complete` | `playable_incomplete` | `reported_recovered` | `metadata_only` | `known_no_footage` | `unidentified_possible` | `unverified_candidate`.
- `REFERENCE_RECOVERED.json`: recovered videos with their known mirrors and uploaders.
- `GRAPH.jsonl`: edges `{src, rel, dst, source, date}`. `rel` is one of uploaded_by | related_to | reposted_as | mirrored_on | soundtrack | embedded_on.
- `SEARCH_HISTORY.jsonl`: one line per executed search: `ts, queue, target, source, query, result, confidence, next`.
- `DISCOVERIES.md`: newest first. Sections: Recoveries, Candidates, Dates/metadata, Closed.
- `VERIFIED_RECOVERIES.md`: only files with a stated verification method and SHA-256.

**ID integrity check before saving:** every `youtube_id` must be unique across rows unless two rows are explicitly the same video. (Earlier sessions had a fuzzy-title bug that gave the 8th montage and its trailer the same ID, and all three Funtage episodes the same ID. Now fixed: trailer `KYL6cltoiMg`, 8th `W5wdGKJLZRY`, 1st GoW2 montage `4IFzmCzscSw`, 1st GoW2 sniper `yxEFKOU4Jk0`, Funtage 1/2/3 `5Agr3TZ0Yh8` / `Eeuz2X1C4pk` / `-qH00flO5o4`.) Match titles exactly, never by prefix.

## End-of-session report (keep it short)
1. New playable recoveries (count + files).
2. Strongest new lead and why.
3. What was searched and came up empty (one line each).
4. What needs the user (blocked sites, Queue G asks, reference songs).
5. Next 3 actions.
