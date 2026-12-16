import sys, re
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-searchjs.js"
t = open(p, encoding="utf-8").read()
for pat in [r"url\s*:", r"\.post\(", r"\.getJSON\(", r"ajax\(\{", r"baseUrl", r"searchUrl", r"api/", r"irs-c", r"search\.gov"]:
    for m in list(re.finditer(pat, t))[-5:]:
        print("==", pat, "@", m.start(), "==")
        print(re.sub(r"\s+", " ", t[max(0,m.start()-160):m.start()+280]))
