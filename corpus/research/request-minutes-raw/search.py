import sys, urllib.request, urllib.parse, re, html, json, time

def search(q, first=1, count=20):
    url = 'https://www.bing.com/search?q=' + urllib.parse.quote(q) + '&first=%d&count=%d&setlang=zh-hans&cc=cn' % (first, count)
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36',
        'Accept-Language': 'zh-CN,zh;q=0.9',
    })
    r = urllib.request.urlopen(req, timeout=30)
    h = r.read().decode('utf-8', 'ignore')
    blocks = re.findall(r'<li class="b_algo".*?</li>', h, flags=re.S)
    out = []
    for b in blocks:
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S)
        if not m:
            continue
        link = html.unescape(m.group(1))
        title = html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
        p = re.search(r'<p[^>]*>(.*?)</p>', b, flags=re.S)
        snip = html.unescape(re.sub(r'<[^>]+>', '', p.group(1))) if p else ''
        out.append({'title': title.strip(), 'url': link, 'snippet': snip.strip()})
    return out

if __name__ == '__main__':
    q = sys.argv[1]
    first = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    res = search(q, first)
    print(json.dumps({'q': q, 'results': res}, ensure_ascii=False, indent=1))
