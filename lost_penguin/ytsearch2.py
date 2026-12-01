import sys,re,json,urllib.parse,subprocess
def get(u):
  return subprocess.run(['curl','-s','-m','40','-H','Accept-Language: en-US','-b','CONSENT=YES+1',u],capture_output=True,text=True).stdout
def walk(o,out):
  if isinstance(o,dict):
    if 'videoRenderer' in o:
      v=o['videoRenderer']; t=''.join(r.get('text','') for r in v.get('title',{}).get('runs',[]))
      ch=''.join(r.get('text','') for r in v.get('ownerText',{}).get('runs',[]))
      ds=''.join(r.get('text','') for sn in v.get('detailedMetadataSnippets',[]) for r in sn.get('snippetText',{}).get('runs',[]))
      ds+=''.join(r.get('text','') for r in v.get('descriptionSnippet',{}).get('runs',[]))
      out.append((v.get('videoId'),t,ch,v.get('lengthText',{}).get('simpleText',''),v.get('publishedTimeText',{}).get('simpleText',''),ds.replace('\n',' ')[:200]))
    for x in o.values(): walk(x,out)
  elif isinstance(o,list):
    for x in o: walk(x,out)
for q in sys.argv[1:]:
  h=get('https://www.youtube.com/results?search_query='+urllib.parse.quote(q))
  m=re.search(r'var ytInitialData = (\{.*?\});</script>',h)
  out=[]
  if m: walk(json.loads(m.group(1)),out)
  print('## '+q, len(out))
  for r in out: print('\t'.join(map(str,r)))
