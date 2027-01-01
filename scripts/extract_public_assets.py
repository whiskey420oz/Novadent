#!/usr/bin/env python3
"""Download publicly referenced image assets for the approved design migration.
Read-only GET requests only; no forms or private resources are touched.
"""
from __future__ import annotations
import hashlib, json, mimetypes, re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

ROOT=Path(__file__).resolve().parents[1]
SNAPSHOT=ROOT/'docs/public-text-snapshot.json'
OUT=ROOT/'public/reference-images'
OUT.mkdir(parents=True,exist_ok=True)

def get(url):
    req=Request(url,headers={'User-Agent':'UniversalDev-public-discovery/1.0'})
    with urlopen(req,timeout=30) as r: return r.headers.get_content_type(),r.read()

def filename(url,content_type):
    path=Path(urlparse(url).path)
    suffix=path.suffix.lower()
    if suffix not in {'.png','.jpg','.jpeg','.webp','.gif','.svg','.avif'}:
        suffix=mimetypes.guess_extension(content_type) or '.bin'
    stem=re.sub(r'[^a-zA-Z0-9_-]+','-',path.stem).strip('-') or 'asset'
    digest=hashlib.sha256(url.encode()).hexdigest()[:10]
    return f'{stem}-{digest}{suffix}'

pages=json.loads(SNAPSHOT.read_text(encoding='utf8'))['pages']
urls=set()
for page in pages:
    # The text snapshot intentionally omits HTML assets; fetch only the public HTML.
    try:
        req=Request(page['url'],headers={'User-Agent':'UniversalDev-public-discovery/1.0'})
        with urlopen(req,timeout=30) as r: html=r.read().decode('utf8','replace')
    except Exception:
        continue
    for value in re.findall(r'''(?:src|data-src)=["']([^"']+)["']''',html,re.I):
        if value.startswith(('data:','#','javascript:')): continue
        urls.add(urljoin(page['url'],value))
    for value in re.findall(r'''srcset=["']([^"']+)["']''',html,re.I):
        for part in value.split(','):
            candidate=part.strip().split(' ')[0]
            if candidate and not candidate.startswith(('data:','#')): urls.add(urljoin(page['url'],candidate))
urls={u for u in urls if urlparse(u).scheme in {'http','https'}}

def download(url):
    try:
        content_type,data=get(url)
        if not content_type.startswith('image/') or len(data)>15*1024*1024: return {'url':url,'status':'skipped','content_type':content_type}
        name=filename(url,content_type); target=OUT/name; target.write_bytes(data)
        return {'url':url,'status':'downloaded','file':'/reference-images/'+name,'bytes':len(data),'content_type':content_type}
    except Exception as exc: return {'url':url,'status':'error','error':str(exc)}

results=[]
with ThreadPoolExecutor(max_workers=8) as pool:
    futures=[pool.submit(download,u) for u in sorted(urls)]
    for f in as_completed(futures): results.append(f.result())
results.sort(key=lambda x:x['url'])
manifest={'source':'Public image URLs found in sitemap page HTML','count':len(results),'downloaded':sum(r['status']=='downloaded' for r in results),'assets':results}
(ROOT/'docs/public-asset-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(f"Found {len(results)} images; downloaded {manifest['downloaded']}")
