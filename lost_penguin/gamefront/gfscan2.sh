#!/bin/bash
it=$1
tmp=$(mktemp -p .)
for t in 1 2 3; do
  curl -sfL -m 400 "https://archive.org/download/$it/$it.cdx.gz" -o $tmp && zcat $tmp >/dev/null 2>&1 && ok=1 && break; sleep $((t*10))
done
[ -z "$ok" ] && { echo "ERR $it" >&2; rm -f $tmp; exit 0; }
# media files under any Gears directory, plus any media file whose name matches keywords
zcat $tmp | awk -v it=$it '$3 ~ /media[0-9]*\.gamefront\.com|filefront\.com/ && $4 !~ /text\/html/ {print it"\t"$4"\t"$9"\t"$10"\t"$11"\t"$3}' | grep -iE 'gears|cr1t|critikal|gearsopedia|funtage|montage|minitage|blindfire|snipe|torque|boltok|hammerburst|insane|penguin|mob_o' 
zcat $tmp | grep -oE 'gamefront\.com(%2F|/)files(%2F|/)[0-9]+(%2F|/)[A-Za-z0-9_.%-]+' | sed 's/%2F/\//g' | sort -u | grep -iE 'cr1t|critikal|crit1|gearsopedia|funtage|mob_o|insane_o|penguinz' | sed "s/^/$it\tPAGE\t/" 
echo "COUNT $it" >&2
rm -f $tmp
