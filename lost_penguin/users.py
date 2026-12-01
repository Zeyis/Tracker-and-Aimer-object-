import re,json,glob,html,collections,sys
IA='../dl_iahtml/'; SFU='../dl_sfu/sfu/data/data'
names={'p%02d'%i:n for i,n in enumerate(json.load(open('meta_penguinz0-html-files.json'))['files'][:20] and [f['name'] for f in json.load(open('meta_penguinz0-html-files.json'))['files'] if f['name'].endswith('.html')])}
T=json.load(open('/home/user/Tracker-and-Aimer-object-/lost_penguin/LOST_MEDIA_TARGETS.json'))
ids={r['youtube_id']:r for r in T if r.get('youtube_id')}
out=collections.defaultdict(lambda: collections.defaultdict(set))
# 1) 2012 watch pages: video id, commenters
for f in sorted(glob.glob(IA+'p*.html')):
  s=open(f,errors='ignore').read()
  vid=collections.Counter(re.findall(r'watch\?v=([A-Za-z0-9_-]{11})',s)).most_common(1)[0][0]
  title=html.unescape((re.search(r'<title>\s*([^<]+?)\s*-\s*YouTube',s) or re.search(r'<meta name="title" content="([^"]+)"',s) or [None,'?'])[1])
  c=[x for x in dict.fromkeys(re.findall(r'data-author="([^"]+)"',s)) if x!='penguinz0']
  out[vid]['title'].add(title); out[vid]['commenter (2012 page)'].update(c); out[vid]['uploader'].add('penguinz0')
# 2) SFU 2008: uploaders whose related list points to each id
import datetime
base=datetime.date(2005,2,15)
want=set(ids)|set(out)
for f in glob.glob(SFU+'/*/[0-9]*.txt'):
  for l in open(f,errors='ignore'):
    p=l.rstrip('\n').split('\t')
    if len(p)<9: continue
    if p[0] in want and p[1]: out[p[0]]['uploader'].add(p[1])
    for r in p[9:]:
      if r in want and p[1]!='penguinz0': out[r]['linked from (2008 related list)'].add(f"{p[1]} ({p[0]})")
# 3) known reposts / mirrors
rep=collections.defaultdict(list)
for r in T:
  for c in r.get('candidate_reuploads',[]):
    rep[r['youtube_id']].append(f"{c.get('channel')} ({c['youtube_id']}, {c.get('duration_s')}s, {c.get('status','')[:40]})")
for k,v in rep.items(): out[k]['repost / candidate copy'].update(v)
for x in json.load(open('/home/user/Tracker-and-Aimer-object-/lost_penguin/REFERENCE_RECOVERED.json')):
  out[x['youtube_id']]['uploader'].add(x['channel'])
out['W5wdGKJLZRY']['repost / candidate copy'].add('veohRSS bot (Veoh v16152360p4FJZB4Q, pointer only, no file)')
# write
lines=['# Users connected to each video','','Sources: uploader = SFU 2008 crawl / YouTube; commenters = 2012 Common Crawl watch pages (IA `penguinz0-html-files`); linked-from = 2008 SFU related lists; reposts = this investigation. Public usernames only.','']
def key(v): return (0 if v in ids and ids[v].get('status') in ('lost','unverified_candidate') else 1, v)
for v in sorted(out,key=key):
  d=out[v]; r=ids.get(v,{})
  t=r.get('title') or next(iter(d['title']),'?')
  lines.append(f"## {t}  `{v}`  [{r.get('status','not in targets')}]")
  for k in ['uploader','repost / candidate copy','linked from (2008 related list)','commenter (2012 page)']:
    if d[k]: lines.append(f"- **{k}** ({len(d[k])}): "+', '.join(sorted(d[k])))
  lines.append('')
open('/home/user/Tracker-and-Aimer-object-/lost_penguin/USERS_BY_VIDEO.md','w').write('\n'.join(lines))
allu=collections.Counter()
for v,d in out.items():
  for k in ['repost / candidate copy','linked from (2008 related list)','commenter (2012 page)']:
    for u in d[k]: allu[u.split(' (')[0]]+=1
print('videos',len(out),'distinct users',len(allu))
print('users on 2+ videos:',[(u,n) for u,n in allu.most_common() if n>1])
