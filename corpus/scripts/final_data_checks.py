import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
r='D:\SkillProjects\government-official-document-skill\corpus'
rows=[json.loads(l) for l in open(r+'\\corpus_final.jsonl',encoding='utf-8')]
# 1) check whether sentences tagged etc are well normalized, and if any roles counts were weird from page residual
units=[json.loads(l) for l in open(r+'\\annotations\\sentence_units.jsonl',encoding='utf-8')]; print('units count',sum(len(x['units']) for x in units),'role total docs',collections.Counter(y for x in units for y in {z for a in x['units'] for z in a['signals']}).most_common(16))
# 2) check all citations/locate names from source.
for x in rows:
    if x['corpus_layer']=='main600':
        assert x['source_status']['有效性']=='是'
    assert x['text_chars']==len(re.sub(r'\s','',x['body']))
print('all text char counts valid')
#3) no internal title prefix contamination? source documents names
for x in rows:
    if x['doc_type']=='通知' and len(x['body'])<120: print('short',x['doc_id'],x['body'])
