# Common Crawl 2012 URL index reader

`https://data.commoncrawl.org/projects/url-index/url-index.1356128792` is the 2012 crawl's B-tree URL index ("common_crawl_index" format), and it is still online.
- Header: uint32 LE block size (65536), uint32 LE index-block count (2644). Every block starts with 8 bytes of padding (block 0's are the header).
- Index blocks: uint32 child ptr, then (key\0, uint32 ptr)* ; a key is the lower bound of the ptr that follows it.
- Data blocks: (key\0 + 32 bytes `<qqiqi`: arcSourceSegmentId, arcFileDate, arcFilePartition, arcFileOffset, compressedSize)*.
- Keys: reversed host + path/query + ":" + scheme, case-sensitive, query in raw order, e.g. `com.youtube.www/watch?v=OpUMGP5BGto:http`.
- The server throttles (SlowDown); `ccidx.py` backs off.

Result: the only Charlie watch pages in the 2012 crawl are the 8 already in IA `penguinz0-html-files` (5th sniper montage, 1st/3rd GoW2 montage, Horde, Hammerburst, Double Torque Bow, Teamwork Fail, GoW2 ending).
