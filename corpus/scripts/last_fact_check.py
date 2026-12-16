import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
a=[x for x in rows if x['doc_type']=='意见']; print('operational categories',collections.Counter(next((k for k in ['入学','招生','实施','指导','工作意见'] if k in x['title']),'普通') for x in a));
for x in a: print(x['doc_id'],x['title'])
reports=[x for x in rows if x['doc_type']=='报告']; print('reports 现将..报告如下',[(x['doc_id'],'现将' in x['body'],'报告如下' in x['body'],'受' in x['body'][:200]) for x in reports])
# stats latest patterns
p=json.load(open(r'D:\SkillProjects\government-official-document-skill\corpus\analysis\patterns.json',encoding='utf-8'))['formula_patterns']; print({k:p[k]['document_count'] for k in ['通知缘由目的开头','通知依据开头','现将事项通知如下','现就事项通知如下','特此通知','特此通告','通告引出事项','特此公告']})
