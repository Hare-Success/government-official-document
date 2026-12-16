import sys,re,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=45) as r: return r.url,r.read()
for u in ['http://www.npc.gov.cn/npc/c2/c30834/202603/t20260313_453198.html','https://www.gov.cn/gongbao/2026/issue_13146/202612/content_7088233.html','https://www.gov.cn/gongbao/2026/issue_13126/202611/content_7087458.html']:
    final,raw=get(u); d=html.fromstring(raw); print('\n###',final)
    if 'npc.gov.cn' in final:
        for e in d.xpath('//*[contains(@class,"TRS_Editor")]'): print('TRS',len(e.text_content()),repr(' '.join(e.text_content().split())[:280]),repr(' '.join(e.text_content().split())[-200:])); print('time text', [' '.join(x.text_content().split())[:200] for x in d.xpath('//*[contains(text(),"来源") or contains(@id,"zzrq") or contains(@id,"fbrq")]')[:6]])
    else:
        for e in d.xpath('//*[@class="pages_content"]'):
            t='\n'.join(x.strip() for x in e.text_content().splitlines() if x.strip()); print('len',len(t),'HEAD',t[:900],'TAIL',t[-500:]);
        for sel in ['//*[contains(@class,"pages_date")]','//*[contains(@class,"pub")]','//*[contains(@class,"gongbao") and text()]']:
            print(sel, [' '.join(x.text_content().split())[:200] for x in d.xpath(sel)[:6]])
# test source gazette index for past issues (2025)
final,raw=get('https://www.gov.cn/gongbao/2026/issue_13146/'); d=html.fromstring(raw); print('\nindex headings', [' '.join(x.text_content().split())[:120] for x in d.xpath('//*[contains(@class,"gongbao") or contains(@id,"gongbao")]')[:10]])
print('gazette time markers', [' '.join(x.text_content().split())[:140] for x in d.xpath('//*[contains(text(),"2026年第34号") or contains(text(),"2026年第33号") or contains(text(),"2026年第32号")]')[:10]])
print('all relevant anchor href', [(a.text_content().strip(),a.get('href')) for a in d.xpath('//a[@href]') if 'issue_' in a.get('href','')][:25])
