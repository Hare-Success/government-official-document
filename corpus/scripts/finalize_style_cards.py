import sys,json,re,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus'); rows=[json.loads(l) for l in (r/'corpus_final.jsonl').open(encoding='utf-8')]; by={x['doc_id']:x for x in rows}
doc=(json.loads((r/'analysis'/'style_cards_draft.json').read_text(encoding='utf-8')))
cards=doc['cards']; assert len(cards)==13
cards += [
 dict(card='意见—围绕问题和目标提出可执行的思路措施', types=['意见','实施意见','指导意见'], functions=['阐明总体要求或工作原则','分析重点问题','提出办理措施与保障'], status='12篇公开意见（含实施意见、工作意见、指导意见），以北京地区为主', observations=[
  '12篇正文均能看到“一、”等分节标题；10篇小标题或章节中出现“工作要求”“组织保障”“保障措施”“实施保障”“组织管理”等组织保障类表述。这说明意见常围绕几个重点问题展开措施，而不是只给原则性表态。',
  '由公开征求意见/政策指导类内容可见，开头可用“为…，结合…实际，现提出如下意见/实施意见”，主体可按“总体要求—重点任务/主要措施—组织实施或保障”展开；具体层级和标题按内容需要定，不要求照搬。',
  '可摘的典型措施标题见 DOC0011“一、总体要求”“十、实施保障”、DOC0089“二、招生计划编制和招生政策”“六、组织管理”；标题用“全面加强/有序实施/完善/强化/提升”等短语概括动作，不能把这种形式当作必用模板。'
 ], caution='12篇中9篇为北京教育入学或相关领域意见，主题集中。只可指导相关语境，不外推为所有意见的固定结构；意见与通知、决定的文种边界仍按行文目的判断。'),
 dict(card='决定—直接作出决策、奖惩或调整事项', types=['决定'], functions=['作出决策/部署','表彰或授予','修改、废止事项'], status='13篇：市委、人大、政府等公开决定', observations=[
  '13篇中有9篇能直接观察到“决定如下：/决定：”等明确引出决定的语句（其余决定采用不写该引出语的直接表述），如 DOC0045“对…事项作出如下决定：”、DOC0183“对…有关事项决定如下：”。不能因为没有“决定如下”就判非决定。',
  '结构取决于事项：重大决策或权限调整常逐条列决定事项；表彰决定写清评选依据、奖励等次和对象，如 DOC0034、DOC0198；修改或废止决定用“将…修改为…”“…同时废止”等准确对应原条款。',
  '如以政府令公布的决定，应区分令的公布主体、签署和发布形式与决定正文；统计中“命令（令）”单独计数，不重复算成“决定”。'
 ], caution='13篇中有多种决定子类，样本相对有限。不能把“决定如下”句式、标题和最终表彰语机械套给所有决定。'),
]
# Coverage for “意见” types values include generic labels, better use actual doc_type keys rather than descriptive types.
for c in cards:
    c['not_rule']='这是公开样本中的用法观察，不是判定『正确/错误』的标准答案；先核对用户文种、行文关系与语义，再决定是否参考。'
    t=c.get('types',[]); c['types_note']='语料文种标签'; c['actual_doc_types']=[x for x in ['通知','通告','公告','请示','报告','批复','函','通报','议案','决议','命令（令）','公报','纪要','意见','决定'] if x in t or x in c.get('card','')]
# Fix 意见 actual _doc_type; only '意见' is fixed type, not subtypes as separate.
for c in cards:
    if c['card'].startswith('意见'): c['actual_doc_types']=['意见']; c['types']=['意见']
# exact counts embedded: phrase stats from corpus.
phrases=['特此通知','特此通告','特此公告','特此致函','特此请示','妥否，请批示','当否，盼复','现批复如下','以上议案，请予审议','现予公布','现纪要如下','会议还研究了其他事项','请结合实际认真贯彻落实','请遵照执行','请认真贯彻执行','请认真贯彻落实']
st={}
for p in phrases:
    ds=[x for x in rows if p in x['body']]; st[p]={'documents':len(ds),'by_type':dict(collections.Counter(x['doc_type'] for x in ds)),'examples':[x['doc_id'] for x in ds[:5]]}
# values observed for cards; include exact selected
(r/'analysis'/'style_cards.json').write_text(json.dumps({'cards':cards,'term_frequencies':doc['phrase_stats'],'closing_frequencies':st,'scope':'描述本库事实用法，不定义规范；每张卡只有在该类型/功能匹配时参考','compiled_at':'2026-12-17'},ensure_ascii=False,indent=2),encoding='utf-8')
# Markdown: one card per section plus total by type.
out=['# 公文语言用法卡（公开语料观察版）','','> 证据性质：以下内容是对本库真实公文的观察，不是法条、不是唯一正确写法，也不直接作为错误判定依据。使用时先确认文种、行文关系、具体功能和语境；同类替代说法和本库没出现的写法不等于错误。每张卡的完整计数与文档ID见同目录 `style_cards.json` 和 `patterns.json`。','']
for i,c in enumerate(cards,1):
    out += [f'## {i}. {c["card"]}', f'**文种范围**：{"、".join(c["types"])}；**语料篇数**：{"；".join(str(x["documents"])+" 篇" for x in c.get("type_samples",[])[:1]) if c.get("type_samples") else "见正文"}。',''] if False else []
# use f strings lines carefully
out=['# 公文语言用法卡（公开语料观察版）','','> 证据性质：以下内容是对本库真实公文的观察，不是法条、不是唯一正确写法，也不直接作为错误判定依据。先确认文种、行文关系与具体功能，再参考。同类替代说法以及本库未出现的写法，不等于错误。完整计数、文档ID和判断边界见 `style_cards.json`、`patterns.json`；原文在 `../docs/DOCxxxx.txt`。','']
for i,c in enumerate(cards,1):
    out.append('## '+str(i)+'. '+c['card']); out.append(''); out.append('**语料范围**：'+c['status']+'。'); out.append('')
    for ob in c['observations']: out.append('- '+ob)
    out.append(''); out.append('**不要这样外推**：'+c['caution']); out.append(''); out.append('**使用边界**：'+c['observations'][0][:0]+'这是公开样本中的用法观察，不是判定『正确/错误』的标准答案；先核对用户文种、行文关系与语义，再决定是否参考。'); out.append('')
(r/'analysis'/'usage-cards.md').write_text('\n'.join(out)+'\n',encoding='utf-8')
print('cards',len(cards),'md chars',sum(len(x) for x in out))

