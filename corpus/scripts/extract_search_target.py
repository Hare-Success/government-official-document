import sys,urllib.request,urllib.parse,re
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
q='site:ccdi.gov.cn 中国共产党第二十届中央委员会第五次全体会议公报'
u='https://www.so.com/s?q='+urllib.parse.quote(q)
raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=30).read(); d=html.fromstring(raw)
li=d.xpath('//li[contains(@class,"res-list")]')[0]; s=html.tostring(li,encoding='unicode'); print(s[:5000]); print('---attrs---'); print([(a.get('data-mdurl'),a.get('data-url'),a.get('href','')[:220]) for a in li.xpath('.//a[@href]')[:5]])
