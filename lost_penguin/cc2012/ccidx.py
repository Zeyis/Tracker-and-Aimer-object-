import subprocess,time,struct,sys
U='https://data.commoncrawl.org/projects/url-index/url-index.1356128792'
def rng(a,b):
  for t in range(10):
    d=subprocess.run(['curl','-s','-m','90','-r',f'{a}-{b}',U],capture_output=True).stdout
    if d[:5]==b'<?xml' and b'SlowDown' in d[:200] or not d: time.sleep(10*(t+1)); continue
    time.sleep(2); return d
  raise SystemExit('throttled')
if __name__=='__main__':
  b=rng(0,4095)
  print(len(b)); print(b[:48].hex(' '))
  print('LE',struct.unpack('<4I',b[:16])); print('BE',struct.unpack('>4I',b[:16]))
  print(repr(b[:400]))
