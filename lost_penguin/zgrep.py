"""Stream-search .zst item lists for patterns (case-insensitive). Usage: zgrep.py PATTERN[,PATTERN...] FILE..."""
import sys, io, re, zstandard

pats = [re.compile(p, re.I) for p in sys.argv[1].split(",")]
for path in sys.argv[2:]:
    n = 0
    with open(path, "rb") as fh:
        r = io.TextIOWrapper(zstandard.ZstdDecompressor().stream_reader(fh), encoding="utf-8", errors="replace")
        for line in r:
            n += 1
            if any(p.search(line) for p in pats):
                print(f"{path}: {line.rstrip()[:300]}")
    print(f"# {path}: {n} lines", file=sys.stderr)
