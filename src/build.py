import re,json,collections
L={}
for j in ['isl','hg','ar','fr','ma']:
    out=[]
    for ln in open(j+'.txt',encoding='utf8'):
        ln=ln.strip()
        if not ln: continue
        k,v=ln[0],ln[1:].strip()
        if k=='#': out.append(dict(t=v,g='',s='',p=[],q=[]))
        elif k=='@': out[-1]['g']=v
        elif k=='=': out[-1]['s']=v
        elif k=='-': a,b=v.split(': ',1); out[-1]['p'].append([a,b])
        elif k=='?':
            q=[x.strip() for x in v.split(' | ')]; assert len(q) in(4,5) and len(set(q[1:4]))==3,(j,v); out[-1]['q'].append(q)
        else: raise Exception(ln)
    assert all(l['s'] and len(l['q'])>=3 for l in out); L[j]=out
X=json.load(open('exams.json'))
import glob,os
assert sum(e[3]+e[4] for v in X.values() for e in v)==len(glob.glob('../pdf/*.pdf'))
h=open('tpl.html',encoding='utf8').read()
for k,v in(('L',L),('X',X)): h=h.replace('/*%s*/'%k,json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),1)
w=h.replace('/*WEB*/false','true');i=w.index('<div id="app"')
page='<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icons/192.png">\n<link rel="apple-touch-icon" href="icons/180.png">\n<meta name="theme-color" content="#075e6d">\n<style>body{margin:0}[hidden]{display:none!important}</style>\n'+w[:i]+'</head>\n<body>\n'+w[i:]+'\n</body>\n</html>\n'
open('/home/claude/app/jihawi.html','w',encoding='utf8').write(h) if os.path.isdir('/home/claude/app') else None
open('../index.html','w',encoding='utf8').write(page)
