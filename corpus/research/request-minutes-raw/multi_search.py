import sys, json
sys.path.insert(0, 'corpus/research/request-minutes-raw')
from cnsearch import so360, baidu

queries = sys.argv[1:]
for q in queries:
    try:
        d = so360(q, 1)
    except Exception as e:
        print('ERR', q, repr(e)); continue
    print('Q:', q)
    for i, r in enumerate(d[:10]):
        print(' ', i, r['title'], '|', r['text'][:140].replace('\n', ' '))
