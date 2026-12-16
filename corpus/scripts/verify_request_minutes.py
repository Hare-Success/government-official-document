import sys,json,re
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus\research')
a=json.loads((r/'request-minutes.json').read_text(encoding='utf-8'))
print('doc count',len(a['documents']),'backups',len(a['backups_2025']))
for d in a['documents']+a['backups_2025']:
    raw=(r/d['raw_file']) if not (r/'request-minutes-raw'/d['raw_file']).exists() else r/'request-minutes-raw'/d['raw_file']
    # raw_file in JSON is relative to research dir? test
    print(d['type'],d['year'],'raw exists',raw.exists(),d['raw_file'],'text chars',len(d['text']),'title_ok?',d['title'][:30], 'date',d['date'])
    if not raw.exists(): continue
    doc=html.fromstring(raw.read_bytes()); # check first 30 chars of body present verbatim after whitespace removal
    norm=lambda s: re.sub(r'\s+','',s)
    t=norm(doc.text_content()); missing=0
    # Don't require exact due to tables, but report presence of the core phrase.
    sample=norm(d['text'])[:50]; print('   first50 in raw?',sample[:40] in t,'lenrawtext',len(t))
