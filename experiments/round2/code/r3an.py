import json,numpy as np
G='../../round2/grading/'
def fin(n):
    k=json.load(open(f'key_{n}.json'));d=G+n+'/';g=[json.load(open(d+f'grades_{i}.json')) for i in(1,2)];adj=json.load(open(d+'adjudication.json'))
    D=[a for a in k if g[0][a]['pass']!=g[1][a]['pass']]; assert all(a in adj for a in D); print(n,'agreement',1-len(D)/len(k),len(D))
    F={(v['id'],v['cond'],v['k']):(g[0][a]['pass'] if a not in D else adj[a]['pass']) for a,v in k.items()}
    M={(v['id'],v['cond'],v['k']):(g[0][a]['mech']+g[1][a]['mech'])/2 for a,v in k.items()}; S=[{(v['id'],v['cond'],v['k']):q[a]['pass'] for a,v in k.items()} for q in g]
    return F,M,S
F2,M2,_=fin('R2');F3,M3,S3=fin('R3'); ids=[o['id'] for o in json.load(open('test_A.json'))]; rng=np.random.default_rng(0)
s2={x:F2[x] for x in F2 if x[1]=='source'}; print('R2 vs R3 re-grade of same source answers: same',np.mean([F3[x]==s2[x] for x in s2]))
v=lambda F,c:np.array([np.mean([F[i,c,k] for k in range(3)]) for i in ids])
m=dict(none=v(F2,'none'),wrong=v(F2,'wrong'),list=v(F3,'list'),source=v(F3,'source'),map=v(F3,'map'),source_R2=v(F2,'source'))
for c in m: print(c,round(100*m[c].mean(),1),'mech',round(100*v(M2 if c in('none','wrong','source_R2') else M3,c.replace('_R2','')).mean(),1))
def st(a,b,A=None):
    x=(A or m)[a]-(A or m)[b]; z=x[rng.integers(0,40,(20000,40))].mean(1); s=rng.choice([-1,1],(100000,40)); p=((np.abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum()+1)/100001
    print(f'{a}-{b}: {100*x.mean():+.1f} [{100*np.quantile(z,.025):+.1f},{100*np.quantile(z,.975):+.1f}] p={p:.4f}')
for a,b in(('list','none'),('list','wrong'),('source','list'),('source','none'),('map','source'),('map','none')): st(a,b)
for q in S3:
    A={c:v(q,c) for c in('list','source','map')}; print({c:round(100*x.mean(),1) for c,x in A.items()}); st('source','list',A); st('map','source',A)
ch={r['id']:r for r in map(json.loads,open('r3_choice.jsonl'))}; mp=json.load(open(G+'map/grades.json')); al=[x for i in ids for x in mp[i]]
print('choice',np.mean([x for i in ids for x in ch[i]['each']]),'items avg',np.mean([ch[i]['avg_right'] for i in ids]),'map roles',np.mean(al),len(al),'all right',np.mean([all(mp[i]) for i in ids]))
full=np.array([all(mp[i]) for i in ids]); print('source pass | map all right',m['source'][full].mean(),full.sum(),'| not',m['source'][~full].mean()); 
cr=np.array([ch[i]['avg_right'] for i in ids]); print('list pass | choice right',m['list'][cr].mean(),cr.sum(),'| wrong',m['list'][~cr].mean() if (~cr).any() else None)
json.dump({i:{**{c:[bool((F2 if c in('none','wrong') else F3)[i,c,k]) for k in range(3)] for c in('none','wrong','list','source','map')},'choice':ch[i]['each'],'roles':mp[i]} for i in ids},open('per_item.json','w'),indent=1)
for i in ids: print(i,*[int(round(3*m[c][ids.index(i)])) for c in('none','wrong','list','source','map')],sum(ch[i]['each']),f'{sum(mp[i])}/{len(mp[i])}')
