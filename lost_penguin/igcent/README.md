# IGCent (igcent.com): lead from ChatGPT, being verified

Claim (relayed by the user from ChatGPT): IGCent records 9420–9428 index Charlie's lost Gears videos. ChatGPT's table:
| IGCent record | Original video |
|---|---|
| 9420 | 1st GoW montage (13mtpIO6VDo) |
| 9421 | 8th sniper montage (W5wdGKJLZRY) |
| 9422 | 8th montage trailer (KYL6cltoiMg) |
| 9423 | Multisnipe kill minitage (daS6-JCKnns) |
| 9425 | 7th sniper montage (A_V5fPel1iw) |
| 9427 | 2nd blindfire montage (g25CPr7BCwE) |
| 9428 | 6th sniper montage (j1DUxB8_-QE) |

## Verified here (2026-12-02)
- IGCent existed: a Joomla site with an HWDMediaShare-style video gallery. URL pattern `igcent.com/videos-92/mediaitem/<N>.html`; item 16902 is a Gears 3 video "Created on 14 January 2012". The domain now shows a HostGator placeholder.
- Wayback availability has captures for items 9416–9432: most on 2023-05-21 (the day community members saved Charlie's deleted watch pages), 9426 on 2023-11-03, 9417 and 9432 in June 2026. Page content can't be read from this container (web.archive.org TLS reset).
- The table above has NOT been checked against page content. Gallery sites of this kind usually stored YouTube embeds (title, description, thumbnail), not the files.
- Reddit source not verified (arctic-shift timed out); Lost Media Wiki page returns 403 to automated readers.
- Common Crawl listing of all `com,igcent)/` URLs across 2013–2023 is running (`igcent_cc_urls.txt`, when done).

## Wayback links (tap to view)
- 9416: www.igcent.com/videos-92/mediaitem/9416.html
http://web.archive.org/web/20230521221315/http://www.igcent.com/videos-92/mediaitem/9416.html
- 9417: www.igcent.com/videos-92/mediaitem/9417.html
http://web.archive.org/web/20260603155157/http://igcent.com/videos-92/mediaitem/9417.html
- 9418: www.igcent.com/videos-92/mediaitem/9418.html
http://web.archive.org/web/20230521221315/http://www.igcent.com/videos-92/mediaitem/9418.html
- 9419: www.igcent.com/videos-92/mediaitem/9419.html
http://web.archive.org/web/20230521221314/http://www.igcent.com/videos-92/mediaitem/9419.html
- 9420: www.igcent.com/videos-92/mediaitem/9420.html
http://web.archive.org/web/20230521221314/http://www.igcent.com/videos-92/mediaitem/9420.html
- 9421: www.igcent.com/videos-92/mediaitem/9421.html
http://web.archive.org/web/20230521221140/http://www.igcent.com/videos-92/mediaitem/9421.html
- 9422: www.igcent.com/videos-92/mediaitem/9422.html
http://web.archive.org/web/20230521221301/http://www.igcent.com/videos-92/mediaitem/9422.html
- 9423: www.igcent.com/videos-92/mediaitem/9423.html
http://web.archive.org/web/20230521221301/http://www.igcent.com/videos-92/mediaitem/9423.html
- 9424: www.igcent.com/videos-92/mediaitem/9424.html
http://web.archive.org/web/20230521221148/http://www.igcent.com/videos-92/mediaitem/9424.html
- 9425: www.igcent.com/videos-92/mediaitem/9425.html
http://web.archive.org/web/20230521221301/http://www.igcent.com/videos-92/mediaitem/9425.html
- 9426: www.igcent.com/videos-92/mediaitem/9426.html
http://web.archive.org/web/20231103225027/http://www.igcent.com/videos-92/mediaitem/9426.html
- 9427: www.igcent.com/videos-92/mediaitem/9427.html
http://web.archive.org/web/20230521221301/http://www.igcent.com/videos-92/mediaitem/9427.html
- 9428: www.igcent.com/videos-92/mediaitem/9428.html
http://web.archive.org/web/20230521221259/http://www.igcent.com/videos-92/mediaitem/9428.html
- 9429: www.igcent.com/videos-92/mediaitem/9429.html
http://web.archive.org/web/20230521221248/http://www.igcent.com/videos-92/mediaitem/9429.html
- 9430: www.igcent.com/videos-92/mediaitem/9430.html
http://web.archive.org/web/20230521221248/http://www.igcent.com/videos-92/mediaitem/9430.html
- 9431: www.igcent.com/videos-92/mediaitem/9431.html
http://web.archive.org/web/20230521221244/http://www.igcent.com/videos-92/mediaitem/9431.html
- 9432: www.igcent.com/videos-92/mediaitem/9432.html
http://web.archive.org/web/20260601235147/http://www.igcent.com/videos-92/mediaitem/9432.html

## Page content pasted by the user (2026-12-02)
"Cr1TiKaL's Unreal Tournament 3 Sniper Montage(all headshots)" (record number not given). Created by **igcompany** on 19 November 2011, 610 views. Category: Gameplay. Description: "this was all ranked and all off host". Tags: unreal tournament three Sniper montage Cr1TiKaL Gears of war halo longshot zoomer blindfire headshot All ranked call duty trailer. Footer: "Copyright © 2023 igcompany".
→ IGCent's operator imported Charlie's uploads in Nov 2011, while they were live, along with his original descriptions and tags. That's metadata, not evidence of stored video files.

## KEY FINDING (2026-12-02): IGCent stored the video files itself
Common Crawl CC-MAIN-2023-50 copy of `videos-92/mediaitem/65-pes-2010-trailer.html` (captured 2023-12-06) plays a LOCAL file through the HWDMediaShare MediaElement player:
`/media/com_hwdmediashare/files/48/56/5d/c7c37e5e14a753d8695a2cef86f8b1e1.flv` (plus thumbnails `.../48/56/5d/<md5>.jpg`).
→ Charlie's records (9420–9428) very likely had their own FLV copies on IGCent's server, imported from YouTube in Nov 2011 while the videos were live.
- Live igcent.com returns 403 for /media/ now. That sample FLV isn't in Wayback availability, and Common Crawl 2020-45/2023-14/2023-23 have no `media/com_hwdmediashare/files` keys.
- 34 mediaitem pages are in Common Crawl 2018–2023 (IDs 29–79 and 20203–20463); none in 9400–9499.
- The FLV paths for 9420–9428 are only in the Wayback captures of those pages (2023-05-21), which neither this container nor the web-fetch tool can read (web.archive.org blocked by policy). Next step: the user opens the Wayback URL list `web.archive.org/web/*/igcent.com/media/com_hwdmediashare/files/*` and the record pages.
- Full Common Crawl listing (94 crawls, 2013–2023): 5,701 unique igcent.com URLs. None is a Charlie record, no record in 9400–9499, and no `media/com_hwdmediashare/files` file. The gallery index (2019–2020 captures) only shows the newest items (20458–20463, created 2013).
