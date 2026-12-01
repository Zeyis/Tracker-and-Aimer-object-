import sys,os,json,gzip,subprocess,time,zstandard,concurrent.futures as cf
it=sys.argv[1]; out=sys.argv[2]
if os.path.exists(out): sys.exit()
def get(url,rng=None):
  for t in range(6):
    a=['curl','-sfL','-m','120']+(['-r',rng] if rng else [])+[url]
    r=subprocess.run(a,capture_output=True)
    if r.returncode==0 and r.stdout: return r.stdout
    time.sleep(3*(t+1))
  return None
cdx=get(f'https://archive.org/download/{it}/{it}.cdx.gz')
if not cdx: print('ERR',it,file=sys.stderr); sys.exit()
recs=[]
for l in gzip.decompress(cdx).decode('utf-8','replace').splitlines():
  p=l.split(' ')
  if len(p)>10 and 'video/play' in p[2] and p[3]=='application/json' and int(p[8])>1200: recs.append((int(p[8]),int(p[9]),p[10]))
def one(r):
  ln,off,f=r
  b=get('https://archive.org/download/'+f,f'{off}-{off+ln-1}')
  if not b: return None
  try:
    t=zstandard.ZstdDecompressor().decompressobj().decompress(b).decode('utf-8','replace')
    i=t.find('\r\n\r\n'); j=t.find('\r\n\r\n',i+4); hdr=t[i:j].lower(); body=t[j+4:]
    if 'transfer-encoding: chunked' in hdr:
      out=''; p=0
      while True:
        e=body.find('\r\n',p)
        if e<0: break
        n=int(body[p:e].split(';')[0] or '0',16)
        if n==0: break
        out+=body[e+2:e+2+n]; p=e+2+n+2
      body=out
    d=json.loads(body)['data']
    if isinstance(d,dict): return '\t'.join(str(d.get(k,'')).replace('\t',' ').replace('\n',' ') for k in ('video_id','length','create_time','title','description'))[:600]
  except Exception: return None
with cf.ThreadPoolExecutor(4) as ex: res=[x for x in ex.map(one,recs) if x]
open(out+'.tmp','w').write('\n'.join(res)+'\n'); os.rename(out+'.tmp',out)
print('OK',it,len(recs),len(res),file=sys.stderr,flush=True)
