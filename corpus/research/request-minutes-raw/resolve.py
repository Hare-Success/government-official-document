import sys, urllib.request, urllib.parse, re, html, json, ssl

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'

def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers={
        'User-Agent': UA,
        'Accept-Language': 'zh-CN,zh;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    })
    return urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context())

def resolve(url):
    """Follow redirects to final URL."""
    try:
        r = fetch(url, timeout=25)
        final = r.geturl()
        r.read(5000)
        return final
    except Exception as e:
        return 'ERR:' + repr(e)

if __name__ == '__main__':
    for u in sys.argv[1:]:
        print(u[:100], '=>', resolve(u))
