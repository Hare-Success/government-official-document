import sys,json,re,hashlib,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
# Probe a few read-only stats about actual body constructions for extraction design before tagging
sel=[json.loads(x) for x in (r/'selected_beijing600.jsonl').open(encoding='utf-8')]
for x in sel[:1]: print(json.dumps({k:v for k,v in x.items() if k not in ['body','paragraphs']},ensure_ascii=False)[:1500])
# frequencies of final patterns in first and last paragraphs only as hints, not a finished analysis
end=collections.Counter()
for x in sel:
    last=re.sub(r'\s+','',x['body'].splitlines()[-1])
    m=re.search(r'特此(通知|通告|公告|函复|函告|报告|批复|说明|函达?)',x['body'])
    if m: end[m.group(1)]+=1
    else: end['无固定结语']+=1
print('closing hints',end.most_common())
print('have 现将...',sum(bool(re.search(r'现将|现予|现就|现提出|现批复|现答复',x['body'])) for x in sel))
print('dates eq written != published',sum(x['written_date']!=x['published_date'] for x in sel), 'empty date',sum(not x['written_date'] for x in sel))
print('data ending date on paragraph in doc last lines:',sum(bool(re.search(r'20\d{2}年\d{1,2}月\d{1,2}日',x['body'][-120:])) for x in sel))
print('flagged 6:\n', [(x['id'],x['title'][:70],x['validity'],x['list_flag']) for x in sel if x['validity']!='是'])
# sizes of all raw folder
print('beijing raw MB',sum(p.stat().st_size for p in (r/'raw'/'beijing').glob('*.html'))/1e6)
