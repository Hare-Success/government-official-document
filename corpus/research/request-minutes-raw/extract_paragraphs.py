import sys, re, os, json
from lxml import html as LH

RAW = os.path.dirname(os.path.abspath(__file__))

def norm(s):
    s = s.replace('\u3000', ' ').replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\s*\n\s*', '', s)
    return s.strip()

def paragraphs(path, xpath):
    raw = open(path, encoding='utf-8').read()
    doc = LH.fromstring(raw)
    nodes = doc.xpath(xpath)
    if not nodes:
        return None
    el = nodes[0]
    out = []
    for p in el.xpath('.//p'):
        t = norm(p.text_content())
        if t:
            out.append(t)
    if not out:
        # fall back to text lines
        txt = el.text_content()
        for line in txt.split('\n'):
            t = norm(line)
            if t:
                out.append(t)
    return out

if __name__ == '__main__':
    spec = json.load(open(os.path.join(RAW, 'selectors.json'), encoding='utf-8')) if len(sys.argv) == 1 else None
    if spec is None:
        print(json.dumps(paragraphs(sys.argv[1], sys.argv[2]), ensure_ascii=False, indent=1))
