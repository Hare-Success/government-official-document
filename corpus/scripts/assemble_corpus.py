import sys,json,re,hashlib,collections
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
out=[]
# Beijing 600 selected from official active/valid policy list.
b=[json.loads(x) for x in (r/'beijing_selected_clean.jsonl').open(encoding='utf-8')]
assert len(b)==600 and len({x['norm_fp'] for x in b})==600
for i,d in enumerate(sorted(b,key=lambda x:(x['written_date'],x['id'])),1):
    out.append({'doc_id':f'BJ{i:04d}','corpus_layer':'main600','source_portal':'北京市人民政府—政策文件','doc_type':d['doc_type'],'title':d['title'].strip(),'issuer':d['org'],'written_date':d['written_date'],'date_basis':'页面[成文日期]字段','document_no':d['document_no'],'url':d['url'],'raw_file':d['raw_file'],'raw_sha256':d['raw_sha256'],'text_sha256':sha(d['body']),'text_chars':d['body_chars'],'source_status':{'有效性':d['validity'],'列表推荐':d['list_flag']},'attachment_urls':d['attachment_links'],'body':d['body']})
# NPC 20: parliamentary resolutions/decisions/public announcements; public posts with page date.
n=json.loads((r/'npc_selected.json').read_text(encoding='utf-8'))
for i,d in enumerate(sorted(n,key=lambda x:(x['publication_date'],x['url'])),1):
    pd=re.match(r'(\d{4})年(\d{1,2})月(\d{1,2})日',d['publication_date'])
    dt=f'{pd.group(1)}-{int(pd.group(2)):02d}-{int(pd.group(3)):02d}'
    out.append({'doc_id':f'NPC{i:03d}','corpus_layer':'scarcity_supplement','source_portal':'中国人大网—权威发布—决议决定','doc_type':d['doc_type'],'title':d['title'],'issuer':d['org'],'written_date':dt,'date_basis':'网页显示发布日期（非必然等同通过日）','adoption_text':d.get('adopting_date_text'),'url':d['url'],'raw_file':d['raw_file'],'raw_sha256':d['raw_sha256'],'text_sha256':sha(d['body']),'text_chars':d['body_chars'],'body':d['body']})
# Gazette orders 8 with full page; date from meta published time; order number parsed from title.
g=json.loads((r/'gazette_orders_selected.json').read_text(encoding='utf-8'))
for i,d in enumerate(g,1):
    doc=html.fromstring((r/d['raw_file']).read_bytes())
    meta={m.get('name'):m.get('content') for m in doc.xpath('//meta[@name]')}
    dt=(meta.get('firstpublishedtime') or '')[:10]
    issuer=re.match(r'(.+?(?:国务院|部|局|委员会|办公室))令',d['title']).group(1) if re.search(r'令',d['title']) else ''
    out.append({'doc_id':f'GZ{i:03d}','corpus_layer':'scarcity_supplement','source_portal':'中国政府网—国务院公报','doc_type':'命令（令）','title':d['title'],'issuer':issuer,'written_date':dt,'date_basis':'公报网页发布时间；公布/签署日见正文','document_no':re.search(r'令(（[^）]+）)',d['title']).group(1),'issue_title':d['issue_title'],'url':d['url'],'raw_file':d['raw_file'],'raw_sha256':hashlib.sha256((r/d['raw_file']).read_bytes()).hexdigest(),'text_sha256':sha(d['body']),'text_chars':d['body_chars'],'body':d['body']})
# Verify unique by body fingerprint and by URL
assert len({x['text_sha256'] for x in out})==len(out),(len(out),len({x['text_sha256'] for x in out}))
assert len({x['url'] for x in out})==len(out)
(r/'corpus.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in out)+'\n',encoding='utf-8')
print('corpus rows',len(out),'types',collections.Counter(x['doc_type'] for x in out),'layers',collections.Counter(x['corpus_layer'] for x in out),'chars',sum(x['text_chars'] for x in out))
print('years',collections.Counter(x['written_date'][:4] for x in out),'portals',collections.Counter(x['source_portal'] for x in out))
print('unique raw hashes',len({x['raw_sha256'] for x in out}),'unique text hashes',len({x['text_sha256'] for x in out}),'unique titles',len({re.sub(r'\s','',x['title']) for x in out}))
