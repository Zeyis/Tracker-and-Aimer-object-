import subprocess,time,zlib,sys
def get(path,off,size,out):
  for base in ['common-crawl/parse-output/segment/','parse-output/segment/']:
    for t in range(8):
      d=subprocess.run(['curl','-s','-m','90','-r',f'{off}-{off+size-1}','https://data.commoncrawl.org/'+base+path],capture_output=True).stdout
      if b'SlowDown' in d[:300]: time.sleep(15*(t+1)); continue
      break
    if d[:2]==b'\x1f\x8b':
      open(out,'wb').write(zlib.decompress(d,16+zlib.MAX_WBITS)); return base
    print('fail',base,d[:150]); time.sleep(5)
for seg,date,part,off,size,name in [(1346823846125,1346826605493,431,5463075,25063,'ch_a'),(1346823846125,1346826695317,599,75051750,24989,'ch_b')]:
  r=get(f'{seg}/{date}_{part}.arc.gz',off,size,'../dl_cc2012/'+name+'.arc'); print(name,r)
