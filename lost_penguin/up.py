import glob,sys,datetime,json
base=datetime.date(2005,2,15)
U=set(sys.argv[2].split('|'))
T=[(r['youtube_id'],r['duration_s'],r.get('window',['2007'])[0],r['title']) for r in json.load(open(sys.argv[3])) if r.get('duration_s') and r.get('status') in ('lost','unverified_candidate','reupload_unverified_completeness')]
for f in glob.glob(sys.argv[1]+'/*/[0-9]*.txt'):
  for l in open(f,errors='ignore'):
    p=l.rstrip('\n').split('\t')
    if len(p)<9 or p[1] not in U: continue
    d=str(base+datetime.timedelta(days=int(p[2]))); s=int(p[4])
    m=[t[0] for t in T if -15<=s-t[1]<=3 and d>=t[2]]
    print(p[0],p[1],d,s,p[5],'MATCH:'+','.join(m) if m else '')
