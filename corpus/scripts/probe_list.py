import re, collections
p = r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-beijing.html"
t=open(p, encoding="utf-8").read()
items=re.findall(r'<li><i class="flag">([^<]+)</i><a href="([^"]+)"[^>]+title="([^"]+)"[^>]*>.*?</a><span>([^<]+)</span></li>', t)
print("items", len(items))
print("flags", collections.Counter(x[0] for x in items))
print("dates", collections.Counter(x[3][:4] for x in items).most_common())
print("first5", items[:5]); print("last5", items[-5:])
kinds=collections.Counter()
for _,_,title,_ in items:
    m=re.search(r'(决议|决定|命令（令）|命令\(令\)|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要)(?:等|$)', title)
    kinds[m.group(1) if m else 'NONE']+=1
print("title suffix",kinds)
print("categories in list page:")
for m in re.findall(r'(?:<a[^>]+href="([^"]+)"[^>]*>|<option[^>]+value="([^"]+)"[^>]*>)([^<]{2,30})',t):
    if any(k in m[2] for k in ['规章','其他文件','市政府','规范性','通知','公告']): print(m)
