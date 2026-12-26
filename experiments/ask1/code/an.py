"""预先写定的统计。单位=12 个子题。需要 grades_1/2、adjudication、lit_1..4、recheck、raw/ask1n_all.json；研究者 评分在 raw/herman.json（可缺）。"""
import json,sys,itertools
from pathlib import Path
import numpy as np
B=Path(__file__).resolve().parents[1]; J=lambda p:json.loads((B/p).read_text())
key=J('code/key_main.json'); kg=J('code/key_ask1g.json'); a,b=J('grading/main/grades_1.json'),J('grading/main/grades_2.json'); adj=J('grading/adj/adjudication.json')
lit={}; [lit.update(J(f'grading/lit/lit_{p}.json')) for p in range(1,5)]; rec=J('grading/recheck/recheck.json')
neon={}; [neon.update(v['grades']) for v in J('raw/ask1n_all.json').values()]
cl=[J('grading/main/clusters_1.json'),J('grading/main/clusters_2.json')]
I=list(key); G={i:kg[key[i]]['group'] for i in I}; T={i:kg[key[i]]['topic'] for i in I}; ts=sorted(set(T.values()))
nov={i:(rec[i]['novelty'] if i in rec else lit[i]['novelty']) for i in I}
def cons(i): 
    x,y=a[i],b[i]
    z=adj.get(i) or dict(challenge=min(x['challenge'],y['challenge']) if x['challenge']!=y['challenge'] else x['challenge'],hollow=x['hollow'],fact_error=x['fact_error'])
    return dict(test=min(x['test'],y['test']),challenge=z['challenge'],hollow=z['hollow'],fact_error=z['fact_error'])
C={i:cons(i) for i in I}
def usable(g,i): return g[i]['test']>=2 and not g[i]['fact_error'] and not g[i]['hollow'] and nov[i]!='done'
rng=np.random.default_rng(20261225); S=np.array(list(itertools.product([-1,1],repeat=12)))
def test(d):
    d=np.array(d,float); p=np.mean(np.abs((S*d).mean(1))>=abs(d.mean())-1e-12); bt=d[rng.integers(0,12,(20000,12))].mean(1)
    return f"{100*d.mean():+.1f} [{100*np.quantile(bt,.025):.1f}, {100*np.quantile(bt,.975):.1f}] p={p:.3f}"
def rate(f,gs,t): x=[f(i) for i in I if T[i]==t and G[i] in gs]; return np.mean(x)
def cmp(f,A,Bb): return test([rate(f,A,t)-rate(f,Bb,t) for t in ts])
def distinct(us,c,gs,t): L=[i for i in I if T[i]==t and G[i] in gs]; return len({c[i] for i in L if us(i)})/len(L)
CT={'材料 35-12':((3,5),(1,2)),'质疑指令 25-13':((2,5),(1,3)),'5-2':((5,),(2,)),'4-3':((4,),(3,)),'3-1':((3,),(1,))}
def show(n,f):
    print(n,{g:round(100*np.mean([f(i) for i in I if G[i]==g]),1) for g in range(1,6)}); [print('   ',k,cmp(f,*v)) for k,v in CT.items()]
for nm,g in(('Claude',C),('Neon',neon)):
    print('=====',nm); us=lambda i,g=g:usable(g,i)
    show('可用',us); show('有效挑战(主)',lambda i:us(i) and g[i]['challenge']==3 and lit[i]['premise_real'] is True)
    show('有效挑战(不要求两篇出处)',lambda i:us(i) and g[i]['challenge']==3); show('challenge>=1',lambda i:g[i]['challenge']>=1); show('空泛',lambda i:g[i]['hollow'])
    for j,c in enumerate(cl):
        print(f'不重复可用占比 归类{j+1}',{x:round(100*len({c[i] for i in I if G[i]==x and us(i)})/48,1) for x in range(1,6)}); 
        for k,(A,Bb) in CT.items(): print('   ',k,test([distinct(us,c,A,t)-distinct(us,c,Bb,t) for t in ts]))
print('新颖性',{g:{n:sum(nov[i]==n for i in I if G[i]==g) for n in('done','partial','none')} for g in range(1,6)}); show('未查到相近',lambda i:nov[i]=='none')
print('前提属实(有前提者)',{g:[sum(lit[i]['premise_real'] is v for i in I if G[i]==g) for v in(True,False,None)] for g in range(1,6)})
p=B/'raw/herman.json'
if p.exists():
    h=J('raw/herman.json'); v={i:x['value'] for i,x in h.items() if x.get('value') is not None}
    for g in range(1,6):
        L=[i for i in h if G[i]==g]; print('研究者',g,'n',sum(i in v for i in L),'均值',round(np.mean([v[i] for i in L if i in v]),2),{c:sum(bool(h[i].get(c)) for i in L) for c in('want','unthought','seen','skip')},'想做且想不到',sum(bool(h[i].get('want') and h[i].get('unthought')) for i in L))
    for k,(A,Bb) in CT.items():
        d=[np.mean([v[i] for i in v if T[i]==t and G[i] in A])-np.mean([v[i] for i in v if T[i]==t and G[i] in Bb]) for t in ts if any(T[i]==t and G[i] in A for i in v) and any(T[i]==t and G[i] in Bb for i in v)]
        print('   价值差',k,round(np.mean(d),2),'子题数',len(d))
