import sys, re, json, os
from lxml import html as LH
RAW = 'corpus/research/request-minutes-raw'
files = sys.argv[1:]
for f in files:
    raw = open(os.path.join(RAW, f), encoding='utf-8').read()
    doc = LH.fromstring(raw)
    print('=' * 20, f)
    for m in doc.xpath('//meta[@content]'):
        name = m.get('name') or m.get('property')
        c = (m.get('content') or '').strip()
        if name and c and len(c) < 300:
            print('  META', name, '=', c[:160].replace('\n', ' '))
    t = re.sub(r'\s+', ' ', doc.text_content())
    for kw in ['成文日期', '发布日期', '发布时间', '发文机关', '公开主体', '发布机构', '来源', '索引号', '发文字号', '文号', '有效性', '文 号']:
        for mm in re.finditer(kw, t):
            s = t[max(0, mm.start()-20):mm.start()+60]
            if len(s) < 120:
                print('  HIT', kw, ':', s)
                break
