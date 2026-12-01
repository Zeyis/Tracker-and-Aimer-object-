import glob,sys,datetime
base=datetime.date(2005,2,15)
focus=set(sys.argv[2].split(','))
V={};back={}
for f in glob.glob(sys.argv[1]+'/*/[0-9]*.txt'):
  for l in open(f,errors='ignore'):
    p=l.rstrip('\n').split('\t')
    if len(p)<9: continue
    try: d=str(base+datetime.timedelta(days=int(p[2]))); ln=int(p[4])
    except: continue
    V[p[0]]=(p[1],d,ln,p[5],p[9:])
    for r in p[9:]:
      if r in focus: back.setdefault(r,set()).add(p[0])
def show(i):
  v=V.get(i); return f"{i}\t{v[0]}\t{v[1]}\t{v[2]}s\tviews={v[3]}" if v else f"{i}\t(not crawled)"
for f in focus:
  print('##',show(f))
  if f in V:
    print(' related ->'); [print('   ',show(r)) for r in V[f][4]]
  print(' backlinks <-'); [print('   ',show(r)) for r in sorted(back.get(f,[]))]
