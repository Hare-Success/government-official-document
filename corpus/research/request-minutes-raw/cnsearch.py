import sys, urllib.request, urllib.parse, re, html, json, time

def fetch(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    })
    return urllib.request.urlopen(req, timeout=35)

def baidu(q, pn=0):
    url = 'https://www.baidu.com/s?wd=' + urllib.parse.quote(q) + '&pn=%d&rn=20' % pn
    r = fetch(url)
    raw = r.read()
    h = raw.decode('utf-8', 'ignore')
    out = []
    # result blocks
    for m in re.finditer(r'<div[^>]*class="result[^"]*"[^>]*>(.*?)(?=<div[^>]*class="result|<div id="page)', h, flags=re.S):
        b = m.group(1)
        a = re.search(r'<h3[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S)
        if not a:
            continue
        link = html.unescape(a.group(1))
        title = html.unescape(re.sub(r'<[^>]+>', '', a.group(2)))
        txt = re.sub(r'<[^>]+>', ' ', b)
        txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
        out.append({'title': title.strip(), 'url': link, 'text': txt[:400]})
    return out

def so360(q, pn=1):
    url = 'https://www.so.com/s?q=' + urllib.parse.quote(q) + '&pn=%d' % pn
    r = fetch(url)
    h = r.read().decode('utf-8', 'ignore')
    out = []
    for m in re.finditer(r'<li class="res-list[^"]*"[^>]*>(.*?)</li>', h, flags=re.S):
        b = m.group(1)
        a = re.search(r'<h3[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S)
        if not a:
            continue
        link = html.unescape(a.group(1))
        title = html.unescape(re.sub(r'<[^>]+>', '', a.group(2)))
        txt = re.sub(r'<[^>]+>', ' ', b)
        txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
        out.append({'title': title.strip(), 'url': link, 'text': txt[:400]})
    return out

if __name__ == '__main__':
    eng = sys.argv[1]
    q = sys.argv[2]
    pn = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    res = baidu(q, pn) if eng == 'baidu' else so360(q, pn)
    print(json.dumps({'engine': eng, 'q': q, 'results': res}, ensure_ascii=False, indent=1))
