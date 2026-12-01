import sys,subprocess,zlib,json,time
B='https://data.commoncrawl.org/'
def fetch(url,a=None,b=None):
  for t in range(6):
    cmd=['curl','-s','-m','120',url]+(['-r',f'{a}-{b}'] if a is not None else [])
    d=subprocess.run(cmd,capture_output=True).stdout
    if b'SlowDown' in d[:300] or not d: time.sleep(5*(t+1)); continue
    return d
  return b''
colls=sys.argv[1].split(','); ids=sys.argv[2].split(',')
keys=sorted(set('com,youtube)/watch?v='+i.lower() for i in ids))
for c in colls:
  for t in range(8):
    p=subprocess.Popen(['curl','-s','-m','900',B+f'cc-index/collections/{c}/indexes/cluster.idx'],stdout=subprocess.PIPE)
    first=p.stdout.readline()
    if b'SlowDown' in first or not first: p.kill(); time.sleep(20*(t+1)); continue
    break
  import itertools
  blocks=set(); prev=None; ki=0
  for raw in itertools.chain([first],p.stdout):
    l=raw.decode('utf-8','ignore'); k=l.split(' ')[0]
    while ki<len(keys) and k>=keys[ki]:
      if prev: blocks.add(prev)
      blocks.add(l); ki+=1
    prev=l
    if ki>=len(keys): break
  p.kill()
  if prev and ki<len(keys): blocks.add(prev)
  hits=[]
  for bl in sorted(blocks):
    q=bl.rstrip('\n').split('\t')
    if len(q)<4: continue
    time.sleep(1)
    d=fetch(B+f'cc-index/collections/{c}/indexes/{q[1]}',int(q[2]),int(q[2])+int(q[3])-1)
    try: t=zlib.decompress(d,16+zlib.MAX_WBITS).decode('utf-8','ignore')
    except Exception: print(c,'block fail',q[1],q[2],flush=True); continue
    for x in t.split('\n'):
      if any(x.startswith(k) for k in keys): hits.append(x)
  print('##',c,'blocks',len(blocks),'hits',len(set(hits)),flush=True)
  for x in sorted(set(hits)):
    try: j=json.loads(x.split(' ',2)[2]); print(c,j.get('url'),x.split(' ')[1],j.get('status'),j.get('filename'),j.get('offset'),j.get('length'),flush=True)
    except Exception: print(c,x[:200],flush=True)
