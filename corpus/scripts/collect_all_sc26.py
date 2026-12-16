import sys,json,re,time,urllib.request,urllib.parse,collections
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus'); ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=30) as resp: return resp.read()
        except Exception as e: last=e; time.sleep(i+1)
    raise last
raw0=json.loads((r/'scripts'/'gbgl_2026.json').read_text(encoding='utf-8')); meta=None
for item in raw0:
    if isinstance(item,dict) and isinstance(item.get('values'),dict) and '2026年' in item['values']: meta=item['values']['2026年']; break
allorders=[]
for k in sorted(meta,key=lambda x:int(x[1:-1])):
    iu=meta[k]['gname']; d=html.fromstring(get(iu))
    for a in d.xpath('//a[@href]'):
        tx=' '.join(a.text_content().split()); href=a.get('href','')
        if 'content_' in href and tx.startswith('中华人民共和国国务院令'): allorders.append({'issue':int(k[1:-1]),'title':tx,'url':urllib.parse.urljoin(iu,href),'issue_url':iu})
allorders=sorted({x['url']:x for x in allorders}.values(),key=lambda x:x['title'])
print('orders',len(allorders))
gdir=r/'raw'/'gazette'; gdir.mkdir(parents=True,exist_ok=True)
out=[]
for j,o in enumerate(allorders,1):
    f=gdir/f'SC2026_{j:02d}.html'
    raw=get(o['url']) if not f.exists() else f.read_bytes(); f.write_bytes(raw)
    d=html.fromstring(raw); mc={m.get('name'):m.get('content') for m in d.xpath('//meta[@name]')};
    paras=[]
    for p in d.xpath('//*[@id="UCAP-CONTENT"]//p'):
        tx='\n'.join(a.strip() for a in p.text_content().splitlines() if a.strip()).replace('\u3000',' ').strip()
        if tx: paras.append(tx)
    body='\n'.join(paras)
    # order number, meeting/adoption date, signed date, effective date from opening
    num=re.search(r'第\s*(\d+)\s*号','\n'.join(paras[:3])); first='\n'.join(paras[:7]);
    dates=re.findall(r'(20\d{2})年(\d{1,2})月(\d{1,2})日',first)
    # sign date is normally before the title/body starts, 5th line after 总理. choose earliest date after promulgation text? safer: line before the 条例 title index (first paragraph index when 第 x 号 etc).
    sign=None
    for line in first.splitlines():
        if '总理' in line: continue
        mm=re.match(r'^((?:19|20)\d{2})年(\d{1,2})月(\d{1,2})日$',line.strip())
        if mm: sign=tuple(map(int,mm.groups())); break
    sd=f'{sign[0]}-{sign[1]:02d}-{sign[2]:02d}' if sign else ''
    out.append({**o,'number':('第'+num.group(1)+'号') if num else '', 'title_main':paras[0] if paras else '', 'body':body,'body_chars':len(re.sub(r'\s','',body)), 'signed_date':sd, 'pub_date':(mc.get('firstpublishedtime') or '')[:10], 'raw_file':str(f.relative_to(r)),'raw_bytes':len(raw),'raw_sha256':__import__('hashlib').sha256(raw).hexdigest(), 'issue_title':'国务院公报2026年第'+str(o['issue'])+'号','has_header':'现予公布' in body and ('国务院令' in '\n'.join(paras[:3])) and '总' in body[:400]})
(r/'sc_orders_all.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('years',collections.Counter(x['signed_date'][:4] for x in out),'no sign',sum(not x['signed_date'] for x in out),'headers',collections.Counter(x['has_header'] for x in out))
for x in out: print(x['number'],x['signed_date'],x['pub_date'],x['body_chars'],x['has_header'],x['title'][:62])
