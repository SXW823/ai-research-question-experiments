import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
DT=.02;LY=.906;H=55;N=200
def lor(n,s):
    r=np.random.default_rng(s);x=r.normal(size=3)+[0,0,25];o=np.empty((n,3))
    f=lambda x:np.array([10*(x[1]-x[0]),x[0]*(28-x[2])-x[1],x[0]*x[1]-8/3*x[2]])
    for i in range(n+1000):
        k1=f(x);k2=f(x+DT/2*k1);k3=f(x+DT/2*k2);k4=f(x+DT*k3);x=x+DT/6*(k1+2*k2+2*k3+k4)
        if i>=1000:o[i-1000]=x
    return o
tr=lor(5201,1);mu,sd=tr.mean(0),tr.std(0);tr=(tr-mu)/sd;K=20
def segs(s):return ((lor(K*700+1,s)-mu)/sd)[np.arange(K)[:,None]*700+np.arange(701)]
te=segs(2);va=segs(3)
def res(r,lo=.1,hi=1.4):
    rho=r.uniform(lo,hi);si=np.exp(r.uniform(np.log(.05),np.log(1.5)));a=r.uniform(.2,1);d=r.uniform(.02,.2)
    A=r.uniform(-1,1,(N,N))*(r.random((N,N))<d);A*=rho/max(abs(np.linalg.eigvals(A)))
    return A,r.uniform(-si,si,(N,3)),r.uniform(-1,1,N)*.5,a
def step(R,X,U):A,W,b,a=R;return (1-a)*X+a*np.tanh(X@A.T+U@W.T+b)
def drive(R,U,noise=None):
    x=np.zeros((1,N));o=np.empty((len(U),N))
    for t in range(len(U)):
        x=step(R,x,U[t][None]);
        if noise is not None:x=x+noise[t]
        o[t]=x[0]
    return o
def gram(X):F=np.c_[X[200:5200],np.ones(5000)];return F.T@F/5000,F.T@tr[201:5201]/5000
def solve(G,be):return np.linalg.solve(G[0]+be*np.eye(N+1),G[1])
def closed(R,O,S,noise=None):
    """noise(t)->(K,N) 或 None；返回每个起点的 VPT 和开环误差"""
    X=np.zeros((K,N));e=0
    for t in range(150):
        X=step(R,X,S[:,t]);
        if noise:X=X+noise()
        if t>=50:e+=((X@O[:N]+O[N]-S[:,t+1])**2).mean()/100
    T=np.full(K,550);live=np.ones(K,bool)
    for t in range(550):
        U=np.clip(np.nan_to_num(X@O[:N]+O[N],nan=9,posinf=9,neginf=-9),-9,9);bad=np.linalg.norm(U-S[:,150+t],axis=1)/3**.5>.4
        T[live&bad]=t;live&=~bad
        if not live.any():break
        X=step(R,X,U)
        if noise:X=X+noise()
    return T.mean()*DT*LY,e
