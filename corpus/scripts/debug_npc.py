import sys,json,re,hashlib
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'npc_2026.jsonl').open(encoding='utf-8')]
for x in rows:
    if x['body_chars']==0:
        raw=(r/x['raw_file']).read_bytes(); d=html.fromstring(raw); print('\nZERO',x['title'][:60],x['url'],'lenraw',len(raw),'textlen',len(d.text_content()))
        for cls in ['TRS_Editor','pages_content','content','detail','article','news','main']:
            es=d.xpath('//*[contains(@class,"%s")]'%cls); print(' ',cls,len(es),[(e.tag,len(e.text_content()),len(e.xpath('.//style')),e.get('class')) for e in es[:4]])
        # raw around the page title phrase
        for m in list(re.finditer(r'<script|TRS_Editor|正文|新华社|content|endtext|zoom|font',raw.decode('utf-8','replace')))[:25]:
            pass
        break
# inspect one good and one bad structure specifically
x=[x for x in rows if x['body_chars']==0][0]; raw=(r/x['raw_file']).read_bytes().decode('utf-8','replace')
print('HAS style',raw.count('<style'),'has TRS',raw.count('TRS_Editor'),'has 新华社',raw.count('新华社'),'body snippet positions',[(raw.find(a),a) for a in ['TRS_Editor','新华社','page_content','zoom','conTxt','main-content']])
print(raw[raw.find('TRS_Editor')-400:raw.find('TRS_Editor')+550] if 'TRS_Editor' in raw else raw[-5000:])
