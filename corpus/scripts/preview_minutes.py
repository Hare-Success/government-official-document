import sys,json
sys.stdout.reconfigure(encoding='utf-8')
p=r'D:\SkillProjects\government-official-document-skill\corpus\research\request-minutes.json'
a=json.load(open(p,encoding='utf-8'))
for d in a['documents']:
    if d['type']=='纪要':
        print('\n##',d['title'], d['date'],d['issuer']); print(d['text'][:560].replace('\n',' / ')); print('...TAIL:',d['text'][-240:].replace('\n',' / '))
        if d['type']=='纪要' and d['year']==2026: print('CAV',d['caveats'][:550])
