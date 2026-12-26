from common import *
from multiprocessing import Pool
import json
NS=np.logspace(-5,-2,7);BE=np.logspace(-10,-2,9)
def f(s):
    r=np.random.default_rng(s);R=res(r);G=gram(drive(R,tr[:5200]));out=[]
    for fam in(0,1):
        Os=[solve(G,b) for b in BE] if fam==0 else [solve(gram(drive(R,tr[:5200],q*r.normal(size=(5200,N)))),1e-12) for q in NS]
        v=[closed(R,O,va) for O in Os];i=int(np.argmax([x[0] for x in v]));j=int(np.argmin([x[1] for x in v]))
        out+=[closed(R,Os[i],te)[0],closed(R,Os[j],te)[0],i,j]
    return out
if __name__=='__main__':
    with Pool(4) as p:V=np.array(p.map(f,range(30000,30100)))
    json.dump(V.tolist(),open('c.json','w'));r=np.random.default_rng(0);I=r.integers(0,100,(2000,100))
    for n,j in(('按闭环选参(主)',0),('按一步误差选参',1)):
        a,b=V[:,j],V[:,4+j];d=b-a;print('C',n,'岭',a.mean().round(3),'加噪',b.mean().round(3),'相对差%',round(100*d.mean()/a.mean(),1),(100*np.quantile(d[I].mean(1),[.025,.975])/a.mean()).round(1))
    print('选中档位 岭',np.bincount(V[:,2].astype(int),minlength=9),'噪声',np.bincount(V[:,6].astype(int),minlength=7))
