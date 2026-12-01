import sys,re,html
s=open(sys.argv[1],errors='ignore').read()
s=re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>',' ',s)
links=sorted(set(re.findall(r'(?:watch\?v=|/vi/|video_id=)([A-Za-z0-9_-]{11})',s)))
t=html.unescape(re.sub(r'<[^>]+>',' ',s)); t=re.sub(r'\s+',' ',t)
print(t[:int(sys.argv[2])]); print('IDS',links)
