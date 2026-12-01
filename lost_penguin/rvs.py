import re,glob,urllib.parse as U,html,collections
rows={}
for f in sorted(glob.glob('../dl_iahtml/p*.html')):
  s=open(f,errors='ignore').read()
  page=collections.Counter(re.findall(r'watch\?v=([A-Za-z0-9_-]{11})',s)).most_common(1)[0][0]
  for m in re.finditer(r'rvs=([^&"\\]+)',s):
    v=U.unquote(m.group(1))
    for item in v.split(','):
      d=dict(U.parse_qsl(item))
      if 'id' in d: rows[d['id']]=(d.get('author',''),d.get('length_seconds',''),d.get('title',''),d.get('view_count',''),page)
  # also sidebar html
  for m in re.finditer(r'href="/watch\?v=([A-Za-z0-9_-]{11})[^"]*"[^>]*>.*?<span dir="ltr" class="title"[^>]*title="([^"]+)".*?<span class="stat attribution">.*?<span[^>]*>([^<]+)</span>',s,re.S):
    i,t,a=m.groups()
    if i not in rows: rows[i]=(html.unescape(a).strip(),'',html.unescape(t),'',page)
for i,(a,l,t,v,p) in sorted(rows.items(),key=lambda x:x[1][0]): print(f"{i}\t{a}\t{l}\t{t}\t{v}\t{p}")
