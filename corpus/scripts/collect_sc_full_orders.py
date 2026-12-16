import sys,json,re,urllib.request,urllib.parse,time,collections
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus'); ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=30) as x: return x.read()
        except Exception as e: last=e; time.sleep(1+i)
    raise last
# official JSON gives authoritative issue URLs; no guessing.
raw=get('https://www.gov.cn/gongbao/gbgl.json'); (r/'scripts'/'gbgl_2026.json').write_bytes(raw)
meta=json.loads(raw); vals=None
for item in meta:
    if isinstance(item,dict) and 'values' in item and isinstance(item['values'],dict) and '2026年' in item['values']: vals=item['values']['2026年']; break
if vals is None: raise Exception('2026 no values in json shape '+str(type(meta))+' '+str(meta[0].keys() if isinstance(meta,list) else meta.keys()))
print('issues',len(vals), sorted(vals.keys(),key=lambda x:int(x[1:-1]))[:5])
orders=[]; issue_pages={}
for k in sorted(vals,key=lambda x:int(x[1:-1])):
    url=vals[k]['gname']; raw=get(url); d=html.fromstring(raw); found=[]
    for a in d.xpath('//a[@href]'):
        tx=' '.join(a.text_content().split()); href=a.get('href','')
        if 'content_' in href and tx.startswith('中华人民共和国国务院令'):
            found.append((tx,urllib.parse.urljoin(url,href)))
    for tx,u in found: orders.append({'issue':int(k[1:-1]),'title':tx,'url':u,'issue_url':url})
    print(k,'orders',len(found),flush=True)
print('all state council orders',len(orders),'numbers',[re.search(r'第(\d+)号',x['title']).group(1) for x in orders][:10])
# Include one we already have (852) plus others until 8 full text orders; keep distinct titles/numbers.
sel=[]
for o in orders[:10]+orders[-1:]:
    if any(x['url']==o['url'] for x in sel): continue
    raw=get(o['url']); d=html.fromstring(raw); body=d.xpath('//*[@id="UCAP-CONTENT"]')
    if not body: continue
    es=d.xpath('//*[@id="UCAP-CONTENT"]//*[name()="p"]'); paras=[]
    for p in es:
        tx='\n'.join(a.strip() for a in p.text_content().splitlines() if a.strip()).replace('\u3000',' ').strip()
        if tx: paras.append(tx)
    txt='\n'.join(paras) if paras else '\n'.join(x.strip() for x in body[0].text_content().splitlines() if x.strip())
    if len(re.sub(r'\s','',txt))<200: continue
    m={m.get('name'):m.get('content') for m in d.xpath('//meta[@name]')}; pub=m.get('firstpublishedtime','')[:10];
    sel.append({**o,'body':txt,'body_chars':len(re.sub(r'\s','',txt)),'pub_date':pub,'page_title':d.xpath('string(//title)').strip()[:100],'raw_file':str((r/'raw'/'gazette'/f'SC{len(sel)+1:02d}.html').relative_to(r))})
    (r/sel[-1]['raw_file']).parent.mkdir(parents=True,exist_ok=True); (r/sel[-1]['raw_file']).write_bytes(raw)
    if len(sel)>=8: break
(r/'sc_full_orders.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2),encoding='utf-8')
for x in sel: print(x['issue'],x['pub_date'],x['body_chars'],x['title'][:100],'| starts',x['body'][:110].replace('\n',' / '),'| has header',('现予公布' in x['body']),('总理' in x['body']))

