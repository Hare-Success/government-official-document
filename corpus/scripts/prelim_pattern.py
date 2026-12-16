import sys,json,re,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
a=[json.loads(x) for x in (r/'beijing_selected_clean.jsonl').open(encoding='utf-8')]
# sample qualitative review: title endings and likely "transmittal" vs own policy notices, language of 公文
pat={'现将...通知':r'现将.{0,90}(?:印发|转发|下达|公布|发布|提出).{0,15}(?:你们|如下)','特此通知':r'特此通知[。.]?','请结合实际...':r'请(?:结合实际|认真|遵照|各级|有关).{0,25}(?:执行|落实|贯彻|执行)','根据...':r'(?:^|[。\n])(?:根据|依据|按照|遵照).{0,80}','为...':r'(?:^|[。\n])为(?:贯彻|落实|深入|进一步|规范|加强|做好|提高|推动|促进|切实|加快|保障|维护)','经...同意/研究':r'经(?:[^。\n]{0,35})(?:同意|研究|审议通过)','附件':r'(?:^|\n)附件[：:1１]?'}
for label,pat1 in pat.items(): print(label,sum(bool(re.search(pat1,x['body'])) for x in a))
print('body starts with issue number',sum(bool(re.match(r'^[^\n]{0,20}〔2026〕\d+号\s*\n',x['body'])) for x in a))
ends=collections.Counter()
for x in a:
    last=[l for l in x['body'].splitlines() if l.strip()]
    if last and re.match(r'^特此(?:通知|通告|公告)',last[-1]): ends[last[-1]]+=1
print('exact last-line closures',ends.most_common())
# print representative text with closure, an expository piece, a decision/opinion
for typ in ['通知','通告','公告','意见','决定','报告','批复','函']:
    cand=[x for x in a if x['doc_type']==typ]; print('\nTYPE',typ,len(cand));
    for x in cand[:2]: print(x['title'][:70],x['body'][:230].replace('\n',' / '),' ... LAST ',x['body'][-110:].replace('\n',' / '))
