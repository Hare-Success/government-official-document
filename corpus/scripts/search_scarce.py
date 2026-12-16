import sys, urllib.request, urllib.parse, re, time
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
queries=[
 'site:gov.cn 请示 2026年 人民政府',
 'site:gov.cn 会议纪要 2026年 人民政府',
 'site:gov.cn 决议 2026年 人民代表大会',
 'site:gov.cn 通报 2026年 人民政府',
 'site:gov.cn 议案 2026年 人民代表大会',
 'site:beijing.gov.cn 北京市人民政府令 2026年',
 'site:gov.cn 批复 2026年 人民政府',
 'site:gov.cn 函 2026年 人民政府',
 'site:gov.cn 命令 2026年 人民政府令',
 'site:gov.cn 公报 2026年 人民政府公报',
]
for q in queries:
    print('QUERY',q)
    url='https://www.bing.com/search?format=rss&setlang=zh-hans&cc=CN&q='+urllib.parse.quote(q)
    try:
        data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=25).read()
        doc=html.fromstring(data)
        items=doc.xpath('//item')
        print(' count',len(items))
        for it in items[:12]:
            print(' ', (it.findtext('title') or '')[:90], '|', (it.findtext('link') or '')[:140])
    except Exception as e: print(' ERR',e)
    time.sleep(1)
