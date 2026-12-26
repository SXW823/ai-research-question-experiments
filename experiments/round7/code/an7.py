"""Frozen analysis for round 7 (written before any answer was graded). python an7.py. Item = unit, 3 answers averaged, paired sign-flip (two-sided), bootstrap 95% CI, Holm over the 3 main tests."""
import json,os,numpy as np
G='../../round7/grading/'; KP=json.load(open('../bank/key_parts.json')); I=sorted(KP); EX=set(os.environ.get('EXCLUDE','').split(',')); I=[i for i in I if i not in EX]; KA,KB=json.load(open('key7A.json')),json.load(open('key7B.json'))
def load(d,g):
    r={}
    for p in(1,2,3,4): r.update(json.load(open(G+f'{d}/grades_{g}_part{p}.json')))
    return r
def valA(v,q):  # full record for one list / statement
    if q['cond']=='M_abs': return dict(main=bool(v['right']))
    n=len(KP[q['id']]); s={int(x) for x in v['parts'] if 1<=int(x)<=n}; return dict(main=len(s)==n or bool(v['feasible']),cov=len(s)/n,allkey=len(s)==n,feas=bool(v['feasible']))
def valB(v,q): return dict(main=bool(v['pass']),other=bool(v['pass'] and v.get('other')))
S={}
for w,d,K,val in(('A','lists',KA,valA),('B','solutions',KB,valB)):
    if not os.path.exists(G+f'{d}/grades_2_part4.json'): print('no grades',d); continue
    g=[load(d,1),load(d,2)]; assert set(g[0])==set(g[1])==set(K),d; v=[{a:val(x[a],K[a]) for a in K} for x in g]
    D=[a for a in K if v[0][a]['main']!=v[1][a]['main']]; ap=G+f'{d}/adjudication.json'; adj=json.load(open(ap)) if os.path.exists(ap) else {}
    print(d,'claude agree',round(1-len(D)/len(K),4),'disputed',len(D),'unresolved',len([a for a in D if a not in adj])); json.dump(D,open(f'disputed7{w}.json','w'))
    c={}
    for a in K:
        if a in D and a in adj: c[a]=val(adj[a],K[a])
        else: c[a]={m:(np.mean([v[0][a][m],v[1][a][m]]) if m!='main' else (v[0][a]['main'] if a not in D else False)) for m in v[0][a]}
    S.setdefault('claude',{})[w]=c; p=G+f'{d}/neon_all.json'
    if os.path.exists(p):
        n={}; amb=[]
        for x in json.load(open(p)): n.update(x['grades']); amb+= [x['f']] if x.get('ambiguous') else []
        assert set(n)==set(K); n={a:val(n[a],K[a]) for a in K}; S.setdefault('neon',{})[w]=n
        x=np.array([bool(c[a]['main']) for a in K]); y=np.array([n[a]['main'] for a in K]); po=(x==y).mean(); pe=x.mean()*y.mean()+(1-x.mean())*(1-y.mean()); print('  claude-neon agree',round(po,3),'kappa',round((po-pe)/(1-pe),2),'C+N-',(x&~y).sum(),'C-N+',(~x&y).sum(),'ambiguous',amb)
def cell(s,w,cond,m='main'):
    K={'A':KA,'B':KB}[w]; T={}
    for a,q in K.items():
        if q['cond']==cond: T.setdefault(q['id'],[]).append(float(s[w][a][m]))
    return np.array([np.mean(T[i]) for i in I])
def test(x):
    rng=np.random.default_rng(0); s=rng.choice(np.array([-1,1],np.int8),(100000,len(x))).astype(np.float32); z=x[rng.integers(0,len(x),(20000,len(x)))].mean(1)
    return x.mean(),np.quantile(z,.025),np.quantile(z,.975),((np.abs(s@x.astype(np.float32)/len(x))>=abs(x.mean())-1e-6).sum()+1)/100001
MAIN=[('A','L_src','L_none'),('A','L_abs','L_ana'),('B','self_src','source')]
OTHER=[('A','L_abs','L_src'),('A','L_ana','L_src'),('B','self_abs','source'),('B','self_abs','self_src'),('B','key','self_src'),('B','key','source')]
strong={}
for t,s in S.items():
    print('\n==',t)
    if 'A' in s:
        print('statement right',round(100*cell(s,'A','M_abs').mean(),1))
        for c in('L_none','L_src','L_abs','L_ana'): print(' ',c,{m:round(100*cell(s,'A',c,m).mean(),1) for m in('main','allkey','cov','feas')})
    if 'B' in s:
        for c in('source','self_src','self_abs','key'): print(' ',c,{m:round(100*cell(s,'B',c,m).mean(),1) for m in('main','other')})
    r=[(q,test(cell(s,q[0],q[1])-cell(s,q[0],q[2]))) for q in MAIN if q[0] in s]; o=sorted(range(len(r)),key=lambda i:r[i][1][3]); h=0; hp={}
    for j,i in enumerate(o): h=max(h,min(1,r[i][1][3]*(3-j))); hp[i]=h
    for i,(q,x) in enumerate(r): strong.setdefault(q[1]+'-'+q[2],[]).append(bool(x[0]>=.1 and hp[i]<.05)); print(f'  MAIN {q[1]}-{q[2]}: {100*x[0]:+.1f} [{100*x[1]:+.1f},{100*x[2]:+.1f}] p={x[3]:.5f} holm={hp[i]:.5f}')
    for q in OTHER:
        if q[0] in s: x=test(cell(s,q[0],q[1])-cell(s,q[0],q[2])); print(f'  {q[1]}-{q[2]}: {100*x[0]:+.1f} [{100*x[1]:+.1f},{100*x[2]:+.1f}] p={x[3]:.5f}')
    for q in MAIN[:2]+OTHER[:1]:
        if 'A' in s:
            for m in('cov','feas'): x=test(cell(s,'A',q[1],m)-cell(s,'A',q[2],m)); print(f'    {m} {q[1]}-{q[2]}: {100*x[0]:+.1f} [{100*x[1]:+.1f},{100*x[2]:+.1f}] p={x[3]:.5f}')
    if 'A' in s and 'B' in s:   # chain, same sample index k: statement -> list -> solution
        a={(q['id'],q['cond'],q['k']):float(s['A'][x]['main']) for x,q in KA.items()}; b={(q['id'],q['cond'],q['k']):float(s['B'][x]['main']) for x,q in KB.items()}
        def cond(f,g): 
            for v in(1,0): z=[g(i,k) for i in I for k in range(3) if f(i,k)==v]; print('     given',v,'n',len(z),round(100*np.mean(z),1) if z else None)
        print('  statement right -> list valid'); cond(lambda i,k:a[i,'M_abs',k],lambda i,k:a[i,'L_abs',k])
        for l,m in(('L_src','self_src'),('L_abs','self_abs')): print(f'  {l} valid -> {m} passes'); cond(lambda i,k:a[i,l,k],lambda i,k:b[i,m,k])
print('\nstrong evidence (both raters):',{k:v for k,v in strong.items()})
if os.path.exists('c7.jsonl'):
    C=[json.loads(l) for l in open('c7.jsonl')]
    for c in('src','prob','opt'):
        for kind in('4way','pair'):
            z={}
            for r in C:
                if r['key'][1]==c and r['key'][2].startswith(kind): z.setdefault(r['key'][0],[]).append(r['pick']==r['gold'])
            if z: x=np.array([np.mean(v) for v in z.values()]); b=x[np.random.default_rng(0).integers(0,len(x),(20000,len(x)))].mean(1); print('choice',c,kind,len(x),f'{100*x.mean():.1f} [{100*np.quantile(b,.025):.1f},{100*np.quantile(b,.975):.1f}]')
