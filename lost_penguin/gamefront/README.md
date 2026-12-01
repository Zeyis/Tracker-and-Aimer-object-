# GameFront (ex-FileFront) — public warczone mirror scan

Gearsopedia required FileFront download links with clip submissions (Round 16). FileFront became GameFront, which Archive Team grabbed in 2015–2016.
- `archiveteam_gamefront_*` items: **access-restricted** → Queue G (not worked around).
- `ds_gamefront_*` (2,084 items, collection `warczone`): public CDX and WARC. `gfscan2.sh` streams each CDX and lists media records under Gears/montage keywords and `/files/` pages named like Charlie. Files are pulled by HTTP byte range from the public WARC, using the CDX offset and length.
- Media layout: `media1.gamefront.com/pub2/<Game>/Media/Videos_and_Trailers/User_Videos/<Month_Year>/<file>`.

## Extracted and checked
| File | Source item | Runtime | SHA-256 | Verdict |
|---|---|---|---|---|
| `Gears_of_War_2/.../User_Videos/November_2008/gearsopedia.wmv` (Windows Movie Maker, 640×480) | ds_gamefront_20151101194324 @8367149790 | 61.43 s | 9b00c2bbf50a9cf47d59944d5a0c917077cd55952d504d28c1c6f4e13359b2aa | GameFront file 12404572, added 2008-11-20, 149 downloads, description "Entry in the first month of top ten gearsopedia." GoW2 kill clip; the player's red gamertag reads roughly "M…… xX S…", not Cr1TiKaL. Not the Hammerburst minitage (60 s) as far as can be seen; unidentified. |
| `Gears_of_War/.../User_Videos/August_2008/Tripshotty.mpg` | ds_gamefront_20151110063127 @9422356899 | 10.0 s | — | GoW1 shotgun triple by SILVERRESISTANCE. Not Charlie. |
| page `files/23476695/Cr1tikalBG_zip` | ds_gamefront_20151101222624 | — | — | 1.26 MB zip added 2013-07-03, 0 downloads; the page says the file is missing. Not relevant (2013). |
| page `files/25254754/penguinz_mp4` | ds_gamefront_20151112202159 | — | — | 13.58 MB added 2015-10-02; the page says the file is missing. Not relevant (2015). |

## Scan result (2,082 of 2,084 CDX read; 27 of them use `archiveteam_gamefront_*.cdx.gz` naming; 2 failed repeatedly)
- Gears 1/2 `User_Videos` media actually captured: only 6 files (listed above or below): Tripshotty.mpg (Aug 2008), "Gamers Domain Gears of war head Shots.wmv", "Gears Of War 2 Montage.wmv" (ToFatForMe), "I4BI 3RD MONTAGE.wmv", gearsopedia.wmv (Nov 2008) and "SH . LN 2 . T . T SM day.wmv". None is by Cr1TiKaL.
- `/files/` pages named Gearsopedia: 12404572 (2008, above) plus about 30 from 2010–2012 (Gearsopedia Top 5 / GoW3 era, IDs 20M+). No page or file is named Cr1TiKaL, penguinz0 or MoB.
