"""子题 2 事后探索（加杠杆值）。用法: python criterion.py 起始种子 个数 输出.json（批内向量化）"""
import sys, json, numpy as np
DT=1e-3; T=8000; W0=1000
def H(q,v):
    F=[v,np.tanh(v/.05)]
    for k in range(1,13): F+=[np.sin(k*q),np.cos(k*q)]
    return np.stack(F+[np.ones_like(q)],-1)
def main(a,n):
    R=[np.random.default_rng(s) for s in range(a,a+n)]
    U=lambda lo,hi:np.array([r.uniform(lo,hi) for r in R]); L=lambda lo,hi:np.exp(U(np.log(lo),np.log(hi)))
    J=L(.003,.03); wn=2*np.pi*6; Kp=J*wn**2; Kd=2*J*wn*.8
    sc=J/.01; Fc=U(.02,.2)*sc;Fs=U(.02,.15)*sc;vs=U(.05,.4);B=U(.005,.03)*sc;Ac=U(.0,.15)*sc;pc=U(0,6.28);G=U(.0,.3)*sc;pg=U(0,6.28)
    nc=np.array([int(r.integers(4,17)) for r in R]); speed=L(.3,2.); fb=L(3,60); g=2*np.pi*fb; ns=L(50,2000).astype(int); en=L(3e-4,1e-2)
    dist=lambda q,v:np.tanh(v/.02)*(Fc+Fs*np.exp(-(v/vs)**2))+B*v+Ac*np.sin(nc*q+pc)+G*np.sin(q+pg)
    def traj():
        t=np.arange(T)*DT; q=np.zeros((T,n));v=q.copy();ac=q.copy()
        for _ in range(4):
            w=2*np.pi*U(.1,1.)*speed;A=U(.3,1.);p=U(0,6.28); x=np.outer(t,w)+p
            q+=A*np.sin(x);v+=A*w*np.cos(x);ac-=A*w*w*np.sin(x)
        return q,v,ac
    def sim(tr,FF,noise):
        qr,vr,ar=tr; Q=qr[0].copy();V=vr[0].copy();I=J*V; e2=0; log=np.empty((3,T,n))
        for i in range(T):
            e=qr[i]-Q; vm=V+noise[i]; D=g*(I-J*vm); u=J*ar[i]+Kp*(qr[i]-Q)+Kd*(vr[i]-vm)+FF[i]+D
            log[:,i]=Q,vm,u
            I=I+DT*(u-FF[i]-D)
            for _k in range(4):   # 对象用 4 个子步, 位置梯形积分
                Vn=V+DT/4*(u-dist(Q,V))/J; Q=Q+DT/8*(V+Vn); V=Vn
            if i>=W0: e2=e2+e**2
        return np.sqrt(e2/(T-W0)),log
    nz=lambda:np.stack([r.normal(size=T) for r in R],1)*en
    Z=np.zeros((T,n)); _,lg=sim(traj(),Z,nz()); q,vm,u=lg     # 训练/判据日志：只有观测器
    # 判据日志的跟踪误差：用同一次运行的参考重算不方便，直接在 sim 中返回
    e_log=_
    f=np.fft.rfftfreq(T-2,DT)[:,None]; s=2j*np.pi*f
    raw=u[1:-1]-J*(vm[2:]-vm[:-2])/(2*DT); lin=np.linspace(0,1,T-2)[:,None]; tr=raw[0]*(1-lin)+raw[-1]*lin
    lp=1/(1+(f/40)**8); d=np.fft.irfft(np.fft.rfft(raw-tr,axis=0)*lp,T-2,axis=0)+tr; sig2=(raw-d).var(0)
    win=np.hanning(T-2)[:,None]; X=np.abs(np.fft.rfft((d-d.mean(0))*win,axis=0))**2; X[1:]*=2
    norm=(T-2)*(win**2).sum()
    Wg=np.abs(s/(s+g)/(J*s*s+Kd*s+Kp))**2; S=(X*Wg).sum(0)/norm
    # 学习：同一日志，随机抽 ns 个点
    P=27; w=np.empty((P,n)); inv=[]
    qs=q[1:-1]; vsr=vm[1:-1]
    for k,r in enumerate(R):
        ix=r.choice(T-2,ns[k],replace=False); Xk=H(qs[ix,k],vsr[ix,k]); A_=Xk.T@Xk+1e-4*ns[k]*np.eye(P); inv.append(np.linalg.inv(A_)); w[:,k]=np.linalg.solve(Xk.T@Xk+1e-4*ns[k]*np.eye(P),Xk.T@d[ix,k])
    te=traj(); Ph=H(te[0],te[1]); FF=np.einsum('tnp,pn->tn',Ph,w); lev=[float(np.mean(np.einsum('tp,pq,tq->t',Ph[::10,k],inv[k],Ph[::10,k]))) for k in range(n)]; nt=nz()
    e0,_=sim(te,Z,nt); e1,_=sim(te,FF,nt)
    Ne=np.maximum(e_log**2-S,.01*e_log**2); eta2=np.minimum(1,P*sig2/(ns*d.var(0)))
    rho=np.sqrt((eta2*S+Ne)/(S+Ne)); ceil=np.sqrt(Ne/(S+Ne)); hb=(X*(f>fb)).sum(0)/X.sum(0)
    return [dict(seed=a+k,lev=lev[k],levmax=float(np.max(np.einsum('tp,pq,tq->t',Ph[::10,k],inv[k],Ph[::10,k]))),true=float(e1[k]/e0[k]),rho=float(rho[k]),ceil=float(ceil[k]),b1=float(-hb[k]),b2=float(-e_log[k]),b3=float(fb[k]),e0=float(e0[k]),e1=float(e1[k]),fb=float(fb[k]),ns=int(ns[k]),speed=float(speed[k]),en=float(en[k])) for k in range(n)]
if __name__=='__main__': json.dump(main(int(sys.argv[1]),int(sys.argv[2])),open(sys.argv[3],'w'))
