import sys,re,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':ua})
    with urllib.request.urlopen(req,timeout=40) as r: return r.url, r.read()
def show(url):
    final,raw=get(url); t=raw.decode('utf-8','replace'); d=html.fromstring(raw)
    print('\n###', final, len(raw));
    print('TITLE', [x.strip() for x in d.xpath('//title/text()')][:1]); print('H1', [' '.join(h.text_content().split())[:200] for h in d.xpath('//h1|//h2|//div[contains(@class,"title")]')[:6]])
    for m in d.xpath('//meta[@name]')[:15]: print('meta',m.get('name'),(m.get('content') or '')[:160])
    for sel in ['//*[contains(@class,"pages_content")]','//*[contains(@class,"TRS_Editor")]','//*[contains(@id,"UCAP-CONTENT")]','//*[contains(@class,"content") and not(contains(@class,"news"))]','//*[contains(@class,"detail")]']:
        ns=d.xpath(sel); print('selector',sel,[(n.tag,n.get('class'),len(n.text_content())) for n in ns[:5]])
    print('TEXT LEN', len(' '.join(d.xpath('//body//text()'))))
    print('SAMPLE', ' '.join(d.xpath('//body//text()')).strip()[:600].replace('\n',' '))
for u in ['https://www.gov.cn/gongbao/2026/issue_13146/202612/content_7088233.html','http://www.npc.gov.cn/npc/c2/c30834/202603/t20260313_453198.html','http://www.npc.gov.cn/npc/c2/c12435/c12489/index.html']:
    try: show(u)
    except Exception as e: print('ERR',u,repr(e))
# look for gazette year/year index
final,raw=get('https://www.gov.cn/gongbao/2026/issue_13146/'); d=html.fromstring(raw); print('links around 2026', [(a.text_content().strip(),a.get('href')) for a in d.xpath('//a[@href]') if '2026' in a.text_content() or '2025' in a.text_content()][:30])
