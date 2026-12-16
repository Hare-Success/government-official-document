import sys,re
sys.stdout.reconfigure(encoding='utf-8')
from lxml import html
s=open(r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-article.html",encoding='utf-8').read()
doc=html.fromstring(s)
for el in doc.xpath('//li[contains(text(),"成文日期")]')[:3]:
    print("LI", html.tostring(el,encoding='unicode')[:700])
    print("PARENT TAG/CLASS",el.getparent().tag,el.getparent().get('class'))
print("xpath parent", [(x.tag,x.get('class'),(x.get('id'))) for x in doc.xpath('//li[contains(text(),"成文日期")]/..')[:5]])
m=doc.xpath('//*[@id="mainText"]')[0]
print("children", [(x.tag,x.get('class'),len(x.text_content())) for x in m.iter()][:25])
print("p count",len(m.xpath('.//p')), "sample",[(x.tag, x.text_content().strip()[:80]) for x in m.xpath('.//p')[:5]])
for x in doc.xpath('//*[@id="mainText"]//*[local-name()="p"]')[:3]: print("P:",x.text_content())
