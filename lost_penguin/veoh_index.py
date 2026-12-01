"""Parse ArchiveTeam Veoh google_sitemap_*.xml.gz into one TSV index.
Usage: veoh_index.py SITEMAP_DIR OUT.tsv
Columns: id, title, description, duration_s, category, views, pubdate, sitemap_file"""
import sys, gzip, glob, os, re, html

d, out = sys.argv[1], sys.argv[2]
url_re = re.compile(r"<url>(.*?)</url>", re.S)
def tag(block, t):
    m = re.search(rf"<video:{t}[^>]*>(.*?)</video:{t}>", block, re.S)
    return html.unescape(m.group(1)).replace("\t", " ").replace("\n", " ").strip() if m else ""
n = 0
with open(out, "w", encoding="utf-8") as o:
    for f in sorted(glob.glob(os.path.join(d, "*.xml.gz"))):
        txt = gzip.open(f, "rt", encoding="utf-8", errors="replace").read()
        for b in url_re.findall(txt):
            m = re.search(r"/watch/(v\w+)", b)
            if not m:
                continue
            vid = m.group(1)
            title = re.sub(rf"^{vid} - ", "", tag(b, "title"))
            desc = re.sub(rf"^{vid} - ", "", tag(b, "description"))
            o.write("\t".join([vid, title, desc, tag(b, "duration"), tag(b, "category"),
                               tag(b, "view_count"), tag(b, "publication_date"), os.path.basename(f)]) + "\n")
            n += 1
print(n, "records", file=sys.stderr)
