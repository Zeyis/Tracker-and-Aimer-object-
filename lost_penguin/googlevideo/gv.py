import csv,sys,json,re
csv.field_size_limit(10**9)
T={r['youtube_id']:(r['duration_s'],r['title']) for r in json.load(open(sys.argv[2])) if r.get('duration_s') and r.get('youtube_id')}
pat=re.compile(r'cr1t|cr1t1|critikal|penguinz0|mob o insane|gearsopedia|halo3tracker|gearssnipertracker|gak x colossus|artiic',re.I)
gears=re.compile(r'gears|\bgow\b|gow2|gow 2|longshot|torque',re.I)
named=[];gearsrows=[]
for r in csv.DictReader(open(sys.argv[1],errors='ignore')):
  t=(r['title'] or '')+' '+(r['description'] or '')
  if r['doc_id'] in ('6240500617948107952','-7327241710183509645') or pat.search(t):
    named.append(r)
  elif gears.search(t): gearsrows.append(r)
def row(r): return f"{r['doc_id']}\t{r['length']}s\t{r['estimated_date'][:40]}\t{r['title'][:90]}\t| {r['description'][:160]!r}\t| file={r['filename'][:60]}"
print('## NAMED HITS',len(named))
for r in named: print(row(r))
print('\n## gears rows',len(gearsrows))
for t,(d,ti) in T.items():
  h=[r for r in gearsrows if r['length'].isdigit() and -15<=int(r['length'])-d<=3 and re.search(r'snip|montage|tage|blind|2v2|boltok|headshot',r['title']+r['description'],re.I)]
  if h:
    print('\n#',t,ti[:50],d)
    for r in h[:25]: print('  ',row(r))
