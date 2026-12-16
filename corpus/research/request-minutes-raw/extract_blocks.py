import sys, os, re, json, html
from lxml import html as LH

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)))

def norm(s):
    s = s.replace('\u3000', ' ').replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    return s.strip()

def block_text(path, xpath):
    raw = open(path, encoding='utf-8').read()
    doc = LH.fromstring(raw)
    nodes = doc.xpath(xpath)
    if not nodes:
        raise SystemExit('NO NODE: ' + xpath)
    el = nodes[0]
    # gather block-level text preserving paragraphs
    parts = []
    for p in el.xpath('.//p | .//div[not(.//p) and not(.//div)] | .//li | .//tr | .//h1 | .//h2 | .//h3'):
        t = norm(p.text_content())
        if t:
            parts.append(t)
    # de-dup nested block collection: if parts contains the full block text once, keep p-level from container
    return parts

if __name__ == '__main__':
    print(json.dumps(block_text(sys.argv[1], sys.argv[2]), ensure_ascii=False, indent=1))
