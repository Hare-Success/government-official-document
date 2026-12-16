import sys,re
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
r=r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-site6.html"
raw=open(r,'rb').read(); print(len(raw),raw[:250]); t=raw.decode('utf-8','replace'); print(t[:1400]);
