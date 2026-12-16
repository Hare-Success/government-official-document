import re, collections, json, sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-beijing.html"
t=open(p, encoding="utf-8").read()
items=re.findall(r'<li><i class="flag">([^<]+)</i><a href="([^"]+)"[^>]+title="([^"]+)"[^>]*>.*?</a><span>([^<]+)</span></li>', t)
print("items",len(items),"unique_urls",len(set(x[1] for x in items)),"flags",collections.Counter(x[0] for x in items))
kinds=collections.Counter()
for _,u,title,date in items:
    m=re.search(r'(决议|决定|命令（令）|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要)(?:（.*?）)?$', title)
    kinds[m.group(1) if m else 'NONE']+=1
print("suffix", kinds)
for k in ['决定','通告','公告','意见','报告','批复','函','请示','议案','纪要','决议']:
    print("==",k)
    for _,u,title,date in items:
        if re.search(k+r'$', title) and not any(x in title for x in ['目录','标准']): print(date, title[:100],u)
print("excluding", sum(1 for _,u,title,date in items if any(w in title for w in ['目录','标准公告','地方标准','政策解读','解读','意见征集','征求意见'])))
print("2026 plain notices not directory", sum(1 for _,u,title,date in items if date.startswith('2026') and title.endswith('通知') and not any(w in title for w in ['目录','标准'])))
