import sys,struct;sys.path.insert(0,'.')
from ccidx import rng
B=65536; NIDX=2644
cache={}
def block(i):
  if i not in cache: cache[i]=rng(i*B,i*B+B-1)
  return cache[i]
def descend(target):
  i=0
  while i<NIDX:
    d=block(i); p=8
    ptr=struct.unpack_from('<I',d,p)[0]; p+=4; nxt=None
    while p<len(d):
      e=d.index(b'\0',p); key=d[p:e]
      if not key: break
      if target<key: nxt=ptr; break
      p=e+1
      if p+4>len(d): break
      ptr=struct.unpack_from('<I',d,p)[0]; p+=4
    i=nxt if nxt is not None else ptr
  return i
def scan(prefix,maxblocks=2):
  blk=descend(prefix); out=[]
  for b in range(blk,blk+maxblocks):
    d=block(b); p=8; seen_after=False
    while p<len(d)-33:
      e=d.find(b'\0',p)
      if e<0 or e==p: break
      key=d[p:e]; vals=d[e+1:e+33]
      if len(vals)<32: break
      seg,date,part,off,size=struct.unpack('<qqiqi',vals)
      if key.startswith(prefix): out.append((key.decode('utf-8','replace'),seg,date,part,off,size))
      elif key>prefix and out: return out
      elif key>prefix: seen_after=True
      p=e+33
    if seen_after: break
  return out
if __name__=='__main__':
  for id in sys.argv[1:]:
    pre=('com.youtube.www/watch?v='+id).encode()
    r=scan(pre)
    print('##',id,len(r),'data block',descend(pre))
    for x in r: print('  ',x)
