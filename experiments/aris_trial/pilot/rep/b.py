import numpy as np,json,sys
from multiprocessing import Pool
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
DT=.02;LY=.906;H=int(round(1/LY/DT));N=200;SN=1e-2
def lor(n,s):
    r=np.random.default_rng(s);x=r.normal(size=3)+[0,0,25];o=np.empty((n,3))
    f=lambda x:np.array([10*(x[1]-x[0]),x[0]*(28-x[2])-x[1],x[0]*x[1]-8/3*x[2]])
    for i in range(n+1000):
        k1=f(x);k2=f(x+DT/2*k1);k3=f(x+DT/2*k2);k4=f(x+DT*k3);x=x+DT/6*(k1+2*k2+2*k3+k4)
        if i>=1000:o[i-1000]=x
    return o
tr=lor(5201,1);te=lor(20*700+1,2);mu,sd=tr.mean(0),tr.std(0);tr=(tr-mu)/sd;te=(te-mu)/sd
def one(s):
    r=np.random.default_rng(s)
    rho=r.uniform(.1,1.4);si=np.exp(r.uniform(np.log(.05),np.log(1.5)));a=r.uniform(.2,1);be=10**r.uniform(-9,-3);d=r.uniform(.02,.2)
    A=r.uniform(-1,1,(N,N))*(r.random((N,N))<d);A*=rho/max(abs(np.linalg.eigvals(A)));W=r.uniform(-si,si,(N,3));b=r.uniform(-1,1,N)*.5
    step=lambda x,u:(1-a)*x+a*np.tanh(A@x+W@u+b)
    x=np.zeros(N);X=[]
    for t in range(5200):
        x=step(x,tr[t]);X.append(x)
    X=np.array(X)[200:];F=np.c_[X,np.ones(len(X))];Y=tr[201:5201]
    O=np.linalg.solve(F.T@F+be*len(F)*np.eye(N+1),F.T@Y).T;Oc,o0=O[:,:N],O[:,N]
    vp=[];en=[];ec=[];g=[];B=A+W@Oc
    for k in range(20):
        sg=te[k*700:k*700+701];x=np.zeros(N);y=np.zeros(N);e1=[];e2=[];L=[]
        for t in range(150+H):
            x=step(x,sg[t]);y=step(y,sg[t])+SN*r.normal(size=N)
            if t==149:x0=x.copy();y0=y.copy()
            if t>=100:e1.append(((Oc@x+o0-sg[t+1])**2).mean());e2.append(((Oc@y+o0-sg[t+1])**2).mean())
            if t>=150:
                pre=A@xp+W@(Oc@xp+o0)+b;L.append(a*(1-np.tanh(pre)**2))
            xp=x
        M=Oc.copy();tot=(M**2).sum()
        for q in L[::-1][:-1]:
            M=(1-a)*M+(M*q)@B;tot+=(M**2).sum()
        g.append(np.log(tot));ec.append(np.mean(e1));en.append(np.mean(e2))
        z=y0;T=550
        for t in range(550):
            u=Oc@z+o0
            if not np.isfinite(u).all() or np.linalg.norm(u-sg[150+t])/np.sqrt(3)>.4:T=t;break
            z=step(z,u)+SN*r.normal(size=N)
        vp.append(T*DT*LY)
    return [s,rho,si,a,be,d,np.mean(vp),np.mean(en),np.mean(ec),np.mean(g)]
if __name__=='__main__':
    with Pool(2) as p:R=p.map(one,range(9000,9000+int(sys.argv[1])),chunksize=2)
    json.dump(np.array(R).tolist(),open('rep/b.json','w'))
