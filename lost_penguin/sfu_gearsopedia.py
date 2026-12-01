import os,sys,glob,datetime,json
root=sys.argv[1]
base=datetime.date(2005,2,15)
targets={}
for l in open(sys.argv[2]):
    p=l.rstrip('\n').split('\t')
    if len(p)>=2: targets[p[0]]=p[1]
tdur={r['youtube_id']:r['duration_s'] for r in json.load(open(sys.argv[3])) if r.get('youtube_id')}
vids={}
for f in glob.glob(root+'/*/[0-9]*.txt'):
    for l in open(f,errors='ignore'):
        p=l.rstrip('\n').split('\t')
        if len(p)<9: continue
        try: age=int(p[2]); ln=int(p[4])
        except: continue
        vids[p[0]]=(p[1],str(base+datetime.timedelta(days=age)),p[3],ln,p[5],p[9:])
print('videos',len(vids))
g=[(k,v) for k,v in vids.items() if v[0].lower()=='gearsopedia']
print('\n## Gearsopedia uploads',len(g))
for k,v in sorted(g,key=lambda x:x[1][1]):
    m=[t for t,d in tdur.items() if -15<=v[3]-d<=3]
    links=[x for x in v[5] if x in targets]
    print(k,v[1],v[3],'s views',v[4],'runtime~',m,'links',links)
# uploaders linking >=2 Charlie IDs (penguinz0 uploads + targets)
ch=set(targets)|{k for k,v in vids.items() if v[0]=='penguinz0'}
from collections import Counter
sc=Counter(); per={}
for k,v in vids.items():
    if v[0]=='penguinz0':continue
    n=sum(1 for x in v[5] if x in ch)
    if n: sc[v[0]]+=n; per.setdefault(v[0],[]).append(k)
print('\n## uploaders by backlinks to Charlie IDs')
for u,n in sc.most_common(25): print(u,n,per[u][:6])
# runtime matches 2008-04..2008-07 Gears-ish uploaders for each lost target
print('\n## runtime matches among uploaders with backlinks')
for t,d in tdur.items():
    hits=[(k,v[0],v[1],v[3]) for k,v in vids.items() if v[0] in sc and v[0]!='penguinz0' and -15<=v[3]-d<=3 and v[1]>='2008-02-01']
    if hits: print(t,targets.get(t,'?')[:45],d,hits[:8])
