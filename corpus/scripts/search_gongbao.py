import sys, urllib.request, urllib.parse, re, time
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
queries=['2026年 全会 公报 中国共产党 委员会 全体会议 公报','2026年 全会公报 市委 全会','2026年 公报 "全体会议公报" gov.cn','2026年 公报 市人民政府 全体会议']
for q in queries:
    print('QUERY',q)
    u='https://www.so.com/s?q='+urllib.parse.quote(q)
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read(); d=html.fromstring(raw)
        for li in d.xpath('//li[contains(@class,"res-list")]')[:10]:
            t=' '.join(li.text_content().split())[:240]
            links=li.xpath('.//a[@href]/@href')
            print(' -',t[:200],'|',links[0][:150] if links else '')
    except Exception as e: print('ERR',e)
    time.sleep(2)
