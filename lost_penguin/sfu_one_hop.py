import glob,sys,datetime,json
base=datetime.date(2005,2,15)
U={'maddogo12345','BAMFtg','xXSN1P3R777Xx','KINGSHACKOLA','crackbabymilkbone89','iamturdrocket87','Calmosityyy','GGLWire','akatsuki0092','xZAPRiDER20x','GlitchesofWar'}
T={r['youtube_id']:(r['duration_s'],r['window'][0],r['title'][:40],r['status']) for r in json.load(open(sys.argv[2])) if r.get('youtube_id')}
V={}
for f in glob.glob(sys.argv[1]+'/*/[0-9]*.txt'):
  for l in open(f,errors='ignore'):
    p=l.rstrip('\n').split('\t')
    if len(p)<9 or p[1] not in U: continue
    try: d=str(base+datetime.timedelta(days=int(p[2]))); ln=int(p[4])
    except: continue
    V[p[0]]=(p[1],d,p[3],ln,p[5])
from collections import Counter
print(Counter(v[0] for v in V.values()))
for t,(dur,w,ti,st) in T.items():
  if st not in ('lost',): continue
  h=[(k,)+v for k,v in V.items() if v[1]>=w and -15<=v[3]-dur<=3]
  if h: print('\n',t,ti,dur,w); [print('  ',x) for x in sorted(h,key=lambda x:x[2])]
