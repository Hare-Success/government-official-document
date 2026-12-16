import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
d=[x for x in rows if '建筑业资质晋升奖励申报' in x['title']]; print(len(d));
for x in d: print(x['doc_id'],x['title'],x['issued_date'] if 'issued_date' in x else '',x['written_date'],x['url'],x['document_no'],x['text_chars'],x['body'][:250].replace('\n',' / '))
print('same body first 400?',d[0]['body'][:400]==d[1]['body'][:400]); print('body equal',d[0]['body']==d[1]['body']); print('first 250 diff',[(i,a,b) for i,(a,b) in enumerate(zip(d[0]['body'],d[1]['body'])) if a!=b][:10])
print('not same issuance, url different',d[0]['url']!=d[1]['url'])
