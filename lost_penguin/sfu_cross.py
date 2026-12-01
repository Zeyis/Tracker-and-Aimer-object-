"""Cross-reference SFU 2008 YouTube crawl with decache's title index.
Usage: sfu_cross.py SFU_DATA_DIR DECACHE_VIDEO_DATA UPLOADER TARGET_IDS_TSV"""
import sys, os, datetime as dt

root, dec, uploader, tgt = sys.argv[1:5]
titles = {}
for line in open(dec, encoding="utf-8", errors="replace"):
    p = line.strip().strip('"').split("|")
    if len(p) > 1:
        titles[p[1].split(",")[0]] = p[0].replace("+", " ")
targets = dict(l.rstrip("\n").split("\t", 1) for l in open(tgt, encoding="utf-8"))
base = dt.date(2005, 2, 15)  # age offsets line up with YouTube launch date (verified: 7th montage -> Jul 2008)
recs = {}
for d, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".txt") or f == "log.txt":
            continue
        for line in open(os.path.join(d, f), encoding="utf-8", errors="replace"):
            p = line.rstrip("\n").split("\t")
            if len(p) < 9:
                continue
            recs.setdefault(p[0], (p, os.path.basename(d)))
print(f"# {len(recs)} unique crawled videos")
print("\n## Uploader's videos (date = crawl age offset)")
for vid, (p, crawl) in sorted(recs.items(), key=lambda kv: int(kv[1][0][2]) if kv[1][0][2].isdigit() else 0):
    if p[1] == uploader:
        up = base + dt.timedelta(days=int(p[2])) if p[2].isdigit() else "?"
        tag = "LOST-GEARS" if vid in targets else ""
        print(f"{vid}\t{up}\t{p[4]}s\tviews={p[5]}\t{titles.get(vid,'(not in decache index)')}\t{tag}")
print("\n## Other uploaders whose related-list contains a lost Gears ID")
for vid, (p, crawl) in recs.items():
    if p[1] == uploader:
        continue
    hits = [r for r in p[9:] if r in targets]
    if hits:
        print(f"{vid}\t{p[1]}\t{p[3]}\t{p[4]}s\tviews={p[5]}\trelated->{','.join(hits)}")
