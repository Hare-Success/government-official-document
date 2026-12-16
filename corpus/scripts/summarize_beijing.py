import sys,json,collections,re
sys.stdout.reconfigure(encoding='utf-8')
p=r"D:\SkillProjects\government-official-document-skill\corpus\beijing_2026.jsonl"
rows=[json.loads(x) for x in open(p,encoding='utf-8')]
print('rows',len(rows),'unique IDs',len({r['id'] for r in rows}),'unique body hashes',len({r['body_sha'] for r in rows}) if 'body_sha' in rows[0] else 'n/a')
print('warnings',collections.Counter(w for r in rows for w in r['warnings']))
print('body chars',min(r['body_chars'] for r in rows),'median',sorted(r['body_chars'] for r in rows)[len(rows)//2], 'total',sum(r['body_chars'] for r in rows))
print('dates: list years',collections.Counter(r['list_date'][:4] for r in rows),'written year',collections.Counter(r['written_date'][:4] for r in rows).most_common(12))
print('flags',collections.Counter(r['list_flag'] for r in rows),'short<100',sum(r['body_chars']<100 for r in rows),'short<300',sum(r['body_chars']<300 for r in rows))
print('source',collections.Counter(r['file_source'][:40] for r in rows).most_common(8))
for r in sorted(rows,key=lambda r:r['body_chars'])[:20]:
    print(r['body_chars'],r['id'],'date',r['list_date'],r['written_date'],'warnings',r['warnings'],'title',r['title'][:60],'body',r['body'][:60].replace('\n',' '))
print('with attachments',sum(bool(r['attachment_links']) for r in rows),'with malformed docno',sum('〔〕' in r['document_no'] for r in rows))
# rough suffix classifier
kinds=collections.Counter()
for r in rows:
    m=re.search(r'(决议|决定|命令（令）|命令\(令\)|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要)$',r['title'])
    kinds[m.group(1) if m else 'NONE']+=1
print('title endings',kinds)
