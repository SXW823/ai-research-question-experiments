from common import *
from multiprocessing import Pool
import json
TA=[0,3,10,30,100,300]
def f(s):
    r=np.random.default_rng(s);R=res(r);O=solve(gram(drive(R,tr[:5200])),10**r.uniform(-9,-3));o=[]
    for ta in TA:
        ph=np.exp(-1/ta) if ta else 0.;z=[1e-3*r.normal(size=(K,N))]
        def ns():z[0]=ph*z[0]+(1-ph*ph)**.5*1e-3*r.normal(size=(K,N));return z[0]
        o.append(closed(R,O,te,ns)[0])
    return o
if __name__=='__main__':
    with Pool(2) as p:V=np.array(p.map(f,range(20000,20100)))
    json.dump(V.tolist(),open('b.json','w'));w=V[:,0].mean();r=np.random.default_rng(0);I=r.integers(0,100,(2000,100))
    print('B VPT',dict(zip(TA,V.mean(0).round(3))))
    for j in range(1,6):
        d=V[:,j]-V[:,0];print(TA[j],'相对差%',round(100*d.mean()/w,1),(100*np.quantile(d[I].mean(1),[.025,.975])/w).round(1))
