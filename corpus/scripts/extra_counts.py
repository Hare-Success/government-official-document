import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
# derive more exact counts for additional card claims
for name,pred in {
 '意见 有 numbered section 一、':lambda x:x['doc_type']=='意见' and bool(re.search(r'(?:^|\n)一、',x['body'])),
 '意见 有 工作要求/组织保障':lambda x:x['doc_type']=='意见' and any(k in x['body'] for k in ['工作要求','组织保障','保障措施','实施保障','组织管理']),
 '决定 有“决定如下”或“决定：”':lambda x:x['doc_type']=='决定' and bool(re.search(r'决定如下[：:]|决定[：:]',x['body'])),
 '通知 有 numbered sections':lambda x:x['doc_type']=='通知' and bool(re.search(r'(?:^|\n)一、',x['body'])),
 '通知 with "现将"':lambda x:x['doc_type']=='通知' and '现将' in x['body'],
 '通知 with "特此通知"':lambda x:x['doc_type']=='通知' and '特此通知' in x['body'],
 '通告 有 一、':lambda x:x['doc_type']=='通告' and bool(re.search(r'(?:^|\n)一、',x['body'])),
 '请示 有 一、':lambda x:x['doc_type']=='请示' and bool(re.search(r'(?:^|\n)一、',x['body'])),
 '通报 有 一、':lambda x:x['doc_type']=='通报' and bool(re.search(r'(?:^|\n)一、',x['body'])),
 '报告3篇 all long':lambda x:x['doc_type']=='报告',
 '命令25篇 全部现予公布':lambda x:x['doc_type']=='命令（令）' and '现予公布' in x['body'],
 '命令25篇 标题行 中华人民共和国国务院令':lambda x:x['doc_type']=='命令（令）' and x['body'].startswith('中华人民共和国国务院令'),
}.items():
    ds=[x for x in rows if pred(x)]; print(name,len(ds),[x['doc_id'] for x in ds[:4]])
# exact no title-ending period check? compare title period counts
print('title has trailing punctuation',[(x['doc_id'],x['doc_type'],x['title'][-20:]) for x in rows if re.search(r'[。；，：]$',x['title'])][:15])
# list examples for number format old/new (not for claim without checking)
print('pairs:', '妥否' ,[(x['doc_id'],x['doc_type']) for x in rows if '妥当' in x['body']][:3])
