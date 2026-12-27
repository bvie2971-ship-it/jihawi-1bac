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
X={};seen=collections.Counter();cur=None
for ln in open('ex.txt'):
    p=ln.split()
    if len(p)==1: cur=X[p[0]]=[];continue
    tot=collections.Counter(re.match(r'(.\+?)',t).group() for t in p[1:]);n=collections.Counter()
    for t in p[1:]:
        m=re.fullmatch(r'([TOFRBCMDSGLKX])(\+?)(\*?)([0-9a-f]{10})(?:/([0-9a-f]{10}))?',t);assert m,(ln,t)
        r,a,c,u,v=m.groups();key=r+a;n[key]+=1
        for h in(u,v):
            if h: seen[h]+=1
        cur.append([int(p[0]),r,int(bool(a)),int(bool(c or v)),u,v or 0,n[key] if tot[key]>1 else 0])
assert max(seen.values())==1,[h for h in seen if seen[h]>1]
D=[l.split() for l in open('drive.txt')]
for d in D: d[1]=int(d[1]);assert len(d[3])==33,d
for j in X:
    print(j,len(X[j]),'corr',sum(e[3] for e in X[j]),dict(collections.Counter(e[0] for e in X[j])),'lessons',len(L[j]),'q',sum(len(l['q'])for l in L[j]))
h=open('tpl.html',encoding='utf8').read()
for k,v in(('L',L),('X',X),('D',D)): h=h.replace('/*%s*/'%k,json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),1)
i=h.index('<div id="app"')
page='<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<style>body{margin:0}</style>\n'+h[:i]+'</head>\n<body>\n'+h[i:]+'\n</body>\n</html>\n'
open('../index.html','w',encoding='utf8').write(page)
