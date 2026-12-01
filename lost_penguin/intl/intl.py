import sys,json,subprocess,urllib.parse as U
def get(u,h=[]):
  a=['curl','-s','-m','30','-A','Mozilla/5.0']
  for x in h: a+=['-H',x]
  r=subprocess.run(a+[u],capture_output=True,text=True); return r.stdout
Q=["Cr1TiKaL","Cr1TiKaL gears","penguinz0 gears of war","Critikal gears of war montage","MoB o InsAnE","gears of war sniper montage 2008","Gearsopedia"]
print("### DAILYMOTION")
for q in Q:
  try:
    d=json.loads(get("https://api.dailymotion.com/videos?fields=id,title,duration,owner.username,created_time&limit=50&search="+U.quote(q)))
    print("##",q,d.get('total'))
    for v in d.get('list',[]): print(' ',v['id'],v['duration'],v['created_time'],v.get('owner.username'),v['title'][:90])
  except Exception as e: print("##",q,"ERR",str(e)[:80])
print("### NICONICO")
for q in Q+["ギアーズオブウォー スナイパー","Gears of War モンタージュ"]:
  try:
    d=json.loads(get("https://snapshot.search.nicovideo.jp/api/v2/snapshot/video/contents/search?q=%s&targets=title,description,tags&fields=contentId,title,lengthSeconds,startTime&_sort=startTime&_limit=50"%U.quote(q),["User-Agent: research-script"]))
    print("##",q,d.get('meta',{}).get('totalCount'))
    for v in d.get('data',[]): print(' ',v['contentId'],v['lengthSeconds'],v['startTime'][:10],v['title'][:90])
  except Exception as e: print("##",q,"ERR",str(e)[:80])
print("### RUTUBE")
for q in Q+["гирс оф вар снайпер монтаж"]:
  try:
    d=json.loads(get("https://rutube.ru/api/search/video/?query="+U.quote(q)))
    print("##",q,d.get('num_found'))
    for v in d.get('results',[])[:30]: print(' ',v.get('id'),v.get('duration'),str(v.get('created_ts'))[:10],(v.get('author') or {}).get('name'),v.get('title','')[:90])
  except Exception as e: print("##",q,"ERR",str(e)[:80])
print("### BILIBILI")
ck=subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0','-c','-','-o','/dev/null','https://www.bilibili.com/'],capture_output=True,text=True).stdout
b3=[l.split('\t')[-1] for l in ck.splitlines() if '\tbuvid3\t' in l]
for q in Q[:5]+["战争机器 狙击 集锦 2008","战争机器 Cr1TiKaL"]:
  try:
    d=json.loads(get("https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword="+U.quote(q),["Referer: https://www.bilibili.com","Cookie: buvid3="+(b3[0] if b3 else "x")]))
    r=d.get('data',{}).get('result') or []
    print("##",q,d.get('code'),len(r))
    for v in r[:30]: print(' ',v.get('bvid'),v.get('duration'),v.get('pubdate'),v.get('author'),v.get('title','').replace('<em class="keyword">','').replace('</em>','')[:90])
  except Exception as e: print("##",q,"ERR",str(e)[:80])
