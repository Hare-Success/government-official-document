import sys,re
sys.stdout.reconfigure(encoding='utf-8')
t=open(r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-site6.html",encoding='utf-8').read()
for m in re.finditer(r'<script[^>]*src=["\']([^"\']+)', t): print(m.group(1))
print('--- api hints ---')
for m in re.finditer(r'.{0,100}(?:searchAll|/search|api/|fetch\(|axios|搜索结果|没有找到|请输入|keyword|query).{0,100}',t,re.I): print(re.sub(r'\s+',' ',m.group(0))[:250])
print('--- text tail ---'); print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))[-2000:])
