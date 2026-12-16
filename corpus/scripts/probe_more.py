import sys, re, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=35).read()
for url in ['https://www.gov.cn/gongbao/2026/issue_13146/','https://www.gov.cn/gongbao/2026/issue_13126/','http://www.npc.gov.cn/npc/c2/c12435/c12489/','https://www.npc.gov.cn/npc/c2/c12435/c12489/']:
    print('##',url)
    try:
        raw=get(url); t=raw.decode('utf-8','replace'); print(' len',len(raw),'title',re.search(r'<title[^>]*>(.*?)</title>',t,re.S).group(1).strip()[:100] if re.search(r'<title',t) else '')
        doc=html.fromstring(raw)
        for a in doc.xpath('//a[@href]')[:60]:
            tx=' '.join(a.text_content().split()); hr=a.get('href')
            if tx: print(' ',tx[:100],'->',hr[:130])
    except Exception as e: print(' ERR',repr(e))
