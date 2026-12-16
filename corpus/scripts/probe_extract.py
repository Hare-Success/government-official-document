import lxml.html, re, sys
p = r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-article.html"
doc=lxml.html.parse(p).getroot()
print("TITLE", doc.xpath('string(//title)')[:200])
print("h1", [x.text_content().strip()[:200] for x in doc.xpath('//h1')][:5])
for cls in ['mainText','trs_editor_view','article','detail','xxgk','xxgk_table','fwzh','title','font']:
    xs=doc.xpath('//*[contains(@class, "%s")]' % cls)
    print(cls, len(xs), [x.tag for x in xs[:5]])
for t in ['h1','h2','h3','meta']:
    for el in doc.xpath('//'+t)[:12]:
        attrs=dict(el.attrib)
        if t=='meta' and not any(k in str(attrs).lower() for k in ['title','date','source','keyword','desc']): continue
        print(t, attrs, (el.text_content().strip()[:180] if t!='meta' else ''))
mt=doc.xpath('//*[@id="mainText"]')
print("main text length: ", len(mt), "chars:", len(mt[0].text_content()) if mt else 0)
print("main head", (mt[0].text_content()[:900] if mt else ''))
print("main tail", (mt[0].text_content()[-700:] if mt else ''))
for el in doc.xpath('//*[contains(text(),"发文机关") or contains(text(),"成文日期") or contains(text(),"发文字号")]')[:8]:
    par=el.getparent()
    print("meta-ish:", re.sub(r'\s+',' ', par.text_content())[:250])
print("attachments", [(a.get('href'),a.text_content()[:80]) for a in doc.xpath('//a[@href]') if any(s in a.get('href','') for s in ['.pdf','.doc','.docx','.wps','.xls'])][:10])
