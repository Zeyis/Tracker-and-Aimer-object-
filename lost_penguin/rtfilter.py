import sys,json,re
T=[(r['youtube_id'],r['duration_s'],r['title']) for r in json.load(open(sys.argv[1])) if r.get('status') in ('lost','unverified_candidate','reupload_unverified_completeness') and r.get('duration_s')]
seen=set()
for f in sys.argv[2:]:
  for l in open(f):
    p=l.rstrip('\n').split('\t')
    if len(p)<5 or p[0] in seen: continue
    seen.add(p[0])
    m=re.match(r'(?:(\d+):)?(\d+):(\d+)$',p[3])
    if not m: continue
    s=int(m.group(1) or 0)*3600+int(m.group(2))*60+int(m.group(3))
    yr=re.match(r'(\d+)y',p[4]); 
    if not yr or int(yr.group(1))<15: continue
    if p[2] in ('penguinz0',): continue
    for tid,d,ti in T:
      if -15<=s-d<=3: print(f"{tid} {d}s {ti[:45]!r} <= {p[0]} {s}s {p[4]} [{p[2]}] {p[1][:70]!r} | {p[5][:120] if len(p)>5 else ''}")
