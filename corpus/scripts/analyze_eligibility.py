import sys,json,collections,re,hashlib
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(x) for x in open(r"D:\SkillProjects\government-official-document-skill\corpus\beijing_2026.jsonl",encoding='utf-8')]
types='决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要'
def typ(r):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',r['title'])
    m=re.search('('+types+')$',t)
    if m: return m.group(1).replace('命令（令）','命令')
    if '人民政府令' in t or '人民政府关于' in t and '令' in t: return '命令?'
    return '无标题文种'
for label,pred in [
 ('all',lambda r:True),
 ('title_type_yes',lambda r:typ(r)!='无标题文种'),
 ('typed_date2026',lambda r:typ(r)!='无标题文种' and r['written_date'].startswith('2026')),
 ('typed_date2026_body>=100',lambda r:typ(r)!='无标题文种' and r['written_date'].startswith('2026') and r['body_chars']>=100),
 ('typed_2026_body>=100 attach',lambda r:typ(r)!='无标题文种' and r['written_date'].startswith('2026') and r['body_chars']>=100 and r['attachment_links']),
 ('typed_2026_body>=100 no_attach',lambda r:typ(r)!='无标题文种' and r['written_date'].startswith('2026') and r['body_chars']>=100 and not r['attachment_links']),
 ('typed_pub2026',lambda r:typ(r)!='无标题文种' and r['list_date'].startswith('2026')),
]:
    rr=[r for r in rows if pred(r)]; print(label,len(rr),collections.Counter(typ(r) for r in rr))
print('NONE-type samples:')
for r in [r for r in rows if typ(r)=='无标题文种'][:65]: print(r['list_date'],r['written_date'],r['body_chars'],r['title'][:95])
print('attachments extensions',collections.Counter(p.rsplit('.',1)[-1].lower() for r in rows for p in r['attachment_links']).most_common(12))
print('files with attachments count by body>=100',sum(bool(r['attachment_links']) for r in rows if r['body_chars']>=100))
print('body has 正文请点击',sum('正文请点击' in r['body'] for r in rows))
print('warnings short>=100?',sum(r['body_chars']>=100 for r in rows if 'short_body' in r['warnings']))
print('examples complete-looking 100-300:')
for r in [r for r in rows if typ(r)!='无标题文种' and r['written_date'].startswith('2026') and 100<=r['body_chars']<250][:15]: print(r['body_chars'],r['title'][:60],r['written_date'],r['attachment_links'][:1],r['body'][-70:].replace('\n',' / '))
