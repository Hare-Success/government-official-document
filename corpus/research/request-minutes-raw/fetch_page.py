import sys, urllib.request, re, html, json, ssl, hashlib, os, time

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
RAW = os.path.dirname(os.path.abspath(__file__))

def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers={
        'User-Agent': UA,
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Referer': 'https://www.baidu.com/',
    })
    r = urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context())
    raw = r.read()
    ctype = r.headers.get('Content-Type', '')
    enc = 'utf-8'
    m = re.search(r'charset=([\w-]+)', ctype, re.I)
    if m:
        enc = m.group(1)
    else:
        m = re.search(rb'<meta[^>]+charset=["\']?([\w-]+)', raw[:4000], re.I)
        if m:
            enc = m.group(1).decode('ascii', 'ignore')
    try:
        text = raw.decode(enc, 'ignore')
    except LookupError:
        text = raw.decode('utf-8', 'ignore')
    return r.geturl(), getattr(r, 'status', 200), text, ctype

def scrub(h):
    """Extract readable main content text from HTML."""
    h = re.sub(r'(?is)<(script|style|noscript|svg|head)[^>]*>.*?</\1>', '\n', h)
    h = re.sub(r'(?i)<br\s*/?>', '\n', h)
    h = re.sub(r'(?i)</(p|div|li|tr|h[1-6]|td|section|article)>', '\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    h = html.unescape(h)
    h = h.replace('\u3000', ' ').replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', l).strip() for l in h.split('\n')]
    return '\n'.join([l for l in lines if l])

if __name__ == '__main__':
    url = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else hashlib.md5(url.encode()).hexdigest()[:8]
    final, status, text, ctype = fetch(url)
    p = os.path.join(RAW, name + '.html')
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('URL:', final, 'STATUS:', status, 'CTYPE:', ctype, 'LEN:', len(text), 'SAVED:', p)
    print('TITLE:', re.findall(r'(?is)<title[^>]*>(.*?)</title>', text)[:1])
    t = scrub(text)
    print('---TEXT---')
    print(t[:6000])
    print('---END---')
