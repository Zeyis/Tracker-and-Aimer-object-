import sys;sys.path.insert(0,'.')
import ccidx2
for pre in sys.argv[1:]:
  r=ccidx2.scan(pre.encode(),maxblocks=2)
  print('##',pre,len(r),flush=True)
  for x in r[:40]: print('  ',x,flush=True)
