import sys,json,re,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
res=r/'research'
# Load main600 and supplement 28 already assembled (current corpus.jsonl)
main=[json.loads(x) for x in (r/'corpus.jsonl').open(encoding='utf-8')]
base=[x for x in main if x['corpus_layer']=='main600']; assert len(base)==600
already=[x for x in main if x['corpus_layer']!='main600']; print('existing supp',len(already))
req=json.loads((res/'request-minutes.json').read_text(encoding='utf-8'))
cb=json.loads((res/'circular-bill.json').read_text(encoding='utf-8'))
# Validate raw text contains extracted sentences (not boilerplate) for request/minutes and circular/bill
rawpaths=res/'request-minutes-raw'
def norm(s): return re.sub(r'\s+','',s)
for d in req['documents']:
    raw=(res/d['raw_file']); assert raw.exists(),d['raw_file']
    # all are reported manual extracted. Verify by two characteristic 20-char fragments (first and one from middle)
    t=norm(raw.read_bytes().decode('utf-8','replace')); body=norm(d['text']); chunks=[body[len(body)*k//4:len(body)*k//4+24] for k in (0,1,2,3)]
    hit=sum(1 for c in chunks if c and c in t); print('req',d['type'],d['date'],len(d['text']),'frag hits',hit,'/4',d['title'][:35])
# Check circular raw_file names and content presence
for d in cb:
    raw=(res/'circular-bill-raw'/Path(d['raw_file']).name); print('cb',d['type'],d['year'],len(d['text']),'raw exists',raw.exists(),d['raw_file'],d['title'][:45]);
