"""Build the homepage: python3 build.py

To record a new running total: python3 build.py --km 2400.5 --date 2026-12-29
The Strava workflow runs that same command. Nothing is written unless every check passes.
"""
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
import argparse
import re
import sys
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
src=(base/'source.html').read_text()
root=base.parent/'index.html'
ap=argparse.ArgumentParser()
ap.add_argument('--km',help='all-time running total in km')
ap.add_argument('--date',help='day the total was supplied, YYYY-MM-DD')
args=ap.parse_args()
if (args.km is None)!=(args.date is None):
    ap.error('--km and --date go together')
# The mileage lives in the root homepage, so read it first: a rebuild must never restore an old number or lose its date.
tags=re.findall(r'<span[^>]*running-km-number[^>]*>',root.read_text())
if len(tags)!=1:
    sys.exit(f'Expected one running-km-number in index.html, found {len(tags)}')
found=re.fullmatch(r'<span class="running-km-number" data-target="([^"]*)"(?: data-updated="([^"]*)")?>',tags[0])
if not found:
    sys.exit('running-km-number in index.html has no readable data-target: '+tags[0])
raw,updated=(args.km.strip(),args.date.strip()) if args.km is not None else found.groups()
if not re.fullmatch(r'[0-9]{1,6}([.][0-9]+)?',raw):
    sys.exit(f'The running total must be a plain number from 0 up, not {raw!r}')
raw=str(round(float(raw),1))
if updated:
    try:
        day=date.fromisoformat(updated)
    except ValueError:
        sys.exit(f'The date must look like 2026-12-29, not {updated!r}')
    # One day of slack for time zones ahead of UTC.
    if not date(2025,1,1)<=day<=datetime.now(timezone.utc).date()+timedelta(days=1):
        sys.exit(f'The date {updated} is before January 2025 or in the future')
    shown=f"{day.day} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[day.month-1]} {day.year}"
# The track runs between two 1,000 km markers, using the number people see.
km=int(float(raw)+.5)
start=km//1000*1000
values={'raw':raw,'km':f'{km:,}','from':f'{start:,}','to':f'{start+1000:,}','left':f'{start+1000-km:,}',
'pct':f'{(km-start)/10:.1f}'.removesuffix('.0'),'p':f'{(km-start)/1000:g}',
'updated_attr':f' data-updated="{updated}"' if updated else '','updated':f' Total updated {shown}.' if updated else ''}
used=set(re.findall(r'{{(\w+)}}',src))
if used!=set(values) or src.count('{{raw}}')!=1:
    sys.exit(f'source.html placeholders do not match: {sorted(used^set(values))}')
src=re.sub(r'{{(\w+)}}',lambda m:values[m[1]],src)
# Search engines get the Home text.
about=re.sub('<[^>]+>','',re.search(r'<section id="home">.*?<p>(.*?)</p>',src,re.S)[1])
# Clarity analytics, same project as the previous homepage.
clarity='''  <script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "wjfnxoyvmc");
  </script>
'''
root.write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<meta name="theme-color" content="#fff0cc">
<title>Leonardo Nespolon</title>
<meta name="description" content="'''+about+'''">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🐢</text></svg>">
<style>body{margin:0;background:#13120f}</style>
'''+clarity+'''</head><body>
'''+src+'</body></html>\n')
art=base/'artwork'
art.mkdir(exist_ok=True)
svg=re.search(r'<svg viewBox="0 0 1000 542".*?</svg>',src,re.S)[0]
defs=re.search(r'<defs>.*?</defs>',svg,re.S)[0]
def write(name,s):
    t=ET.fromstring(s)
    ids={e.get('id') for e in t.iter()}
    assert all(e.get('href')[1:] in ids for e in t.iter() if e.get('href','').startswith('#'))
    (art/(name+'.svg')).write_text(s)
for pose in ['Sprint','Jog','Build','Read','Explore']:
    p=svg.replace('</defs>','</defs><rect width="1000" height="542" fill="#ff4321"/>').replace('href="#ftSprint"','href="#ft'+pose+'"')
    write('poster-'+pose.lower(),p.replace('aria-hidden="true"','role="img" aria-label="Fast Turtle '+pose+'"',1))
    write(pose.lower(),'<svg xmlns="http://www.w3.org/2000/svg" viewBox="170 65 690 430">'+defs+'<use href="#ft'+pose+'"/></svg>')
write('monogram','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 124 55">'+defs+src.split('viewBox="0 0 124 55" aria-hidden="true">')[1].split('</svg>')[0]+'</svg>')
