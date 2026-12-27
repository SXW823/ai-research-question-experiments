import json,numpy as np
C=json.load(open('calib.json'));A=json.load(open('formal.json')); n0=len(A); F=lambda X:[o for o in X if np.isfinite(o['e0']) and o['e0']<.05]; C=F(C);A=F(A); print('排除比例 %.3f'%(1-len(A)/n0))
for o in C+A:
    if not np.isfinite(o['e1']): o['e1']=1e3
g=lambda X,k:np.array([o[k] for o in X])
Y=lambda X:g(X,'e1')/g(X,'e0')>1.05
def auc(y,x):
    r=np.argsort(np.argsort(x))+1.; n1=y.sum(); return (r[y].sum()-n1*(n1+1)/2)/(n1*(~y).sum())
y=Y(A);yc=Y(C); q=g(A,'e1')/g(A,'e0'); names=[k for k in A[0] if k[0]=='G']+['C']
print('n',len(A),'帮倒忙',y.sum(),'比例 %.3f'%y.mean(),'降低>=20%% 比例 %.3f'%(q<=.8).mean(),'发散',np.mean(~np.isfinite(q)|(np.maximum(g(A,'e0'),g(A,'e1'))>.5)))
cal={k:auc(yc,g(C,k)) for k in names}
for k in names: print(k,'校准AUC %.3f 正式AUC %.3f'%(cal[k],auc(y,g(A,k))))
b=max((k for k in names if k!='C'),key=cal.get); r=np.random.default_rng(5); D=[]
for _ in range(4000):
    i=r.integers(0,len(y),len(y)); D.append(auc(y[i],g(A,'C')[i])-auc(y[i],g(A,b)[i]))
print('最好对照',b,'C-对照 %.3f'%(auc(y,g(A,'C'))-auc(y,g(A,b))),'95%% [%.3f, %.3f]'%tuple(np.percentile(D,[2.5,97.5])))
for d in range(5): m=g(A,'delay')==d; print(' 时延',d,'ms 帮倒忙 %.2f 比值中位 %.2f'%(y[m].mean(),np.median(q[m])))
for lo,hi in((3,8),(8,18),(18,41)): m=(g(A,'fb')>=lo)&(g(A,'fb')<hi); print(' 带宽',lo,hi,'帮倒忙 %.2f 比值中位 %.2f'%(y[m].mean(),np.median(q[m])))
