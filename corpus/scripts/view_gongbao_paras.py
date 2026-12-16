import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
a=json.load(open(r'D:\SkillProjects\government-official-document-skill\corpus\gongbao_selected.json',encoding='utf-8'))[0]
for i,p in enumerate(a['text'].splitlines()): print(i,len(p),p[:140].replace('\n',' '))
