import sys,json,re,hashlib
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'npc_2026_reparsed.jsonl').open(encoding='utf-8')]
# classify by title purpose: official resolutions/decisions; exclude election public announcements and meeting agenda/proposals/names not in scope.
def clean(s): return '\n'.join(x.strip() for x in re.sub(r'[ \u3000\t\xa0]+',' ',s or '').splitlines() if x.strip()).replace('\u200b','')
out=[]
for x in rows:
    t=x['title'].strip()
    if x['body_chars']<80: continue
    if re.search(r'的(决议|决定)$',t): typ='决议' if t.endswith('决议') else '决定'
    elif re.search(r'公告〔十四届〕.+号$',t): typ='公告'
    else: continue
    # page date is from URL path; original passage in body for decisions passed by NPC includes approving congress session; publication date is not necessarily adoption date: store explicit difference.
    raw=(r/x['raw_file']).read_bytes(); d=html.fromstring(raw)
    # publication date displayed by page JS can be in fbrq ... "2026年..."
    rawtxt=raw.decode('utf-8','replace'); m=re.search(r'var fbrq = "([^"]+)"',rawtxt); pub=m.group(1) if m else ''
    dateagree=re.search(r'（(20\d{2}年\d{1,2}月\d{1,2}日[^）]{0,55}通过)）',x['body'])
    adopt=dateagree.group(1) if dateagree else None
    doc={'id':'NPC-'+hashlib.sha256(x['url'].encode()).hexdigest()[:10],'doc_type':typ,'title':t,'org':'全国人民代表大会常务委员会' if '常务委员会' in t else '全国人民代表大会','written_date':(re.search(r'(20\d{2})年',adopt).group(1)+'-'+str(int(re.search(r'年(\d{1,2})月',adopt).group(1))).zfill(2)) if adopt else x['date'][:4]+'-'+x['date'][4:6], 'adopting_date_text':adopt,'publication_date':pub,'url':x['url'],'source_channel':'中国人大网—权威发布—决议决定','body':x['body'],'body_chars':x['body_chars'],'raw_file':x['raw_file'],'raw_sha256':x['raw_sha256'],'warnings':[]}
    out.append(doc)
    print(typ,doc['written_date'],doc['body_chars'],t[:90],'| published',pub)
(r/'npc_selected.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print('selected total',len(out),'per type',{k:sum(d['doc_type']==k for d in out) for k in sorted(set(d['doc_type'] for d in out))})
