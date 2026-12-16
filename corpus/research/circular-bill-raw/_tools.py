# -*- coding: utf-8 -*-
import urllib.request, urllib.parse, sys, os, json, re
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
def get(url, ref=None, timeout=25):
    h={'User-Agent':UA,'Accept-Language':'zh-CN,zh;q=0.9'}
    if ref: h['Referer']=ref
    req=urllib.request.Request(url,headers=h)
    r=urllib.request.urlopen(req,timeout=timeout); b=r.read()
    cs=r.headers.get_content_charset()
    if not cs:
        m=re.search(rb'charset=["\']?([A-Za-z0-9_-]+)', b[:3000]); cs=m.group(1).decode('ascii','ignore') if m else 'utf-8'
    try: d=b.decode(cs,'ignore')
    except Exception: d=b.decode('utf-8','ignore')
    return r.status, d

def api(q, t='zhengcelibrary_gw', n=20, p=1, field='title'):
    u='https://sousuo.www.gov.cn/search-gov/data?t='+t+'&q='+urllib.parse.quote(q)+'&sort=pubtime&sortType=1&searchfield='+field+'&p='+str(p)+'&n='+str(n)
    st,d=get(u,'https://sousuo.www.gov.cn/')
    try: j=json.loads(d)
    except Exception: return {'raw':d[:500]}
    return j

def brief(j, limit=20):
    out=[]
    sv=j.get('searchVO') or {}
    out.append('totalCount=%s'%sv.get('totalCount'))
    for it in (sv.get('listVO') or [])[:limit]:
        out.append('%s | %s | %s | %s | %s' % (it.get('pubtimeStr'), it.get('pcode'), re.sub(r'<[^>]+>','',it.get('title','')), it.get('puborg'), it.get('url')))
    return '\n'.join(out)

if __name__=='__main__':
    args=sys.argv[1:]
    if args[0]=='api':
        q=args[1]; t=args[2] if len(args)>2 else 'zhengcelibrary_gw'
        j=api(q,t,n=int(args[3]) if len(args)>3 else 20)
        print(brief(j))
        if len(args)>4: print(json.dumps(j,ensure_ascii=False)[:int(args[4])])
    elif args[0]=='get':
        st,d=get(args[1]); open(args[2],'w',encoding='utf-8').write(d); print(st,len(d))