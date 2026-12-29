from pathlib import Path
import re
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
src=(base/'source.html').read_text()
# The page is written to the root homepage. The Strava workflow updates the mileage there,
# so read it first: a rebuild must never restore an old number.
root=base.parent/'index.html'
km=re.search(r'running-km-number"[^>]*data-target="([^"]*)"',root.read_text())
assert km,'No mileage found in the root index.html'
src,n=re.subn(r'(running-km-number" data-target=")[^"]*(">)[^<]*',lambda m:m[1]+km[1]+m[2]+f'{int(float(km[1])+.5):,}',src)
assert n==1,'Mileage markup missing from source.html'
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
<meta name="description" content="Country Manager Italy at a German green-tech SaaS, building on the side. Writing about what I learn, running, and reads worth sharing.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🐢</text></svg>">
<style>body{margin:0;background:#13120f}#nespo-club{max-width:min(1400px,max(900px,125vh));margin:auto}</style>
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
    write('poster-'+pose.lower(),re.sub('aria-label="[^"]+"','aria-label="Fast Turtle '+pose+'"',p))
    write(pose.lower(),'<svg xmlns="http://www.w3.org/2000/svg" viewBox="170 65 690 430">'+defs+'<use href="#ft'+pose+'"/></svg>')
write('monogram','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 124 55">'+defs+src.split('viewBox="0 0 124 55" aria-hidden="true">')[1].split('</svg>')[0]+'</svg>')
