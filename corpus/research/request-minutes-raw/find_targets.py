import sys, json, re
sys.path.insert(0, 'corpus/research/request-minutes-raw')
from cnsearch import so360
from fetch_page import fetch

q = sys.argv[1]
d = so360(q, 1)
for i, r in enumerate(d[:8]):
    final, status, text, ctype = fetch(r['url'])
    m = re.search(r'window\.location\.replace\("([^"]+)"\)', text)
    print(i, '|', r['title'])
    print('   ', m.group(1) if m else r['url'])
