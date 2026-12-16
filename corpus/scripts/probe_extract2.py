import sys, re
sys.stdout.reconfigure(encoding="utf-8")
import lxml.html
p = r"D:\SkillProjects\government-official-document-skill\corpus\scripts\probe-article.html"
raw=open(p,'rb').read().decode('utf-8')
doc=lxml.html.fromstring(raw)
def txt(x):
    x=x.replace('\u3000',' ').replace('\xa0',' ')
    ls=[re.sub(r'[ \t]+',' ',l).strip() for l in x.splitlines()]
    return '\n'.join(l for l in ls if l)
print("TITLE", [x.get('content') for x in doc.xpath('//meta[@name="ArticleTitle"]')])
print("DATE", [x.get('content') for x in doc.xpath('//meta[@name="PubDate"]')])
m=doc.xpath('//*[@id="mainText"]')[0]
print("MAIN", len(txt(m.text_content())))
print(txt(m.text_content())[:500])
print("...",txt(m.text_content())[-250:])
print("INFO:")
for el in doc.xpath('//*[contains(text(),"发文机关") or contains(text(),"成文日期") or contains(text(),"发文字号") or contains(text(),"有效性") or contains(text(),"文件来源")]')[:1]:
    print(re.sub(r'\s+',' ',el.getparent().text_content())[:900])
try:
    import requests; print("requests", requests.__version__)
except Exception as e: print("no requests",e)
print("attrs_title", [ (d.attrib.get('class'), txt(d.text_content())[:80]) for d in doc.xpath('//h1|//div[contains(@class,"title")]')[:8]])
