import sys, re, html
from lxml import html as LH

def inspect(path, xpath=None):
    raw = open(path, encoding='utf-8').read()
    doc = LH.fromstring(raw)
    if xpath:
        nodes = doc.xpath(xpath)
        for n in nodes[:3]:
            print('--- NODE', n.tag, '---')
            txt = n.text_content()
            print(re.sub(r'\n\s*\n+', '\n', txt)[:3000])
            print('--- END ---')
    else:
        # print top-level structure hints: all elements with substantial direct text
        for el in doc.iter():
            if not isinstance(el.tag, str):
                continue
            own = (el.text or '').strip()
            if len(own) > 300:
                print(el.tag, el.get('class'), el.get('id'), len(own), own[:80])

if __name__ == '__main__':
    inspect(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
