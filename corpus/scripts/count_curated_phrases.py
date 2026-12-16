import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
exprs=['印发给你们','现予印发','请结合实际认真贯彻落实','请认真贯彻执行','请结合实际抓好落实','请遵照执行','请认真贯彻落实','特此通知','特此通告','特此公告','特此致函','特此函复','特此请示','妥否，请批示','当否，盼复','特此报告','现批复如下','现函复如下','请予审议','以上议案，请予审议','现予公布','请贵单位','请予支持','请予批准','请予审核','请予以拨付','请审批拨付','请予审议一贯','会议指出','会议强调','会议要求','会议还研究了其他事项','按照有关规定','根据有关规定','经研究决定','经市政府同意','经研究，同意']
for e in exprs:
    docs=[x for x in rows if e in x['body']]; print(f'{e:20} docs={len(docs):3}',dict(collections.Counter(x['doc_type'] for x in docs).most_common(6)))
print('\nTOTAL chars:',sum(x['text_chars'] for x in rows))
# sample direct evidence for top terms
for t in ['贯彻落实','结合实际','统筹','压实','规范','进一步','持续','强化','坚持','依法','依规','统筹发展和安全']:
    hits=[x for x in rows if t in x['body']]; print(t,len(hits))
