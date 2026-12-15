"""Download official ARASAAC symbols during GitHub Pages build. CC BY-NC-SA."""
import base64, json, pathlib, re, urllib.request, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1]
path=ROOT/'spil/piktogram.html'
html=path.read_text(encoding='utf-8')
terms=json.loads(re.search(r'const searchTerms=(\{.*?\});',html).group(1))
def fetch(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Spiltilklassen educational pictograms/1.0'}),timeout=30) as r: return r.read()
        except Exception:
            if i==2: raise
            time.sleep(2**i)
def norm(s): return ' '.join(unicodedata.normalize('NFKC',s).casefold().split())
def catalog(lang):
    rows=json.loads(fetch('https://api.arasaac.org/v1/pictograms/all/'+lang)); idx={}
    for row in rows:
        if row.get('schematic') or row.get('sex') or row.get('violence'): continue
        for w in row.get('keywords',[]):
            if w.get('keyword') and isinstance(row.get('_id'),int): idx.setdefault(norm(w['keyword']),[]).append(row['_id'])
    return idx
idx={}
for lang in ('en','da'):
    try: idx[lang]=catalog(lang)
    except Exception as e: print(f'Catalog {lang}: {e}')
if not idx: raise SystemExit('ARASAAC unavailable; refusing to publish an empty library')
# Shorter, manually selected equivalents; no arbitrary fuzzy matching.
fallback={'Læg hæftet i skuffen':['put away','drawer'],'Vask hænder':["wash one's hands",'washing hands'],'Vent på din stol':['wait','sit down'],'Find din madpakke':['lunchbox','lunch box'],'Find din drikkedunk':['water bottle','bottle'],'Sæt dig og spis':['eat'],'Stil dig i kø':['queue','line'],'Læg blyanten i penalhuset':['pencil case'],'Ryd op på bordet':['tidy up','clean the table'],'Aflever dit ark':['give','hand in'],'Tag din jakke på':['put on a jacket','jacket'],'Tag jakke på':['put on a jacket','jacket'],'Tag sko på':['put on shoes','shoes'],'Pak tasken':['pack','school bag'],'Ræk hånden op':["raise one's hand",'raise your hand'],'Spis madpakke':['eat'],'Drik vand':['drink'],'Vær stille':['silence','quiet'],'Gå en tur':['walk'],'Farver':['coloured pencils','colors'],'Arbejdsark':['worksheet','exercise'],'Spørg om hjælp':['help'],'Arbejd selv':['work'],'Fælles gennemgang':['teacher'],'Frikvarter':['break','playground'],'Idræt':['sport'],'Rolig pause':['rest'],'Vent på tur':['wait'],'Sæt dig på gulvet':['sit down'],'Sæt dig i rundkreds':['circle'],'Luk computeren':['computer'],'Tag høretelefoner på':['headphones'],'Dagens plan':['schedule','timetable'],'Færdig':['finish'],'Find en bog':['book'],'Find dit hæfte':['notebook'],'Find din blyant':['pencil']}
def match(item):
    name,term=item
    # Prefer exact English action, then exact Danish, then curated equivalent.
    candidates=[]
    for lang,t in [('en',term),('da',name)]+[('en',x) for x in fallback.get(name,[])]:
        candidates+=idx.get(lang,{}).get(norm(t),[])[:3]
    for id in dict.fromkeys(candidates):
        try:
            raw=fetch(f'https://static.arasaac.org/pictograms/{id}/{id}_500.png')
            if not raw.startswith(b'\x89PNG\r\n\x1a\n'): continue
            return name,'data:image/png;base64,'+base64.b64encode(raw).decode(),id
        except Exception as e: print(f'{name} / {id}: {e}')
    return name,None,None
with ThreadPoolExecutor(max_workers=6) as pool: results=list(pool.map(match,terms.items()))
assets={name:data for name,data,_ in results if data}
if not assets: raise SystemExit('No images downloaded; refusing empty ARASAAC build')
replacement='const embeddedArasaac='+json.dumps(assets,ensure_ascii=False,separators=(',',':'))+'; /* ARASAAC_BUILD */'
html,n=re.subn(r'const embeddedArasaac=\{[^\n]*?\}; /\* ARASAAC_BUILD \*/',lambda _:replacement,html,count=1)
if n!=1: raise SystemExit('Missing build marker')
path.write_text(html,encoding='utf-8')
print(f'ARASAAC: {len(assets)}/{len(terms)} embedded; automatic matches require visual review')
for name,_,id in results: print(f'{name}: {id or "MISSING"}')
