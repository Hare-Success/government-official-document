import sys, urllib.request, re
from lxml import html
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
for u in ['https://www.ccdi.gov.cn/toutiaon/202610/t20261029_454485.html','https://www.ccdi.gov.cn/toutiaon/202610/t20261029_454484.html']:
    try:
        raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':ua}),timeout=25).read(); d=html.fromstring(raw); print(u,len(raw),'TITLE',d.xpath('string(//title)').strip()[:90])
        print('h1', [x.text_content().strip()[:80] for x in d.xpath('//h1|//h2')[:5]]); print('body len',len(' '.join(d.xpath('//body//text()'))))
    except Exception as e: print('ERR',u,e)
