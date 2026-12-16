import sys,json,re,hashlib,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'most_not_target.txt').read_text(encoding='utf-8').splitlines()] if (r/'most_not_target.txt').exists() else []
# We already saved selected; report raw, selected Beijing, counts by issuer and docs missing end signature etc.
sel=[json.loads(x) for x in (r/'selected_beijing600.jsonl').open(encoding='utf-8')]
print('all ids',len(sel))
print('types',collections.Counter(x['doc_type'] for x in sel))
print('status distributed',collections.Counter(x['validity'] for x in sel),'flag',collections.Counter(x['list_flag'] for x in sel))
print('org top',collections.Counter(x['org'] for x in sel).most_common(8),'unique orgs',len({x['org'] for x in sel}))
print('has attachments',sum(bool(x['attachment_links']) for x in sel), 'docs with original link')
print('pub but no effective number, etc', collections.Counter(x['document_no'] in ('','〔〕号') for x in sel))
# Validate positive selection no empty; ensure all source URLs distinct and raw files exist.
print('raw all exist',all((r/x['raw_file']).exists() for x in sel), 'unique raw sha',len({x['raw_sha256'] for x in sel}))
print('sample org', sorted({x['org'] for x in sel})[:25]); print('sample dates', sorted(x['written_date'] for x in sel)[:10], sorted(x['written_date'] for x in sel)[-5:])
