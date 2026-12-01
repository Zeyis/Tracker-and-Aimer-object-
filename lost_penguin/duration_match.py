"""Match lost-video targets against the Veoh sitemap index by duration (+/- tol) and keyword.
Usage: duration_match.py INDEX.tsv TARGETS.json"""
import sys, json, re

idx, tgt = sys.argv[1], json.load(open(sys.argv[2]))
kw = re.compile(r"gears? ?of ?war|\bgow ?2?\b|\bgears ?2\b|torque ?bow|boltok|longshot|cr1t|critikal|insane o", re.I)
rows = []
for line in open(idx, encoding="utf-8"):
    p = line.rstrip("\n").split("\t")
    if len(p) < 8 or not p[3].isdigit():
        continue
    if p[6][:4] not in ("2007", "2008", "2009", "2010"):
        continue
    if kw.search(p[1] + " " + p[2]):
        rows.append(p)
print(f"# {len(rows)} candidate rows 2007-2010 with gaming keywords", file=sys.stderr)
for t in tgt:
    secs, tol = t["duration_s"], t.get("tol", 2)
    hits = [r for r in rows if abs(int(r[3]) - secs) <= tol and t["window"][0] <= r[6][:10] <= t["window"][1]]
    print(f"\n## {t['title']} ({secs}s, {t['window'][0]}..{t['window'][1]}): {len(hits)}")
    for r in hits:
        print(f"   {r[0]} | {r[3]}s | {r[6][:10]} | {r[4]} | {r[1][:70]} | {r[2][:110]}")
