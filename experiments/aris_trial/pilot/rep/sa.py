import json,numpy as np
from scipy.stats import spearmanr as S,rankdata
R=np.array(json.load(open('rep/a.json')));v,en,ec,g=R[:,6],R[:,7],R[:,8],R[:,9]
f=lambda I:[abs(S(z[I],v[I])[0]) for z in(en,ec,g)]
I=np.arange(len(R));p=f(I);r=np.random.default_rng(0);B=np.array([f(r.choice(I,len(I))) for _ in range(3000)]);D=B[:,2]-B[:,:2].max(1)
print('VPT 分位',np.quantile(v,[.1,.5,.9]).round(2));print('signed',[round(S(z,v)[0],3) for z in(en,ec,g)],'差',round(p[2]-max(p[:2]),3),np.quantile(D,[.025,.975]).round(3))
m=v>.5;print('去掉早早失效的',m.sum(),[round(S(z[m],v[m])[0],3) for z in(en,ec,g)])
q=np.argsort(v)[-15:]
for n,z in(('含噪误差',en),('无噪误差',ec),('放大得分',g)): print(n,'选出最好的30个,平均VPT',v[np.argsort(z)[:15]].mean().round(2),'真前30命中',len(set(np.argsort(z)[:15])&set(q)))
print('真前30平均',v[q].mean().round(2),'全体',v.mean().round(2))
