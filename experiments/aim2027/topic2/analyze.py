import json,numpy as np
C=json.load(open('calib.json'));A=json.load(open('formal.json')); g=lambda X,k:np.array([o[k] for o in X])
KEY={'判据rho':'rho','B1带宽规则':'b1','B2误差幅值':'b2','B3观测器带宽':'fb'}   # 都是“越小越值得学”
ba=lambda y,p:(np.mean(p[y])+np.mean(~p[~y]))/2
yc=g(C,'true')<=.8; y=g(A,'true')<=.8; P={}; cal={}
print('n',len(A),'值得学习比例',y.mean().round(3),'误差变差比例',(g(A,'true')>1).mean().round(3),'变差超20%',(g(A,'true')>1.2).mean().round(3),'发散',np.mean(~np.isfinite(g(A,'e1'))|(g(A,'e1')>.5)))
for n,k in KEY.items():
    x=g(C,k); t=np.quantile(x,np.linspace(0,1,201)); s=[ba(yc,x<=a) for a in t]; i=int(np.argmax(s)); cal[n]=s[i]; P[n]=g(A,k)<=t[i]
    print(n,'阈值 %.3g'%t[i],'校准BA %.3f'%s[i],'正式BA %.3f'%ba(y,P[n]))
b=max((k for k in cal if k!='判据rho'),key=cal.get); r=np.random.default_rng(2); D=[]
for _ in range(10000):
    i=r.integers(0,len(y),len(y)); D.append(ba(y[i],P['判据rho'][i])-ba(y[i],P[b][i]))
print('最好对照',b,'差值 %.3f'%(ba(y,P['判据rho'])-ba(y,P[b])),'95%% [%.3f, %.3f]'%tuple(np.percentile(D,[2.5,97.5])))
rk=lambda x:np.argsort(np.argsort(x)); print('Spearman rho-实际 %.2f'%np.corrcoef(rk(g(A,'rho')),rk(g(A,'true')))[0,1],'|log|中位 %.2f'%np.median(abs(np.log(g(A,'rho')/g(A,'true')))))
ns=g(A,'ns');T=g(A,'true');fb=g(A,'fb')
for a,c in((50,150),(150,500),(500,2001)): m=(ns>=a)&(ns<c); print(' 样本数',a,c,'比值中位 %.2f'%np.median(T[m]),'变差比例 %.2f'%(T[m]>1).mean())
for a,c in((3,8),(8,22),(22,61)): m=(fb>=a)&(fb<c); print(' 带宽',a,c,'比值中位 %.2f'%np.median(T[m]),'绝对误差下降中位 %.1e rad'%np.median((g(A,'e0')-g(A,'e1'))[m]))
