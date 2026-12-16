import sys,json,re,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
rows=[json.loads(l) for l in (r/'corpus_final.jsonl').open(encoding='utf-8')]
for i in ['通知','通告','公告','意见','决定','决议','命令（令）','报告','批复','函','公报','请示','通报','议案','纪要']:
    a=[x for x in rows if x['doc_type']==i]
    lens=[x['text_chars'] for x in a]
    print(f'{i:6} n={len(a):3} 字数合计={sum(lens):7} 中位={sorted(lens)[len(lens)//2]:5} 最短={min(lens):4} 最长={max(lens):6}')
print('sources:',collections.Counter(x['source_portal'] for x in rows))
# Show possibly corrupted OCR/odd words? count main set duplicated or empty line; title sentence has e.g. （便民...）
# check early metadata boilerplate: any raw warnings?
for x in rows:
    if not x['body'].strip(): print('empty',x['doc_id'])
# Count of article/internal attached content with trailing title duplication
print('corpus total chars',sum(x['text_chars'] for x in rows))
print('date source',collections.Counter('成文日期字段' if x['date_basis']=='页面[成文日期]字段' else '其他日期依据' for x in rows))
# exact authoring org counts
print('issuer missing',sum(not x['issuer'] for x in rows),'top issuer',collections.Counter(x['issuer'] for x in rows).most_common(12))
# status of initial source
print('validity',collections.Counter((x.get('source_status') or {}).get('有效性') for x in rows))
