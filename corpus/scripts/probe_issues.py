import sys,json,re,urllib.request,time
sys.stdout.reconfigure(encoding='utf-8')
ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
from lxml import html
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=40) as r: return r.read()
# Probing gov.cn gazette issues in December 2026: article numbers curated from current and previous issue pages
issues=['13146','13145','13144','13143','13142','13141','13140','13139','13138','13137','13136','13135']
for issue in ['13145','13144','13143','13142']:
    u=f'https://www.gov.cn/gongbao/2026/issue_{issue}/'
    try:
        raw=get(u); d=html.fromstring(raw); print('\n',u,'len',len(raw),'title',d.xpath('string(//title)').strip()[:90]); 
        for a in d.xpath('//a[@href]'):
            tx=' '.join(a.text_content().split()); href=a.get('href','')
            if re.search(r'令（第|批复|通知|决定|公告|函|请示|通报|纪要|命令',tx) and 'content_' in href: print(' ',tx[:125],'=>',href[:90])
    except Exception as e: print('ERR',issue,e)
