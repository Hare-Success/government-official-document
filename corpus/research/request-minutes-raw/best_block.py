import sys, re
from lxml import html as LH

def best_block(path):
    raw = open(path, encoding='utf-8').read()
    doc = LH.fromstring(raw)
    # candidates: elements whose own text length is big, or whose direct children p count large
    best = []
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        ps = el.xpath('./p')
        txt = el.text_content()
        n = len(re.sub(r'\s+', '', txt))
        if len(ps) >= 2 and n > 50:
            best.append((n, el.tag, el.get('id'), el.get('class'), len(ps)))
    best.sort(reverse=True)
    for b in best[:6]:
        print(b)

if __name__ == '__main__':
    for f in sys.argv[1:]:
        print('==', f)
        best_block(f)
