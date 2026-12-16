import sys,urllib.request,re,json,hashlib
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
u='https://www.gov.cn/yaowen/liebiao/202610/content_7084479.htm'
raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'}),timeout=30).read(); d=html.fromstring(raw)
paras=['\n'.join(x.strip() for x in n.text_content().splitlines() if x.strip()).replace('\u3000',' ').strip() for n in d.xpath('//*[@id="UCAP-CONTENT"]//p')]; paras=[x for x in paras if x and not x.startswith('</')]; body='\n'.join(paras); print('paras',len(paras),'chars',len(re.sub(r'\s','',body)),'head',body[:350].replace('\n',' / '),'tail',body[-300:].replace('\n',' / '))
# Save the official original HTML and parsed body only, plus explicit metadata, no altering quoted text.
print('js text present?', '全体会议公报' in body, 'normalized no spaces', len(re.sub(r'\s','',body)))
print('header and footer candidates',[(x.get('id'),x.get('class'),len(x.text_content())) for x in d.xpath('//div[@id="UCAP-CONTENT"]')])
if '全体会议公报' in body:
    outfile=r/'raw'/'gongbao'; outfile.mkdir(parents=True,exist_ok=True); fp=outfile/'CPPCC_20261029.html'; fp.write_bytes(raw)
    jsonpath=r/'gongbao_selected.json'
    rec={'type':'公报','year':2026,'date':'2026-10-29','date_basis':'正文括注通过日期、新华社电头与网页发布信息均为2026-10-29','title':'中国共产党第二十届中央委员会第五次全体会议公报','issuer':'中国共产党第二十届中央委员会','url':u,'source_channel':'中国政府网—要闻（新华社受权发布）','raw_file':str(fp.relative_to(r)),'raw_sha256':hashlib.sha256(raw).hexdigest(),'text':body,'text_chars':len(re.sub(r'\s','',body)),'evidence':'页面标题为“中国共产党第二十届中央委员会第五次全体会议公报__中国政府网”；正文首段括注“2026年10月29日中国共产党第二十届中央委员会第五次全体会议通过”；meta firstpublishedtime=2026-10-29-17:45:00','caveats':'受权发布的完整会议公报；用正文段取，不含网页导航/脚本。注意“公报”是文种，国务院公报/政府公报是刊物，不混计。'}
    jsonpath.write_text(json.dumps([rec],ensure_ascii=False,indent=2),encoding='utf-8'); print('saved',jsonpath)
else: print('NOT SAVE')
