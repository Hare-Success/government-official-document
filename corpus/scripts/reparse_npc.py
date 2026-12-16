import sys,json,re
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'npc_2026.jsonl').open(encoding='utf-8')]
def clean(s): return '\n'.join(x.strip() for x in re.sub(r'[ \u3000\t\xa0]+',' ',s or '').splitlines() if x.strip()).replace('\u200b','')
for x in rows:
    raw=(r/x['raw_file']).read_bytes(); d=html.fromstring(raw); candidates=d.xpath('//div[contains(@class,"TRS_Editor")]')
    for e in candidates:
        for bad in e.xpath('.//style|.//script'): bad.drop_tree()
    candidates=[e for e in candidates if len(clean(e.text_content()))>30]
    body=max([clean(e.text_content()) for e in candidates],key=len,default='')
    x['body']=body; x['body_chars']=len(re.sub(r'\s','',body)); x['warnings']=[] if x['body_chars']>=100 else ['short_body']
(r/'npc_2026_reparsed.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)+'\n',encoding='utf-8')
print('reparsed',len(rows),'empty',sum(x['body_chars']==0 for x in rows),'under100',sum(x['warnings']==['short_body'] for x in rows))
for x in rows:
    if x['body_chars']>=100 and re.search(r'的决议$',x['title']): print(x['body_chars'],x['date'],x['title'][:105],x['body'][:140].replace('\n',' / '))
