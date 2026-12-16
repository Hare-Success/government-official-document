import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
r=r'D:\SkillProjects\government-official-document-skill\corpus'
rows=[json.loads(l) for l in open(r+'\\corpus_final.jsonl',encoding='utf-8')]
print(len(rows),collections.Counter(x['doc_type'] for x in rows)); print('raw_files exists all',all(__import__('os').path.exists(r+'\\'+x['raw_file']) for x in rows))
# Check possible low-value / invalid docs: statements or share of very short body etc.
for x in rows:
    if x['doc_type']=='公告' and x['text_chars']<150: print('short公告',x['doc_id'],x['title'])
# Short extract in the 600 main - true standalone long-ish text? count >=300 or ending dated
main=[x for x in rows if x['corpus_layer']=='main600']; print('main chars',sum(x['text_chars'] for x in main),'min',min(x['text_chars'] for x in main))
print('supplement',len(rows)-len(main),collections.Counter(x['doc_type'] for x in rows if x['corpus_layer']!='main600'))
# source portal table
for k,v in collections.Counter(x['source_portal'] for x in rows).items(): print(k,v)
