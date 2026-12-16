import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
r=r'D:\SkillProjects\government-official-document-skill\corpus'
rows=[json.loads(l) for l in open(r+'\\corpus_final.jsonl',encoding='utf-8')]; by={x['doc_id']:x for x in rows}
units=[json.loads(l) for l in open(r+'\\annotations\\sentence_units.jsonl',encoding='utf-8')]
# Count all clauses ending with specific closing words; classify their function
rxes=['特此通知','特此通告','特此公告','特此函复','特此函告','特此致函','特此报告','特此请示','特此批复','特此函达','特此函告。','专此报告','专此批复']
for word in rxes:
    cands=[]
    for u in units:
        for s in u['units']:
            if word in s['text']: cands.append((u['doc_type'],u['doc_id'],s['text'][:80]))
    if cands: print(word,len(cands),collections.Counter(x[0] for x in cands),cands[:2])
print('\n END OF BODY (last 2 nonempty lines) by type, key ones')
for typ in ['请示','批复','函','通报','议案','决定','决议','命令（令）','公报','意见','报告','纪要']:
    sel=[x for x in rows if x['doc_type']==typ]
    print('\n',typ,len(sel))
    for x in sel[:3]:
        ll=[l for l in x['body'].splitlines() if l.strip()]; print('  ',x['doc_id'],'END', ' / '.join(ll[-3:])[:210])
