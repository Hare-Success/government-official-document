import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
for fn in ['gazette_orders_selected.json','npc_selected.json']:
    rows=json.load(open(r'D:\SkillProjects\government-official-document-skill\corpus\\'+fn,encoding='utf-8'))
    print('FILE',fn,len(rows))
    for x in rows[:3]:
        print(json.dumps({k:v for k,v in x.items() if k!='body'},ensure_ascii=False)[:650]); print('BODY',x['body'][:400].replace('\n',' / '),'...END',x['body'][-200:].replace('\n',' / '))
