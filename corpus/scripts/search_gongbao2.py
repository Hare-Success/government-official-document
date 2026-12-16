import sys,urllib.request,urllib.parse,re,time
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
for q in ['site:gov.cn 中国共产党第二十届中央委员会第五次全体会议公报','site:news.cn 中国共产党第二十届中央委员会第五次全体会议公报']:
    print('QUERY',q)
    u='https://www.so.com/s?q='+urllib.parse.quote(q)
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read(); d=html.fromstring(raw)
        for li in d.xpath('//li[contains(@class,"res-list")]')[:6]:
            print('  ', ' '.join(li.text_content().split())[:250]); print('    urls',[x.get('data-mdurl') for x in li.xpath('.//a[@data-mdurl]')[:3]])
    except Exception as e: print('ERR',e)
    time.sleep(2)
