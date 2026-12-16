import sys,json,re
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
for i,o in enumerate(json.loads((r/'gazette_orders_selected.json').read_text(encoding='utf-8'))):
    raw=(r/o['raw_file']).read_bytes(); d=html.fromstring(raw)
    metas={m.get('name'):m.get('content') for m in d.xpath('//meta[@name]')}
    h=d.xpath('//h1'); print('\n##',i+1,o['title'][:100]); print('meta',{k:v for k,v in metas.items() if k and any(s in k for s in ['first','last','lanmu','manu','description'])})
    print('body start',o['body'][:180].replace('\n',' / ')); print('body end',o['body'][-180:].replace('\n',' / '))
    print('dates descendants',sorted(set(re.findall(r'20\d{2}年\d{1,2}月\d{1,2}日',o['body'])))[:10])
