from pathlib import Path
import re
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
src=(base/'source.html').read_text()
# Take the current mileage from the live homepage so a rebuild never restores an old number.
km=re.search(r'running-km-number"[^>]*data-target="([^"]*)"',(base.parent/'index.html').read_text())
if km:
    src=re.sub(r'(running-km-number" data-target=")[^"]*(">)[^<]*',lambda m:m[1]+km[1]+m[2]+f'{float(km[1]):,.0f}',src)
(base/'index.html').write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="only light">
<meta name="theme-color" content="#fff0cc">
<title>Leonardo Nespolon — Fast Turtle</title>
<meta name="description" content="Country Manager Italy at a German green-tech SaaS, building on the side. Writing about what I learn, running, and reads worth sharing.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🐢</text></svg>">
<style>body{margin:0;background:#13120f}#nespo-club{max-width:min(1400px,max(900px,125vh));margin:auto}</style></head><body>
'''+src+'</body></html>')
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
    write('poster-'+pose.lower(),re.sub('aria-label="[^"]+"','aria-label="Fast Turtle '+pose+'"',p))
    write(pose.lower(),'<svg xmlns="http://www.w3.org/2000/svg" viewBox="170 65 690 430">'+defs+'<use href="#ft'+pose+'"/></svg>')
write('monogram','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 124 55">'+defs+src.split('viewBox="0 0 124 55" aria-hidden="true">')[1].split('</svg>')[0]+'</svg>')
