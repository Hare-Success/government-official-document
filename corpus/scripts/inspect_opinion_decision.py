import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
for typ in ['意见','决定']:
    print('\n###',typ)
    for x in [y for y in rows if y['doc_type']==typ]:
        lines=[l.strip() for l in x['body'].splitlines() if l.strip()]
        headings=[l for l in lines if re.match(r'^[一二三四五六七八九十]+[、．.]',l) and len(l)<45][:12]
        opening=' / '.join(lines[:4])[:200]; term=[m.group(0) for m in re.finditer(r'[^。\n]{0,25}(?:决定如下|作出如下决定|现予公布|予以表彰|决定批准|决定：)[^。\n]{0,55}',x['body'])][:3]
        print(x['doc_id'],x['text_chars'],x['title'][:70], '| HEADS:', '，'.join(headings[:8]),'| SPECIAL', ' / '.join(term)[:250])

