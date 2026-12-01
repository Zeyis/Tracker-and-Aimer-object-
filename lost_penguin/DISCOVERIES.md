# Discoveries — Gears of War (unrecovered only)

## Round 17 (2026-12-02): foreign/niche sweep, TheTVDB, GameFront
- **"Avoiding Danger by Flying" is not lost**: it is live on penguinz0 as `aewDkL0Bn_o` (0:52, uploaded 2009-02-02). Found via TheTVDB's penguinz0 episode list (S2009E02, created 2021). Vysteriuh `wXeQq9Wl3Ug` and MaskedWindy `GcPJoGQBqHU` are reposts.
- TheTVDB and IMDb only list videos that are still live (2007: 7, 2008: 3, 2009: 5), so they don't help with the lost ones.
- Ustream `rebar-victimo`: no Wayback capture (5 URL forms), no IA item, no web mention.
- Native-script searches (zh-Hans 战争机器 狙击 集锦 / TGBUS / A9VG; zh-Hant 戰爭機器 狙擊 集錦 / 巴哈姆特; ja ギアーズオブウォー スナイパー 神プレイ集; ko 기어스 오브 워 스나이퍼 매드무비; ru снайпер монтаж; pt/es/pl), plus site-restricted my.mail.ru/pandora.tv/ok.ru/rutube/tudou/youku/nicovideo/fc2/daum/mgoon/cda/coub: nothing about Charlie's Gears videos.
- Wayback for other YouTube URL forms of all 23 missing IDs (`wayback-fakeurl.archive.org/yt/`, `/v/`, `/embed/`, `youtu.be`, thumbnails, `get_video_info`, feature= variants): no video captures. The only hits are `/embed/` and `/v/` pages saved in 2021–2026, after the videos were deleted.
- GameFront (FileFront's successor, where Gearsopedia submissions were hosted): the ArchiveTeam items are restricted (Queue G). The 2,084 public `ds_gamefront_*` mirrors in `warczone` have readable CDX indexes, and a filename scan of them is running.

## Round 16 (2026-12-01): Gearsopedia's sister channel is VYSTERIUH
- Found through the Common Crawl 2012 index (Gearsopedia channel page 2012-01-29), which led to the Gearsopedia blog (`gearsopediainfo.blogspot.com`, 16 posts). The 2009-11-08 post says Vysteriuh is their channel "for posting funny console gaming videos … every other video can't be from Doom or Cr1tikal".
- Vysteriuh (75 uploads, all live) has **`KF4I5oqu_4A` "Cr1TiKaLs Boltok Headshot Funtage" (106 s)**, a second independent copy of the lost Boltok comedy-tage (104 s), so that recovery is confirmed. It also has `wXeQq9Wl3Ug` "Avoiding Danger By Flying" (52 s, "Submitted by Cr1TiKaL"), which is on no list.
- No Vysteriuh copies of Funtage 1–3, the Hammerburst minitage, the Horde comedy-tage or the short GoW2 clips.
- Gearsopedia required **download links** with submissions (FileFront early on), and posted to the forum `gearsopedia.net` "Top Plays Submissions". Those forum threads (Wayback) may hold FileFront links to Charlie's original files.

## Round 14 (2026-12-01): RECOVERIES — 6 lost Charlie videos that weren't on decache's list
The player data in the 2012 saved watch pages lists related videos with author, title, length and views. Of 82 penguinz0 entries, **6 are deleted and missing from decache's lost index, and every one has a live copy with a matching title and length**: Time Bomb, 2nd Ricochet Torque Bow, Ricochet Torque Bow, GoW2 minitage, Boltok comedy-tage, and MW2 Throwing Knife. Details: `VERIFIED_RECOVERIES.md`. Not downloaded/hashed yet.

## Round 13 (2026-12-01): Gearsopedia network + MLG GameRoom
### Leads
- Gearsopedia had a **sister channel for lighter/funny videos**. The live time-bomb repost says such videos "normally would be sent to …" (name cut off in the search snippet). Charlie's lost **Funtages, Boltok comedy-tage and Hammerburst minitage** are exactly that genre. Common Crawl lookup of the full description is running.
- Gearsopedia ran a weekly **Top Plays** show from viewer submissions (public address GearsopediaTopPlays@gmail.com), plus "Gearsopedia Minute" and sniper tournaments, and had staff ("GoP staff").
- **MLG GameRoom** (`gameroom.mlgpro.com`) was the 2008–09 "better quality" mirror host for Gears montages; Wayback has `/view/` pages from 2008–2010. Its IDs are not YouTube IDs, so finding Charlie there needs a title/URL listing (Wayback CDX for `gameroom.mlgpro.com/view/*`, blocked here).

## Round 12 (2026-12-01)
### Closed
- Searching YouTube for Charlie's exact description text found no renamed reposts.
- Common Crawl 2013–2017: 0 captures of any lost watch page.
### Untested lead (blocked)
- Charlie's own streams where he reacts to old Gears footage could show lost montages from his own files: `HJ5V8HM1NzE` "Super Cool Gears Montage From 2007", `tQGjeCmAAA4` "This Game Changed My Life", `RyPBXhKMsIE`, `ITBQVJz2ZIc`. Checking them needs yt-dlp (metadata/subtitles), which the session's permission classifier blocks.

## Round 11 (2026-12-01): 8th sniper montage, Veoh copy archived in 2024
### CLOSED (user checked the JSON)
- The Veoh entry was an **external pointer** to YouTube `W5wdGKJLZRY` created by the `veohRSS` auto-indexer (989,884 videos). `src` is empty, so there was never a Veoh-hosted file. The Veoh Queue G ask is moot. Gained: original description "All off host No dots No set ups All ranked", tags, 282 s confirmed.
### Original notes
- Veoh `v16152360p4FJZB4Q` (the Oct 2008 Veoh copy of **Cr1TiKaL's 8th Gears of War sniper montage**, `W5wdGKJLZRY`, 282 s) was **still live on Veoh in Jan 2023 and on 2024-11-04**, per Wayback:
  - watch page: http://web.archive.org/web/20241104220654/https://veoh.com/watch/v16152360p4FJZB4Q
  - player JSON (holds the mp4 URL): http://web.archive.org/web/20241104220655/https://veoh.com/watch/getVideo/v16152360p4FJZB4Q
- 2024-11-04 falls inside ArchiveTeam's Veoh shutdown grab, so the video file was very likely saved. The raw WARCs are restricted, but Wayback replays them publicly.
- To do: open the JSON, copy the `src` mp4 URL, open `http://web.archive.org/web/2024/<mp4 URL>`, and download it. Verify by runtime (282 s) and the title.

## Round 10 (2026-12-01): Google Video
### Closed
- ArchiveTeam's Google Video index (5.4M videos, IA `google_video`) has **no Charlie Gears uploads**. 2,320 Gears rows were runtime-matched against every target: all other players or unrelated videos.
- ChatGPT's "Halo3tracker reposted 2 Charlie Halo videos to Google Video": both docids exist, but they are Halo3tracker.com's **own** tutorials (~70 of them), and their runtimes don't match Charlie's (295 vs 325 s, 127 vs 142 s). Downgraded to unlikely.

## Round 9 (2026-12-01): off-YouTube sources
### Strongest lead: Gearsopedia had its own website
- **www.gearsopedia.com** Wayback snapshot **2008-05-28** (11 days after Gearsopedia posted `aF46tjwQuPA`): http://web.archive.org/web/20080528003249/http://www.gearsopedia.com:80/
- **gearsopedia.net** + **forums**, July 2008: http://web.archive.org/web/20080703180649/http://www.gearsopedia.net:80/ and http://web.archive.org/web/20080703122935/http://www.gearsopedia.net:80/forums/
- Later: gearsopedia.com 2009-07-13, 2010-02-27; gearsopedia.org 2011-07-10.
- web.archive.org is blocked from this sandbox, so a human has to open these. Look for: a montage list naming Cr1TiKaL, embedded players (YouTube IDs or self-hosted .flv), and forum threads.
### Closed
- IA has no `youtube-<id>` copy of any lost Gears ID. Of 1,967 penguinz0-related tubeup items, none is on decache's lost list (all archived 2016+).
- Reddit (Arctic Shift): no post links any lost ID.
### Queue G
- ArchiveTeam GameTrailers grab (`archiveteam_gametrailers`, 432 items) is access-restricted (401). Ask: "Can someone grep the GameTrailers megawarc CDXs for user-movie URLs containing cr1tikal / critikal / penguinz0 / gearsopedia?"

## Round 8 (2026-12-01)
### Leads
- The deleted 5th-montage candidate `aF46tjwQuPA` had these live **sniper ranking videos** in its 2008 related list: `-S0qBB3eQ30` (paintballa13x, 3:46), `DIzKf4J3vb4` (IIF4TAL1TYII, 6:43), `wfUr1J_gtcc` (gearssnipacritic, 2:51), `14Q5H74-iK8` (GearsSniperTracker). YouTube grouped them with the montage, so they are the most likely to show Charlie clips.
- More 2008 "PLAYER :: ..." repost channels: **GowMontages** (2007–08), **GearsofWarStudio** (2009, GoW2) and gearsofwarman1. None hosts a live Charlie repost.
### Closed
- 49 IDs in the related lists of the deleted candidates: 32 dead, 17 live, no Charlie copies.

## Round 7 (2026-12-01)
### Candidates (playable)
- **Boltok Headshot Montage (Comedy tage) `yXyltR-CDIE`** (104 s, deleted, not in decache) → **`QN0kcVF369Y`** "MoistCr1tikal headshot only funtage gears of war? (Penguinz0)", 103 s, LIVE, channel "Lost cr1tikal videos". Runtime is off by 1 s and the description fits. Not frame-verified: no reference frames exist (deleted-video thumbnails are gone). Needs a human to watch for Boltok-only headshots.
### Distribution / scene
- `R1UM5wD8_Jo` **"Artiic vs Cr1TiKaL"** (akatsuki0092 = ArTiiC's own channel, ~2008), LIVE: original third-party footage of Charlie playing a Gears melee 1v1.
- ~25 live 2007–2008 "Top N Gears snipers" tracker videos found (list in yt_search_scene_and_trackers.txt). Those labeled "With Footage" (gearssnipercritic101 `mBsNvtzC-BE`, `fI4v6AhLqgE`) could hold Charlie clips.
- Community channels doing the same hunt: Cr1TiKal Archive (new video `z-IsREE3__M` "2 Lost Penguinz0 Videos Have Been Found"), Lost cr1tikal videos, PiratingSelfExpression, Minochi, Nobody37.

## Round 6 (2026-12-01): non-English and foreign platforms
### Closed
- Web search in Chinese, Japanese, Russian, Spanish, Portuguese, German and French: no Charlie Gears footage anywhere outside the English tracker sites.
- Dailymotion API: 2,576 Gears videos from 2008–2013 scanned, runtime-matched against every lost target: 0 plausible (all press/other players).
- Niconico snapshot API: no Charlie content; the JP Gears scene was campaign playthroughs.
### Blocked / not attempted
- Bilibili (anti-bot), RuTube (no data), VK (needs login).
### Lead
- The 2008 Gears 1v1/2v2 scene around **GaK x CoLoSsUs** (Charlie's 2v2 partner) is still live: `-397xzbpxeU` (akatsuki0092, which also linked Charlie's 7th montage), `c8cAZBr_eps`, `e2vzHoX0K1k` (Cor Bry), `49v3Uif4N5Q` (MLGxRAINMANx). These uploaders are the best bet for clips of the lost 2v2 #1.

## Round 5 (2026-12-01, full network)
### Recoveries (title + runtime verified, not frame-verified)
- **GoW2 Time Bomb Montage `pV-xfbMqJhQ`** (penguinz0, Aug 10 2009, 174 s, deleted, NOT in decache): Gearsopedia's live `u8FRzp6S61o` is 174 s with a matching title => complete copy. Community already had it (Nobody37 `PvRzsAnul6A`), so not a new find, but it proves Gearsopedia copies are full-length.
### New lost target
- **`yXyltR-CDIE` Cr1TiKaL's Gears of War Boltok Headshot Montage (Comedy tage)**, 104 s, deleted, not in decache's lost list.
### Dates/metadata (VERIFIED)
- **5th sniper montage `OpUMGP5BGto`** was still live on **2012-02-29**. Source: Common Crawl watch page preserved in IA item `penguinz0-html-files` (sha256 in LOST_MEDIA_TARGETS). Uploaded Apr 3 2008, 3,941 views, soundtrack Nonpoint "Bullet with a Name" + From Autumn to Ashes "Milligram Smile" (ChatGPT claim now verified). It was deleted after Feb 2012, so 2012–2015 mirrors are possible.
- IA `penguinz0-html-files` holds 20 such 2012 pages (incl. GoW2 Time Bomb, Hammerburst minitage, Horde, 1st/3rd GoW2 montages, Double Torque Bow, Teamwork Fail, GoW2 ending, 2009 channel page).
### Distribution network (Queue C/D)
- Gearsopedia reposted Charlie under the title style **"Cr1TiKaL :: …"**. Still LIVE: `u8FRzp6S61o` GoW2 time bomb, `9of_Z_7W--k` 2nd Ricochet Torque, `9Sl9TEXnSJc` Torque Bow Ricochet, `vLFdELKUl18` GoW2 Minitage. Second-hop mirrors: GameZoneGenaration `eBNdWsj0L5I`, get4control `mRQK_1jjSC8`. Sister channel **Shockopedia** (BioShock 2) uses the same style.
- So the deleted Gearsopedia `aF46tjwQuPA` was most likely titled "Cr1TiKaL :: 5th … Sniper Montage" (unproven).
### Candidates
- New lost target found missing from our file: **`13mtpIO6VDo` Cr1TiKaL's 1st GoW montage {all ranked}** (253 s). Runtime-compatible with aF46tjwQuPA too, but aF46 was "related" to the 6th montage.
- To check: Cr1TiKal Archive compilations `yf9GxQuakbI` ("Almost 6 Hours Of Deleted Penguinz0 Videos"), `Jar7C33QD8Q` ("Comeback Gears of War Montage"), `k72KlDT73FQ` ("EPIC Gears of War 2 Montage"), and Critikal Chronicles `aO0Z-CNCvpQ` ("Montages Saga", 39 min).
### Closed
- `hsvmyBXDRyY` = Phatpea's montage; `aXKCWYJNv6U` = glitch video. 9 live Gearsopedia uploads are other players.
- Every lost Gears target ID and the deleted candidates have no 2008 Wayback capture of the watch page.

## Round 4 (2026-12-01)
### Candidates (weak: runtime-only, titles unknown)
One-hop sweep of the 11 channels whose related lists point at Charlie videos (261 uploads, `sfu_one_hop.txt`):
- 5th montage (254 s): `aXKCWYJNv6U` BAMFtg 04-28 248 s; `d0ZMvdgonWI` maddogo12345 05-23 248 s; `klnGJp0jlpo` maddogo12345 05-24 244 s; `331xp0Jk2Ac` crackbabymilkbone89 06-19 257 s. Three reposts at exactly 248 s (Gearsopedia, BAMFtg, maddogo) is worth a look: they may be the same trimmed file.
- 4th montage (238 s): `xxZITxWRPnU` maddogo12345 06-08 233 s.
- 2v2 #1 (229 s): `SQaZJbILRFY` maddogo12345 04-17 222 s; `VCzMPltMoC8` crackbabymilkbone89 06-04 220 s.
### New sources found (not yet opened: blocked here)
critical.dad (penguinz0 recovery tracker), Lost Media Wiki page + forum threads 7933 and 12967, archive.org `creator:"penguinz0"`, YouTube @Cr1TiKal_Archive.
### Closed
- 2nd blindfire montage: all runtime hits in these channels predate its 2008-06-25 upload.

## Round 3 (2026-12-01)
### Candidates
- Full Gearsopedia sweep (25 uploads, `sfu_gearsopedia.txt`). Two more **6th-montage runtime candidates**: `K2p0NgGM-HY` (2008-05-13, 439 s) and `hsvmyBXDRyY` (2008-05-14, 440 s), in addition to `8Q6G8mWRm_A` (450 s). Live/deleted status unknown: oEmbed is blocked here.
- `h7Ujhs6leNo` (Gearsopedia, 175 s) is runtime-compatible with the *recovered* 3rd GoW montage (181 s). If it is live, it is a calibration point: it would show whether Gearsopedia reposted Charlie's footage at all.
### Closed
- Gearsopedia `wc7hwU2QUQc`, `zmdgCRcW0cE` and `aQ-V3xWKfkg` (294–301 s) were uploaded before the 7th montage (2008-07-10), so they can't be reposts of it.
- GitHub code search: 0 hits for all 25 Gearsopedia IDs.
### Blocked this session
- Wayback/CDX, YouTube oEmbed, docs.google.com, lostcharchive, netsg.cs.sfu.ca: all refused by the network proxy (curl and WebFetch).


## Round 2: new leads
### Deleted Gearsopedia reposts that match lost montages
Gearsopedia was a repost channel that uploaded ~25 sniper montages from May–Jul 2008 (SFU crawl).
| Lost video | Original | Candidate repost | Uploaded | Runtime | Status |
|---|---|---|---|---|---|
| **5th sniper montage** (priority) | OpUMGP5BGto, 254s, Apr 3 2008 | **aF46tjwQuPA** | 2008-05-17 | 248s (−6s) | deleted; YouTube listed it as related to Charlie's 6th montage |
| 6th sniper montage | j1DUxB8_-QE, 454s | **8Q6G8mWRm_A** | 2008-05-29 | 450s (−4s) | deleted |
→ Run Wayback / cache-scanner / thumbnail lookups on these two IDs as if they were Charlie originals.

### Possible partial footage (live)
- GearsSniperTracker **14Q5H74-iK8** "Top 10 Sniper List 2008" (Mar 27 2008, 2:15) — linked from the 5th-montage candidate. Watch for MoB o InsAnE o / Cr1TiKaL.

### Dates now pinned (SFU crawl)
- Jetpack tutorial: uploaded 2007-09-23 (4,115 views by Jun 2008)
- 2nd blindfire montage: 2008-06-25
- 7th sniper montage: 2008-07-10
- 8th sniper montage: Veoh copy ~2008-10-05/06; Veoh ID is in ArchiveTeam's queue

### Reference footage (not lost)
- **-FoH_02Icjk** "gears of war jetpack glitch (NO Standbye or lag switch) AP", Aug 5 2007, still LIVE on penguinz0. Same glitch as the lost Jetpack tutorial: good visual reference for frame matching.

### Closed
- 3 penguinz0 IDs missing from the decache index are all live (Gears jetpack glitch, Blacksite final battle, Turok knife montage); none are lost.
- Rows 11 (3rd GoW montage) and 76 (1st GoW2 montage) excluded as recovered, per your catalog check. Row 66 (7th) kept until the reupload is confirmed complete (original 5:06).

## Round 1
- Veoh `v16152360p4FJZB4Q` confirmed in ArchiveTeam's Veoh item queue.
- 1.3M Veoh sitemap records: no name hits, no runtime matches.

## Playable recoveries: 0
