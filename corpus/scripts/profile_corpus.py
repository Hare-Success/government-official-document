import sys,json,re,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'corpus.jsonl').open(encoding='utf-8')]
print('n',len(rows))
b=[]
for x in rows:
    nsp='\n\n'.join(x['body'].splitlines()); s=x['title']
    if '附件' in x['body'][:500] or '正文请点击下载' in x['body']: continue
    b.append(x)
print('without early attachment marker',len(b))
# text stats to steer annotation
for typ in sorted({x['doc_type'] for x in rows}):
    a=[x for x in rows if x['doc_type']==typ]; print(typ,len(a),'median',sorted(x['text_chars'] for x in a)[len(a)//2],'min',min(x['text_chars'] for x in a),'max',max(x['text_chars'] for x in a))
print('first lines sample:',collections.Counter(x['body'].splitlines()[0][:25] for x in rows).most_common(15))
print('日期字段 e.g.',[(x['doc_id'],x['title'][:40],x['date_basis']) for x in rows if x['doc_id'] in ('NPC001','GZ001','BJ0001')])
print('internal bodies duplicate?',len({re.sub(r'\s','',x['body']) for x in rows}),len({re.sub(r'\s','',x['title']) for x in rows}))
titles=collections.defaultdict(list)
for x in rows: titles[re.sub(r'\s','',x['title'])].append((x['doc_id'],x['url']))
print('duplicate titles:',[(k[:90],v) for k,v in titles.items() if len(v)>1])
# Check true duplicates by first 100 body characters as normalized
for d1,d2 in [(a,b) for k,v in titles.items() if len(v)>1 for a,b in [v[0],v[1]]]:
    r1=rows[int(d1[2:])-1]; r2=rows[int(d2[2:])-1]; print('dup compare',d1,d2,r1['written_date'],r2['written_date'],'same body?',r1['text_sha256']==r2['text_sha256'],'head1',r1['body'][:50],'head2',r2['body'][:50])
