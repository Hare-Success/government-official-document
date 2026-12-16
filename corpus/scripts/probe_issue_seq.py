import sys,re,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
for n in [13146,13126,13106,13086,13066]:
    u=f'https://www.gov.cn/gongbao/2026/issue_{n}/'
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read(); d=html.fromstring(raw)
        print(n,len(raw),'title=',d.xpath('string(//title)').strip()[:80],'first matters=',[' '.join(a.text_content().split())[:80] for a in d.xpath('//a[@href]') if 'content_' in a.get('href','')][:3])
    except Exception as e: print(n,'ERR',e)
