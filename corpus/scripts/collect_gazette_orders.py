import sys,json,re,urllib.request,urllib.parse,hashlib,time,collections
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=35) as resp: return resp.read()
        except Exception as e: last=e; time.sleep(1+i)
    raise last
def clean(s): return '\n'.join(x.strip() for x in re.sub(r'[ \u3000\t\xa0]+',' ',s or '').splitlines() if x.strip()).replace('\u200b','')
# Iterate public 2026 gazette issue numbers. Index itself is published on gov.cn; stop after missing 2 consecutive.
first=13146; step=20; alt=13086  # verified sequence 13146,13126,13106,13086,13066
issues=list(range(alt,first+1,step))[::-1]
orders=[]; pages={}
for no in issues:
    u=f'https://www.gov.cn/gongbao/2026/issue_{no}/'
    try:
        raw=get(u); pages[no]=raw; d=html.fromstring(raw); title=d.xpath('string(//title)').strip()
        found=[]
        for a in d.xpath('//a[@href]'):
            tx=' '.join(a.text_content().split()).replace('…','').strip()
            href=a.get('href','')
            if re.search(r'(?:国务院令|国务院各部门令|^中华人民共和国.+?令（(?:19|20)\d{2}年第\d+号）|^中华人民共和国.+?令（第\d+号）)',tx) and 'content_' in href:
                t2=re.sub(r'\s+','',tx)
                if not re.search(r'令（(?:第|[0-9]{4}年第)\d+号）',t2): continue
                if re.search(r'决定|条例|规定|办法|细则|目录|名录|清单|纲要|方案|规范|标准|公告|通知',t2):
                    found.append((tx,urllib.parse.urljoin(u,href)))
        for tx,href in found: orders.append({'issue':no,'issue_title':title,'title':tx,'url':href,'year':2026})
        print('issue',no,'items',len(found),title,'cumulative',len(orders),flush=True)
        if len(orders)>=10: break
    except Exception as e: print('skip',no,e,flush=True)
(r/'gazette_orders_index.json').write_text(json.dumps(orders,ensure_ascii=False,indent=2),encoding='utf-8')
# fetch individual original order pages (only orders; not speeches or unrelated notices)
sel=[]
for i,o in enumerate(orders):
    try:
        raw=get(o['url']); d=html.fromstring(raw); body=d.xpath('//*[@id="UCAP-CONTENT"]')
        txt=clean(body[0].text_content()) if body else ''
        # Keep only command text beginning with the order heading. Avoid pdf/image-only.
        if len(txt)<120: print('skip short',o['title'][:60],len(txt)); continue
        pub=''; m=re.search(r'var fbrq = "([^"]+)"',raw.decode('utf-8','replace')); pub=m.group(1) if m else ''
        oo={**o,'body':txt,'body_chars':len(re.sub(r'\s','',txt)),'publication_time_text':pub,'source_channel':'中国政府网—国务院公报','raw_file':str((r/'raw'/'gazette'/f'GZ{len(sel)+1:02d}.html').relative_to(r))}
        (r/'raw'/'gazette').mkdir(parents=True,exist_ok=True); (r/oo['raw_file']).write_bytes(raw)
        sel.append(oo)
        if len(sel)>=8: break
    except Exception as e: print('fetch err',o['title'][:50],e,flush=True)
(r/'gazette_orders_selected.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2),encoding='utf-8')
for x in sel: print(x['issue'],x['body_chars'],x['publication_time_text'],x['title'][:110])
