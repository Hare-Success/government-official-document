import sys,json,re
sys.stdout.reconfigure(encoding='utf-8')
p=r'D:\SkillProjects\government-official-document-skill\corpus\scripts\annotate_and_distill.py'
t=open(p,encoding='utf-8').read()
print('pattern keys in source (counts of Chinese punctuation)', [x for x in ['近日印发通知开头','通知印发模板'] if x in t])
