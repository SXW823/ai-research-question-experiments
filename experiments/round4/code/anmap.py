"""Exploratory: is a selfmap answer better when its own correspondence is right? Compared within items too."""
import json,os,collections,numpy as np
G='../../round4/'; M=json.load(open(G+'mapcheck/mapgrades.json')); MK=json.load(open('mapkey.json')); K=json.load(open('key4.json'))
g=[{},{}]
for i in(0,1):
    for p in(1,2,3,4): g[i].update(json.load(open(G+f'grading/grades_{i+1}_part{p}.json')))
adj=json.load(open(G+'grading/adjudication.json')); C={a:(g[0][a]['pass'] if g[0][a]['pass']==g[1][a]['pass'] else adj[a]['pass']) for a in K}
F={'claude':C}
if os.path.exists(G+'grading/neon4.json'): F['neon']={a:bool(v) for a,v in json.load(open(G+'grading/neon4.json'))['grades'].items()}
key={(v['id'],v['k']):M[a]['key'] for a,v in MK.items()}; c=collections.Counter(l for v in M.values() for l in v['lines']); t=sum(c.values()); print('lines',{k:f'{v} ({100*v/t:.0f}%)' for k,v in c.items()},'key true',sum(key.values()),'/240','items with any',len({i for (i,k),v in key.items() if v}))
for n,f in F.items():
    A={(v['id'],v['k']):f[a] for a,v in K.items() if v['cond']=='selfmap'}
    a=[A[x] for x in A if key[x]]; b=[A[x] for x in A if not key[x]]; print(n,'key ok',f'{sum(a)}/{len(a)} {100*np.mean(a):.1f}','key not ok',f'{sum(b)}/{len(b)} {100*np.mean(b):.1f}')
    ids=sorted({i for i,_ in A}); mix=[i for i in ids if 0<sum(key[i,k] for k in range(3))<3]; d=[np.mean([A[i,k] for k in range(3) if key[i,k]])-np.mean([A[i,k] for k in range(3) if not key[i,k]]) for i in mix]; print('  within-item, mixed items',len(mix),f'{100*np.mean(d):+.1f}')
    for cond in('source','map','shuffled'):
        m=lambda s:100*np.mean([f[a] for a,v in K.items() if v['cond']==cond and (sum(key[v['id'],k] for k in range(3))>0)==s]); print('  ',cond,'items with >=1 right self-map',round(m(True),1),'none',round(m(False),1))
