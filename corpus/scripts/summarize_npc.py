import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
from pathlib import Path
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'npc_2026.jsonl').open(encoding='utf-8')]
print('n',len(rows),'titlestarts',collections.Counter(x['title'][-3:] for x in rows).most_common(20)); print('chars min/median/max',min(x['body_chars'] for x in rows),sorted(x['body_chars'] for x in rows)[len(rows)//2],max(x['body_chars'] for x in rows))
for x in rows:
    print(x['body_chars'],x['date'],x['title'][:128], '| err:',x['warnings'],'| origdate:',x['origin_date_text'][:30])
print('with head junk:',sum(x['body'].startswith('.TRS') for x in rows)); 
for x in rows[:3]: print('BODY>>',x['body'][:350].replace('\n',' / '),'...END:',x['body'][-130:].replace('\n',' / '))
