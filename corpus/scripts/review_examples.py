import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
r=r'D:\SkillProjects\government-official-document-skill\corpus'
rows=[json.loads(l) for l in open(r+'\\corpus_final.jsonl',encoding='utf-8')]; by={x['doc_id']:x for x in rows}
pat=json.load(open(r+'\\analysis\\patterns.json',encoding='utf-8'))
for fn,v in pat['formula_patterns'].items():
    print('\n###',fn,v['doc_type'],v['document_count']); 
    for e in v['examples'][:3]: print(' ',e['doc_id'], e['sentence'][:260].replace('\n',' / '))
