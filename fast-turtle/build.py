from pathlib import Path
import re
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
src=(base/'source.html').read_text()
(base/'index.html').write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Leonardo Nespolon — Fast Turtle</title>
<style>body{margin:0;background:#13120f}#nespo-club{max-width:1400px;margin:auto}</style></head><body>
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
