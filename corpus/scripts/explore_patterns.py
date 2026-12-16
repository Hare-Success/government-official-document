import sys,json,re,collections,statistics
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
print('total',len(rows),'chars',sum(x['text_chars'] for x in rows)); print('dates by year',collections.Counter(x['written_date'][:4] for x in rows),'no date',[x['doc_id'] for x in rows if not re.match(r'20\d{2}-\d{2}',x['written_date'])][:10])
print('types',collections.Counter(x['doc_type'] for x in rows)); print('layers',collections.Counter(x['corpus_layer'] for x in rows)); print('bases',collections.Counter(str(x['date_basis'])[:55] for x in rows).most_common(12))
print('raw exists',sum((__import__('pathlib').Path(r'D:\SkillProjects\government-official-document-skill\corpus')/x['raw_file']).exists() for x in rows),len(rows))
# sentence stats by type computing only sizeable docs >=300 chars
def sents(s): return [x.strip() for x in re.split(r'(?<=[。！？])',re.sub(r'\s+','',s)) if len(x.strip())>=8]
for typ in ['通知','通告','公告','意见','决定','决议','命令（令）','报告','批复','函','公报','请示','通报','议案','纪要']:
    a=[x for x in rows if x['doc_type']==typ]; ss=[len(s) for x in a for s in sents(x['body'])]; med=round(statistics.median(ss),1) if ss else 0; print(f'{typ}: n={len(a)} med_sent={med} maxdoc={max(x["text_chars"] for x in a)} min={min(x["text_chars"] for x in a)}')
# generic pattern frequencies across all / per type
patterns={
 '现将…如下':r'现将[^。\n]{0,70}如下[：:]',
 '现就…如下':r'现(?:就[^。\n]{0,70})?(?:通知|通告|公告)如下[：:]',
 '现批复如下':r'现批复如下[：:]', '现函复如下':r'现(?:函复|答复)如下[：:]', '现纪要如下':r'现纪要如下[：:]?',
 '特此通知':r'特此通知', '特此通告':r'特此通告', '特此公告':r'特此公告', '特此函复/函告':r'特此(?:函复|函告|致函)', '请批示':r'(?:妥否|当否|以上请示[^。\n]{0,10})[，,]?请批示', '请予审议':r'请(?:予|予以)?审议',
 '根据…':r'根据[^。\n]{1,80}', '为…目的':r'(?:^|\n)为[^。\n]{1,80}',
 '请结合实际贯彻落实':r'请结合实际[^。\n]{0,28}贯彻(?:执行|落实)|请结合实际[^。\n]{0,28}(?:执行|落实)', '按照有关规定':r'(?:按照|依照|依据)有关规定', '经研究决定':r'经(?:研究|审定|批准|同意|会议审议通过|区政府|市政府)[^。\n]{0,20}(?:决定|同意|批准|通过)',
 '会议指出':r'会议(?:指出|强调|要求|认为|研究|听取|审议)', '不得':r'不得', '应当':r'应当', '原则上':r'原则上', '进一步':r'进一步', '持续':r'持续', '加强':r'加强', '落实':r'落实',
}
for p,rx in patterns.items():
    c=collections.Counter(x['doc_type'] for x in rows if re.search(rx,x['body'])); print(f'{p}: {sum(c.values())} docs',dict(c.most_common(8)))

