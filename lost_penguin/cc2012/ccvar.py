import sys;sys.path.insert(0,'.')
import ccidx2
ids=sys.argv[1:]
pres=[]
for i in ids:
  for p in ['com.youtube.m/watch?v=','com.youtube/watch?v=','com.youtube.www/v/','com.youtube.www/embed/','com.youtube/v/','com.youtube.www/watch?feature=player_embedded&v=','com.youtube.www/watch?feature=related&v=','com.youtube.www/watch?feature=relmfu&v=','com.youtube.www/user/penguinz0']:
    pres.append(((p+i) if not p.endswith('penguinz0') else p).encode())
for pre in sorted(set(pres)):
  r=ccidx2.scan(pre,maxblocks=1)
  print('##',pre.decode(),len(r),flush=True)
  for x in r[:30]: print('  ',x,flush=True)
