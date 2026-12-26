import json,re,collections,sys
B='/root/pilot/bank/'
P=[];cur=None
for l in open(B+'passages.txt'):
    l=l.strip()
    if l[0]=='@': cur=l[1:].split('|')
    else: r,t=l.split(': ',1); P.append(dict(domain=cur[0],scene=cur[1],rel=r,text=t))
M=[dict(zip(['rel','lure','text'],l.strip()[1:].split('|'))) for l in open(B+'mislead.txt')]
S=[dict(zip(['rel','domain','text'],l.strip()[1:].split('|'))) for l in open(B+'sources.txt')]
c=collections.Counter((p['domain'],p['scene']) for p in P); assert len(P)==180 and set(c.values())=={6},c
assert len(M)==30 and len(S)==24
ban=re.compile(r'feedback|redundan|hierarch|inhibit|allocat|compet|self-reinforc',re.I)
for p in P+M+S:
    if ban.search(p['text']): print('NAME',p)
import statistics as st
print({r:round(st.mean(len(p['text'].split()) for p in P if p['rel']==r),1) for r in ['NF','PF','RD','HC','CI','RA']})
for n,x in [('passages',P),('mislead',M),('sources',S)]: json.dump(x,open(B+n+'.json','w'),indent=1)
