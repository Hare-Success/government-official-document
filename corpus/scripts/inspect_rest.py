import sys,json,re,collections,hashlib
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(x) for x in open(r"D:\SkillProjects\government-official-document-skill\corpus\beijing_2026.jsonl",encoding='utf-8')]
types='决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要'
def typ(r):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',r['title'])
    m=re.search('('+types+')$',t); return m.group(1).replace('命令（令）','命令') if m else None
def norm(r): return re.sub(r'\s+','',re.sub(r'（?此件(?:公开发布|依申请公开|主动公开|不予公开)）?','',r['body']))
for r in rows: r['doc_type']=typ(r); r['norm_fingerprint']=hashlib.sha256(norm(r).encode()).hexdigest() if r['body_chars']>=100 else None
eligible=[r for r in rows if r['doc_type'] and r['written_date'].startswith('2026') and r['body_chars']>=100]
seen=set(); uniq=[]
for r in eligible:
    if r['norm_fingerprint'] in seen: continue
    seen.add(r['norm_fingerprint']); uniq.append(r)
def endsign(r): return bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',r['body'].strip()))
core=[r for r in uniq if (r['body_chars']>=180 and endsign(r)) or r['body_chars']>=300]
rest=[r for r in uniq if r not in core]
print('core',len(core),'rest',len(rest))
for r in sorted(rest,key=lambda r:-r['body_chars'])[:75]:
    print(r['body_chars'],r['written_date'],r['doc_type'],'end:',repr(r['body'][-65:].replace('\n',' / ')),'title:',r['title'][:68],'url:',r['id'])
