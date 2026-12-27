import json,numpy as np
A=json.load(open('audit.json')); g=lambda k:np.array([o[k] for o in A]); ok=(g('old0')<.05)&(g('fair0')<.05)
print('审查 n',ok.sum(),'/',len(A)); r0=(g('old1')/g('old0'))[ok]; r1=(g('fair1')/g('fair0'))[ok]; r2=(g('oracle')/g('fair0'))[ok]
for n,r in(('旧流程',r0),('公平流程',r1),('公平流程+真实扰动模型',r2)): print(n,'帮倒忙(>1.05) %.3f'%(r>1.05).mean(),'降低>=20%% %.3f'%(r<=.8).mean(),'比值中位 %.3f'%np.median(r))
print('无扰动时的误差中位: 旧 %.2e 公平 %.2e rad'%(np.median(g('nod_old')[ok]),np.median(g('nod_fair')[ok])))
Bw=np.geomspace(3,40,8); X=[o for o in json.load(open('sweep.json'))]; Y=[];P=[];B0=[];B1=[];S=[];tc=[];pc=[];up=down=0
def cross(r):
    for j in range(7):
        if r[j]<=1<r[j+1]: return np.log2(Bw[j])+np.log2(Bw[j+1]/Bw[j])*(1-r[j])/(r[j+1]-r[j])
    return None
used=0;alw=0;hlp=0;rng=[]
for i,o in enumerate(X):
    e0=np.array(o['e0'],float); m=np.isfinite(e0)&(e0<.05); r=np.array(o['e1'])/e0; p=np.array(o['pred'])
    if not m.all():
        r=np.where(m,r,np.nan)
    used+=1; j=np.where(m)[0]; Y+=list(r[j]>1);P+=list(p[j]>1);B0+=[o['B0']>1]*len(j);B1+=[o['B1']>1]*len(j);S+=[i]*len(j)
    c=cross(r); 
    if c is not None: up+=1; tc.append(c); pc.append(cross(p))
    down+=any(r[k]>1>=r[k+1] for k in range(7)); alw+=np.all(r[j]>1); hlp+=np.all(r[j]<=1); rng.append(np.nanmax(r)/np.nanmin(r))
Y,P,B0,B1,S=map(np.array,(Y,P,B0,B1,S)); ba=lambda y,p:(p[y].mean()+(~p[~y]).mean())/2
print('扫描 系统',used,'始终有益 %.3f 始终有害 %.3f 有益转有害 %.3f 有害转有益 %.3f'%(alw*0+hlp/used,alw/used,up/used,down/used),'同一系统内比值最大/最小 中位 %.2f'%np.median(rng))
print('平衡准确率 理论 %.3f B0 %.3f B1 %.3f'%(ba(Y,P),ba(Y,B0),ba(Y,B1))); b=B0 if ba(Y,B0)>ba(Y,B1) else B1
R=np.random.default_rng(1); idx=[np.where(S==i)[0] for i in range(len(X))]; D=[]
for _ in range(3000):
    k=np.concatenate([idx[i] for i in R.integers(0,len(X),len(X))]); D.append(ba(Y[k],P[k])-ba(Y[k],b[k]))
print('理论-最好对照 %.3f [%.3f, %.3f]'%(ba(Y,P)-ba(Y,b),*np.percentile(D,[2.5,97.5])))
both=[(a,b) for a,b in zip(tc,pc) if b is not None]; print('真实转折',len(tc),'同时预测到',len(both),'误差中位(倍频程)',np.median([abs(a-b) for a,b in both]) if both else None)
