import sys,json,collections,re
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(x) for x in open(r"D:\SkillProjects\government-official-document-skill\corpus\beijing_2026.jsonl",encoding='utf-8')]
types='决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要'
def typ(r):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',r['title'])
    m=re.search('('+types+')$',t)
    return (m.group(1).replace('命令（令）','命令') if m else '无标题文种')
typed=[r for r in rows if typ(r)!='无标题文种' and r['written_date'].startswith('2026') and r['body_chars']>=100]
for t in [100,150,180,200,250,300]: print('body>=',t,sum(r['body_chars']>=t for r in typed),collections.Counter(typ(r) for r in typed if r['body_chars']>=t))
print('date written != list for typed',sum(r['written_date']!=r['list_date'] for r in typed))
print('out of year list=2026 but written 2025',[(r['id'],r['written_date'],r['title'][:40]) for r in typed if not r['written_date'].startswith('2026')][:20])
print('malformed docno count',sum(bool(re.fullmatch(r'〔〕号',r['document_no'])) for r in typed))
print('types specific:')
for r in typed:
    if typ(r) in ('决定','报告','公报','函','批复'): print(typ(r),r['body_chars'],r['written_date'],r['document_no'],r['title'][:100],r['url'])
print('gov validity counts',collections.Counter(r['validity'] for r in typed))
print('list flag no',sum(r['list_flag']!='是' for r in typed), [r['title'][:60] for r in typed if r['list_flag']!='是'][:15])
# count publisher orgs
print('different orgs',len(set(r['org'] for r in typed)), collections.Counter(r['org'] for r in typed).most_common(10))
# bodies containing doc's own title? signature?
for r in typed[:0]: pass
