"""实验 2 修正版（位置改梯形积分、4 个子步；误差改为同一时刻比较）：有扰动观测器时的残差模型选择。用法: python pilot2.py 起始种子 个数 输出.json"""
import sys, json, numpy as np
DT=1e-3; T=8000; J=.01; WN=2*np.pi*6; KP=J*WN**2; KD=2*J*WN*.8
BW=[0,10,30]
def traj(r):
    t=np.arange(T)*DT; q=np.zeros(T);v=np.zeros(T);a=np.zeros(T)
    for _ in range(4):
        w=2*np.pi*r.uniform(.1,1.0);A=r.uniform(.3,1.0);p=r.uniform(0,6.28)
        q+=A*np.sin(w*t+p);v+=A*w*np.cos(w*t+p);a-=A*w*w*np.sin(w*t+p)
    return q,v,a
def feats(kind,q,v,c):
    one=np.ones_like(q)
    if kind=='fric':  # c: 用到的项数
        F=[v,np.tanh(v/.05),np.tanh(v/.05)*np.exp(-(v/.3)**2),np.sin(q),np.cos(q)][:c]
        return np.stack(F+[one],-1)
    if kind=='harm':
        F=[v,np.tanh(v/.05)]
        for k in range(1,c+1): F+=[np.sin(k*q),np.cos(k*q)]
        return np.stack(F+[one],-1)
    g=np.linspace(-3,3,c); h=np.linspace(-6,6,7); s=6/(c-1); 
    P=np.exp(-.5*((q[...,None]-g)/s)**2); V=np.exp(-.5*((v[...,None]-h)/2)**2)
    return np.concatenate([(P[...,:,None]*V[...,None,:]).reshape(*q.shape,-1),v[...,None],np.tanh(v/.05)[...,None],one[...,None]],-1)
CAND=[('fric',1,1e-6),('fric',2,1e-6),('fric',3,1e-6),('fric',5,1e-6),('harm',2,1e-4),('harm',6,1e-4),('harm',12,1e-4),('harm',20,1e-2),
      ('rbf',5,1e-3),('rbf',9,1e-3),('rbf',17,1e-3),('rbf',17,1e-1)]
def filt(e,num_g,closed=True):
    """残差 -> 跟踪误差的线性加权: s/(s+g) * 1/(Js^2+Kd s+Kp)"""
    n=len(e); w=np.hanning(n)[:,None]; s=2j*np.pi*np.fft.rfftfreq(n,DT)[:,None]
    W=1/(J*s*s+KD*s+KP)
    if num_g: W=W*s/(s+num_g)
    return np.fft.irfft(np.fft.rfft(e*w,axis=0)*W,n,axis=0)
def run(seed):
    r=np.random.default_rng(seed)
    Fc,Fs,vs,B=r.uniform(.05,.2),r.uniform(.02,.15),r.uniform(.05,.4),r.uniform(.005,.03)
    nc=int(r.integers(6,13)); Ac,pc=r.uniform(.02,.15),r.uniform(0,6.28); G,pg=r.uniform(.05,.3),r.uniform(0,6.28)
    dist=lambda q,v:np.tanh(v/.02)*(Fc+Fs*np.exp(-(v/vs)**2))+B*v+Ac*np.sin(nc*q+pc)+G*np.sin(q+pg)
    sig=r.uniform(.02,.1)
    q,v,_=traj(r); idx=r.choice(T,400,replace=False); y=dist(q,v)+sig*r.normal(size=T)
    qv,vv,_=traj(r); yv=dist(qv,vv)+sig*r.normal(size=T)
    qr,vr,ar=traj(r); FF=[];E=[]
    for k,c,l in CAND:
        X=feats(k,q[idx],v[idx],c); w=np.linalg.solve(X.T@X+l*len(idx)*np.eye(X.shape[1]),X.T@y[idx])
        E.append(yv-feats(k,qv,vv,c)@w); FF.append(feats(k,qr,vr,c)@w)
    E=np.stack(E,1);FF=np.stack(FF,1);M=len(CAND)
    g=2*np.pi*np.array(BW)[:,None]; Q=np.full((3,M),qr[0]);V=np.full((3,M),vr[0]);D=np.zeros((3,M));I=np.zeros((3,M))
    ss=np.zeros((3,M)); cnt=0; en=r.normal(size=T)*2e-3
    for i in range(T):
        e=qr[i]-Q; vm=V+en[i]
        D=np.where(g>0,g*(I-J*vm),0); 
        if i==0: I=J*vm+0; D=D*0
        u=J*ar[i]+KP*e+KD*(vr[i]-vm)+FF[i]+D
        I=I+DT*(u-FF[i]-D)
        
        for _k in range(4):
            Vn=V+DT/4*(u-dist(Q,V))/J; Q=Q+DT/8*(V+Vn); V=Vn
        if i>=1000: ss+=e**2; cnt+=1
    cl=np.sqrt(ss/cnt)
    s_raw=np.sqrt(np.mean(E**2,0)); s0=np.sqrt(np.mean(filt(E,0)**2,0)); o=dict(seed=seed,cl=cl.tolist(),raw=s_raw.tolist(),res={})
    for b,bw in enumerate(BW):
        sw=np.sqrt(np.mean(filt(E,2*np.pi*bw)**2,0)); c=cl[b]
        o['res'][bw]=dict(ratio=float(c[s_raw.argmin()]/c[sw.argmin()]),reg_raw=float(c[s_raw.argmin()]/c.min()),reg_w0=float(c[s0.argmin()]/c.min()),reg_w=float(c[sw.argmin()]/c.min()),spread=float(c.max()/c.min()),pick=[int(s_raw.argmin()),int(sw.argmin()),int(c.argmin())])
    return o
if __name__=='__main__':
    a,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    json.dump([run(s) for s in range(a,a+n)],open(out,'w'))
