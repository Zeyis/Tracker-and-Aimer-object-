import sys,re,json,subprocess
def get(u): return subprocess.run(['curl','-s','-m','40','-H','Accept-Language: en-US','-b','CONSENT=YES+1',u],capture_output=True,text=True).stdout
out=[]
def walk(o):
  if isinstance(o,dict):
    for k in ('playlistVideoRenderer','videoRenderer','gridVideoRenderer'):
      if k in o:
        v=o[k];t=v.get('title',{});t=t.get('simpleText') or ''.join(r.get('text','') for r in t.get('runs',[]))
        out.append((v.get('videoId'),t,v.get('lengthText',{}).get('simpleText','') or v.get('lengthSeconds','')))
    if 'lockupViewModel' in o:
      v=o['lockupViewModel'];md=v.get('metadata',{}).get('lockupMetadataViewModel',{})
      t=md.get('title',{}).get('content','')
      rows=json.dumps(md.get('metadata',{}))
      ago=re.findall(r'"content": "([^"]*ago)"',rows)
      dur=re.findall(r'"text": "(\d+:\d\d(?::\d\d)?)"',json.dumps(v.get('contentImage',{})))
      out.append((v.get('contentId'),t,(dur[0] if dur else '')+' '+(ago[0] if ago else '')))
    for x in o.values(): walk(x)
  elif isinstance(o,list):
    for x in o: walk(x)
for u in sys.argv[1:]:
  h=get(u); m=re.search(r'var ytInitialData = (\{.*?\});</script>',h)
  out.clear()
  if m: walk(json.loads(m.group(1)))
  seen=set(); print('##',u,len({o[0] for o in out}))
  for o in out:
    if o[0] not in seen: seen.add(o[0]); print('\t'.join(map(str,o)))
