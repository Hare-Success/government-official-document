import sys,json,re,hashlib,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
rows=[json.loads(l) for l in (r/'corpus_final.jsonl').open(encoding='utf-8')]
print('n',len(rows),'types',collections.Counter(x['doc_type'] for x in rows))
print('doc_ids sequential', [x['doc_id'] for x in rows[:2]],rows[-1]['doc_id'])
# all url unique & raw files exist; manifest text hash matches the body, count 667.
for x in rows:
    assert (r/x['raw_file']).exists(), x['doc_id']
    assert hashlib.sha256(x['body'].encode()).hexdigest()==x['text_sha256'], x['doc_id']
print('raw exists and text hashes pass')
print('main600 all validity yes',all(x.get('source_status',{}).get('有效性')=='是' for x in rows if x['corpus_layer']=='main600'))
print('source URL unique',len({x['url'] for x in rows}))
# identify any missing or malformed fields
print('missing fields:',[(x['doc_id'],k) for x in rows for k in ['title','issuer','written_date','url','body','doc_type'] if not x.get(k)][:15]); print('empty written_date',sum(not x.get('written_date') for x in rows))
# duplicate titles after strict sample
ct=collections.Counter(re.sub(r'\s','',x['title']) for x in rows); print('dup titles',[(k,v) for k,v in ct.items() if v>1])
# check any record date 2026 and missing in manifest. docs count
print('docs files',len(list((r/'docs').glob('DOC*.txt'))),'annotated',sum(1 for _ in (r/'annotations'/'doc_functions.jsonl').open(encoding='utf-8')))
# file sizes
print('readme exists', (r/'README.md').exists())
