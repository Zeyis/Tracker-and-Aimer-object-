import json,subprocess,urllib.parse as U,sys,time
T={r['youtube_id']:(r['duration_s'],r['title']) for r in json.load(open(sys.argv[1])) if r.get('status') in ('lost','reupload_unverified_completeness') and r.get('duration_s')}
qs=["gears of war sniper","gears of war montage","gears of war longshot","gears of war headshot","gow sniper montage","gears sniper montage","gears of war 2 montage","gears of war 2 sniper","gow2 montage","gears of war blindfire","gears of war 2v2","gears of war boltok","gears of war funtage","gears of war torque","gears of war hammerburst","gears of war comedy montage","montage gears of war","gears of war snipe","gears of war ranked montage","gears of war all ranked","gears of war no bots","gears montage"]
seen={}
for q in qs:
  for p in range(1,11):
    u="https://api.dailymotion.com/videos?fields=id,title,duration,owner.username,created_time&limit=100&page=%d&created_before=1388534400&created_after=1199145600&search=%s"%(p,U.quote(q))
    try: d=json.loads(subprocess.run(['curl','-s','-m','30',u],capture_output=True,text=True).stdout)
    except: break
    for v in d.get('list',[]): seen[v['id']]=v
    if not d.get('has_more'): break
print('dailymotion videos 2008-2013 scanned:',len(seen))
for t,(dur,ti) in T.items():
  h=[v for v in seen.values() if -15<=v['duration']-dur<=3 and any(k in v['title'].lower() for k in ('gear','gow'))]
  if h:
    print('\n##',t,ti[:55],dur)
    for v in sorted(h,key=lambda v:v['created_time']): print('  ',v['id'],v['duration'],time.strftime('%Y-%m-%d',time.gmtime(v['created_time'])),v.get('owner.username'),v['title'][:80])
json.dump(list(seen.values()),open('dm_gears.json','w'))
