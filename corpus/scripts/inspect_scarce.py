import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(x) for x in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
for x in rows:
    if x['doc_type'] in ['请示','批复','函','通报','纪要','议案','决议','公报']:
        print('\n==',x['doc_id'],x['doc_type'],x['written_date'],x['title'][:100]);
        lines=x['body'].splitlines(); print(' START:', ' / '.join(lines[:4])[:350]); print(' END:', ' / '.join(lines[-5:])[-420:])
