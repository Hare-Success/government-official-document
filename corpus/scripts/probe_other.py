import sys, re, collections
sys.stdout.reconfigure(encoding='utf-8')
for fn in ['probe-beijing-other.html','probe-other-list.html']:
    t=open(r"D:\SkillProjects\government-official-document-skill\corpus\scripts\\"+fn, encoding='utf-8').read()
    items=re.findall(r'<li><i class="flag">([^<]+)</i><a href="([^"]+)"[^>]+title="([^"]+)"[^>]*>.*?</a><span>([^<]+)</span></li>', t)
    print(fn,len(t),'items',len(items),'dates',collections.Counter(d[:4] for _,_,_,d in items),'first:',items[:2])
    print('TITLE', re.search(r'<title>(.*?)</title>',t).group(1)[:100])
