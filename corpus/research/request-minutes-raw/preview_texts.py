import sys, os, re
from lxml import html as LH

RAW = os.path.dirname(os.path.abspath(__file__))

def norm(s):
    s = s.replace('\u3000', ' ').replace('\xa0', ' ')
    s = re.sub(r'[ \t\r\n]+', '', s)
    return s.strip()

def extract(fname, xpath, include=None):
    raw = open(os.path.join(RAW, fname), encoding='utf-8').read()
    doc = LH.fromstring(raw)
    nodes = doc.xpath(xpath)
    if not nodes:
        return 'NO NODE ' + xpath
    el = nodes[0]
    out = []
    for p in el.xpath('.//p'):
        t = norm(p.text_content())
        if t:
            out.append(t)
    return '\n'.join(out)

specs = [
 ('shcm_gyang_shangyi.html', '//*[@id="detail-text"]'),
 ('shcm_chenjia_nongji.html', '//*[@id="detail-text"]'),
 ('putuo_2026_chengpian.html', '//*[@id="ivs_content"]'),
 ('putuo_2026_di3.html', '//*[@id="ivs_content"]'),
 ('tumuji_nongji.html', '//*[@id="mainText"]'),
 ('jixi_weifang.html', '//*[@id="zoom"]'),
 ('deqing_72.html', "//div[contains(@class,'Section0')]"),
 ('qingzhen_122.html', '//*[@id="Zoom"]'),
 ('pucheng_12.html', '//*[@id="article"]'),
 ('kdl_7.html', "//div[contains(@class,'trs_editor_view')]"),
 ('taixing_63.html', "//div[contains(@class,'main-txt')]"),
 ('putuo_2025_chengpian.html', '//*[@id="ivs_content"]'),
 ('putuo_2025_di2.html', '//*[@id="ivs_content"]'),
 ('pucheng_2025_21.html', '//*[@id="article"]'),
 ('taixing_2025_51.html', "//div[contains(@class,'main-txt')]"),
]

if __name__ == '__main__':
    for fname, xp in specs:
        t = extract(fname, xp)
        print('=' * 20, fname)
        print(t[:300].replace('\n', ' | '))
        print('...TAIL:', t[-300:].replace('\n', ' | '))
        print('CHARS:', len(t))
