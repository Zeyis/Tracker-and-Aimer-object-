import glob,sys,datetime,collections
base=datetime.date(2005,2,15)
V={}
for f in glob.glob(sys.argv[1]+'/*/[0-9]*.txt'):
  for l in open(f,errors='ignore'):
    p=l.rstrip('\n').split('\t')
    if len(p)<9: continue
    try: V[p[0]]=(p[1],str(base+datetime.timedelta(days=int(p[2]))),int(p[4]),p[5],p[9:])
    except: pass
ups=collections.Counter(v[0] for v in V.values())
print('## uploaders matching opedia/gears/gow/montage names')
for u,n in ups.most_common():
  ul=u.lower()
  if any(k in ul for k in ('opedia','pedia','gearsof','gowmont','gearsmont','montages','sniperpedia','gearstrack','snipertrack','gowtrack','gearsfun','gowfun')): print(' ',u,n)
gp={k for k,v in V.items() if v[0]=='Gearsopedia'}
co=collections.Counter()
for k,v in V.items():
  if v[0]=='Gearsopedia':
    for r in v[4]:
      if r in V and V[r][0]!='Gearsopedia': co[V[r][0]]+=1
  elif any(r in gp for r in v[4]): co[v[0]]+=1
print('## uploaders most linked with Gearsopedia');[print(' ',u,n,ups[u]) for u,n in co.most_common(25)]
