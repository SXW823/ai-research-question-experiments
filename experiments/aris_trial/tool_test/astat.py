import json,numpy as np
from scipy.stats import spearmanr as S
O,Nw=[np.array(json.load(open(p))) for p in('../pilot/main_res.json','a.json')]
Z=lambda M,k:(np.c_[np.log(M[:,8]),M[:,9]]-k[0])/k[1]
X=np.c_[np.log(O[:,8]),O[:,9]];k=(X.mean(0),X.std(0));w=np.linalg.lstsq(np.c_[Z(O,k),np.ones(len(O))],O[:,6],rcond=None)[0]
s=Z(Nw,k)@w[:2];v=Nw[:,6];e=Nw[:,7];f=lambda I:S(s[I],v[I])[0]-abs(S(e[I],v[I])[0]);r=np.random.default_rng(0);A=np.arange(len(v))
print('A 合用',round(S(s,v)[0],3),'含噪误差',round(abs(S(e,v)[0]),3),'差',round(f(A),3),np.quantile([f(r.choice(A,len(A))) for _ in range(2000)],[.025,.975]).round(3))
