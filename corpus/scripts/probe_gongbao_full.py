import sys,urllib.request,re
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
for u in ['https://www.gov.cn/yaowen/liebiao/202610/content_7084479.htm','https://www.news.cn/politics/20261029/1ed1fdb0c2c9490385fbc74a9989f5cc/c.html']:
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'}),timeout=30).read(); d=html.fromstring(raw); print('\n',u,len(raw),'TITLE',d.xpath('string(//title)').strip()[:100]);
        for sel in ['//*[@id="UCAP-CONTENT"]','//*[contains(@class,"pages_content")]','//*[@id="detail"]','//*[contains(@class,"detail")]','//*[contains(@class,"content")]']:
            es=d.xpath(sel); print(sel,[(x.tag,x.get('id'),len(x.text_content())) for x in es[:4]])
        txt=' '.join(d.xpath('//body//text()')); print('textlen',len(txt),'contains target', '中国共产党第二十届中央委员会第五次全体会议公报' in txt, 'tail',txt[-300:].replace('\n',' ')); print('meta',[(m.get('name'),m.get('content')[:80]) for m in d.xpath('//meta[@name]') if m.get('content')][:8])
    except Exception as e: print('ERR',u,e)
