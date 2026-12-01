# Sina Video (新浪视频) / early Bilibili — SaveTheWeb public mirror

- `saveweb_sinavideo_*` (2,893 items, collection `warczone`, public) is SaveTheWeb's 2026 grab of Sina Video before Sina Cloud shut down on 2026-09-16. Phase 1 covered about 1M early Bilibili videos hosted on Sina (c. 2009–2012), many no longer on Bilibili.
- Each item has a public CDX. The `api.ivideo.sina.com.cn/public/video/play?...video_id=` JSON records hold `title`, `length` (ms), `create_time` and `description`. `sinaharvest.py` range-fetches those records from the `.warc.zst` (independent zstd frames, no dictionary), about 250 titles per item.
- Goal: search titles for 战争机器 / Gears / Cr1TiKaL / 狙击 集锦 etc. and match lengths against the missing runtimes.
- ArchiveTeam's own `archiveteam_sinavideo` (67,574 items) is access-restricted → Queue G.

## Other similar grabs (all access-restricted → Queue G)
archiveteam_fc2 (FC2, JP), archiveteam_wretch (無名小站, TW), archiveteam-yahoovideo, archiveteam_xfire, archiveteam_blip, archiveteam-fileplanet, archiveteam_ignsites, archiveteam_gametrailers. The `warczone` collection's only public `ds_` mirror is GameFront (see `../gamefront/`).

## Status (2026-12-02): harvest stopped at the 2-hour background limit
- 341 of 2,893 items harvested, 55120 titles. Columns: video_id, length_ms, create_time, title, description.
- Gears/Cr1TiKaL matches: `gears_titles_partial.tsv`. All are 战争机器2 HD footage segments (Mar 2009, 15–22 min) or Gears 3 E3/beta clips (2010–11). No Cr1TiKaL/penguinz/MoB titles.
- Runtime check (Gears/sniper/montage/集锦 titles within −15/+3 s of a missing video): no fits.
- Items done are listed in `items_done.txt`. The harvester skips finished items, so it can resume.
