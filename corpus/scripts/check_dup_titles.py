import sys,json,re,collections,hashlib
sys.stdout.reconfigure(encoding='utf-8')
r=r'D:\SkillProjects\government-official-document-skill\corpus'
rows=[json.loads(x) for x in open(r+'\\corpus.jsonl',encoding='utf-8')]
byid={x['doc_id']:x for x in rows}
for a,b in [('BJ0211','BJ0214'),('BJ0491','BJ0555')]:
    x,y=byid[a],byid[b]; print('\nDUP TITLE',x['title']); print(a,x['written_date'],x['document_no'],x['text_chars'],x['body'][:400].replace('\n',' / ')); print(b,y['written_date'],y['document_no'],y['text_chars'],y['body'][:400].replace('\n',' / ')); print('same body',x['body']==y['body'])
