import sys,json,re,hashlib,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
root=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (root/'beijing_2026.jsonl').open(encoding='utf-8')]
types='决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要'
def typ(r):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',r['title'])
    m=re.search('('+types+')$',t)
    return m.group(1).replace('命令（令）','命令') if m else None
# Normalization only for dedup/fingerprint, original paragraphs kept separately.
def norm(r):
    s=re.sub(r'\s+','',r['body'])
    s=re.sub(r'（?此件(?:公开发布|依申请公开|主动公开|不予公开)）?','',s)
    s=re.sub(r'北京市人民政府|北京市','',s)
    return s
for r in rows:
    r['doc_type']=typ(r)
    r['norm_fingerprint']=hashlib.sha256(norm(r).encode()).hexdigest() if r['body_chars']>=100 else None
eligible=[r for r in rows if r['doc_type'] and r['written_date'].startswith('2026') and r['body_chars']>=100]
print('eligible',len(eligible),'title_doc_type',collections.Counter(r['doc_type'] for r in eligible))
# duplicate families: exact raw body originals are not enough: identical body across multiple access links/decisions
fams=collections.defaultdict(list)
for r in eligible: fams[r['norm_fingerprint']].append(r)
print('unique norm fingerprints',len(fams),'duplicate families',[(len(v),[x['title'][:50] for x in v[:6]]) for k,v in fams.items() if len(v)>1][:20])
print('raw body dupes',len({r['body'] for r in eligible}))
# Filter to no-attachment short gov notice or any body long enough to have substantial own text. Assess body ending.
for r in eligible:
    r['body_ends_with_signoff']=bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',r['body'].strip()))
    r['body_end_chars']=r['body'][-55:].replace('\n',' / ')
print('signoff ending',collections.Counter((r['body_ends_with_signoff'],bool(r['attachment_links'])) for r in eligible))
for key in ['body>=180 and ends sign','body>=180 and no attachment','body>=180 and ends sign or len>=300','short but ends sign']:
    if key=='body>=180 and ends sign': sel=[r for r in eligible if r['body_chars']>=180 and r['body_ends_with_signoff']]
    elif key=='body>=180 and no attachment': sel=[r for r in eligible if r['body_chars']>=180 and not r['attachment_links']]
    elif key=='body>=180 and ends sign or len>=300': sel=[r for r in eligible if (r['body_chars']>=180 and r['body_ends_with_signoff']) or r['body_chars']>=300]
    else: sel=[r for r in eligible if r['body_chars']<180 and r['body_ends_with_signoff']]
    print(key,len(sel),collections.Counter(r['doc_type'] for r in sel))
sel=[r for r in eligible if (r['body_chars']>=180 and r['body_ends_with_signoff']) or r['body_chars']>=300]
print('selected unique normfp',len({r['norm_fingerprint'] for r in sel}),'unique original body',len({r['body'] for r in sel}))
for kw in ['此件不公开','此件依申请公开','此件不予公开','此件公开发布','此件主动公开']:
    print(kw,sum(kw in r['body'] for r in sel))
