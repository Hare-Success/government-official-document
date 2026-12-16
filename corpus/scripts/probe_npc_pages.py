import sys,json,re,urllib.request,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=45) as r: return r.url,r.read()
# index pagination for NPC resolutions/decisions
for u in ['http://www.npc.gov.cn/npc/c2/c12435/c12489/index_1.html','http://www.npc.gov.cn/npc/c2/c12435/c12489/index_22.html']:
    try:
        f,raw=get(u); d=html.fromstring(raw); print('\n',u,'->',len(raw),d.xpath('string(//title)')[:50]); 
        for a in d.xpath('//a[@href]')[:20]:
            tx=' '.join(a.text_content().split()); 
            if len(tx)>3: print(' ',tx[:95], a.get('href')[:120])
    except Exception as e: print('ERR',e)
# Check a raw gazette index issue traversal by current issue page 13146 for links of 年度索引 or 查看往期
for u in ['https://www.gov.cn/gongbao/2026/issue_13146/','https://www.gov.cn/gongbao/2026/']:
    try:
        f,raw=get(u); d=html.fromstring(raw); print('\n',u,len(raw),d.xpath('string(//title)')[:50]);
        print('links with years',[(a.text_content().strip()[:30],a.get('href')[:100]) for a in d.xpath('//a[@href]') if any(x in a.text_content() for x in ['2025年','2026年','往期','返回公报','公报目录'])][:15])
    except Exception as e: print('ERR',e)
