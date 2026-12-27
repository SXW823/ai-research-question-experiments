"""用法: python run.py 起始种子 个数 输出.json"""
import sys, json, numpy as np
DT=1e-3; T=8000; W0=1000; P=27; LS=(.3,1.,3.)
def H(q,v):
    F=[v,np.tanh(v/.05)]
    for k in range(1,13): F+=[np.sin(k*q),np.cos(k*q)]
    return np.stack(F+[np.ones_like(q)],-1)
def main(a,n):
    R=[np.random.default_rng(s) for s in range(a,a+n)]
    U=lambda lo,hi:np.array([r.uniform(lo,hi) for r in R]); L=lambda lo,hi:np.exp(U(np.log(lo),np.log(hi)))
    J=L(.003,.03); wn=2*np.pi*6; Kp=J*wn**2; Kd=2*J*wn*.8; sc=J/.01
    Fc=U(.02,.2)*sc;Fs=U(.02,.15)*sc;vs=U(.05,.4);B=U(.005,.03)*sc;Ac=U(0,.15)*sc;pc=U(0,6.28);G=U(0,.3)*sc;pg=U(0,6.28)
    nc=np.array([int(r.integers(4,17)) for r in R]); speed=L(.3,2.); fb=L(3,40); g=2*np.pi*fb; ns=L(50,2000).astype(int)
    delay=np.array([int(r.integers(0,5)) for r in R]); wc=2*np.pi*U(100,400); bits=np.array([int(r.integers(12,18)) for r in R]); qz=2*np.pi/2.**bits
    al=1-np.exp(-2*np.pi*100*DT); K=np.arange(n)
    dist=lambda q,v:np.tanh(v/.02)*(Fc+Fs*np.exp(-(v/vs)**2))+B*v+Ac*np.sin(nc*q+pc)+G*np.sin(q+pg)
    def traj():
        t=np.arange(T)*DT; q=np.zeros((T,n));v=q.copy();ac=q.copy()
        for _ in range(4):
            w=2*np.pi*U(.1,1.)*speed;A=U(.3,1.);x=np.outer(t,w)+U(0,6.28)
            q+=A*np.sin(x);v+=A*w*np.cos(x);ac-=A*w*w*np.sin(x)
        return q,v,ac
    def sim(tr,FF):
        qr,vr,ar=tr; Q=qr[0].copy();V=vr[0].copy();vm=V.copy();I=J*V;tau=np.zeros(n);e2=0;log=np.empty((3,T,n));buf=np.zeros((5,n));qp=np.round(Q/qz)*qz-V*DT
        for i in range(T):
            qm=np.round(Q/qz)*qz; vm=vm+al*((qm-qp)/DT-vm); qp=qm; e=qr[i]-Q
            D=g*(I-J*vm); u=J*ar[i]+Kp*(qr[i]-qm)+Kd*(vr[i]-vm)+FF[i]+D
            I=I+DT*(u-FF[i]-D); log[:,i]=qm,vm,u; buf[i%5]=u; ud=buf[(i-delay)%5,K] if i>=5 else u
            for _k in range(4):
                tau=tau+(1-np.exp(-wc*DT/4))*(ud-tau); Vn=V+DT/4*(tau-dist(Q,V))/J; Q=Q+DT/8*(V+Vn); V=Vn
            if i>=W0: e2=e2+e**2
        return np.sqrt(e2/(T-W0)),log
    _,(q,vm,u)=sim(traj(),np.zeros((T,n)))
    N=T-2; f=np.fft.rfftfreq(N,DT)[:,None]; raw=u[1:-1]-J*(vm[2:]-vm[:-2])/(2*DT)
    lin=np.linspace(0,1,N)[:,None]; tr=raw[0]*(1-lin)+raw[-1]*lin
    d=np.fft.irfft(np.fft.rfft(raw-tr,axis=0)/(1+(f/40)**8),N,axis=0)+tr
    te=traj(); Ph=H(te[0],te[1]); FF=np.empty((T,n)); X=[{} for _ in R]
    s=2j*np.pi*np.fft.rfftfreq(T,DT)[:,None]; win=np.hanning(T)[:,None]
    for k,r in enumerate(R):
        ix=200+r.choice(N-200,ns[k],replace=False); qx=q[1:-1][ix,k]; vx=vm[1:-1][ix,k]; y=d[ix,k]
        Xk=H(qx,vx); A=Xk.T@Xk+1e-4*ns[k]*np.eye(P); Ai=np.linalg.inv(A); w=Ai@(Xk.T@y); FF[:,k]=Ph[:,k]@w
        s2=np.sum((y-Xk@w)**2)/max(ns[k]-P,10); z=np.linalg.cholesky((Ai+Ai.T)/2*s2)@r.normal(size=(P,20))
        dl=Ph[:,k]@z; W=np.abs(s/(s+g[k])/(J[k]*s*s+Kd[k]*s+Kp[k]))**2
        en=lambda x,Wt:np.sum(np.abs(np.fft.rfft((x-x.mean(0))*win,axis=0))**2*Wt,0).mean()
        X[k]['C']=en(dl,W)/en(FF[:,[k]],W); X[k]['G0']=np.mean(dl**2)/np.mean(FF[:,k]**2)
        X[k]['G1']=np.mean(np.einsum('tp,pq,tq->t',Ph[::10,k],Ai,Ph[::10,k])); X[k]['G3']=-int(ns[k])
        m=min(500,ns[k]); Z=np.stack([qx[:m],vx[:m]/speed[k]/2],1); Zt=np.stack([te[0][::20,k],te[1][::20,k]/speed[k]/2],1)
        for l in LS:
            kf=lambda a,b:np.exp(-.5*((a[:,None]-b[None])**2).sum(-1)/l**2)
            C=np.linalg.cholesky(kf(Z,Z)+.01*np.eye(m)); X[k][f'G2_{l}']=float(np.mean(1-(np.linalg.solve(C,kf(Z,Zt))**2).sum(0)))
    e0,_=sim(te,np.zeros((T,n))); e1,_=sim(te,FF)
    return [dict(seed=a+k,e0=float(e0[k]),e1=float(e1[k]),delay=int(delay[k]),fb=float(fb[k]),ns=int(ns[k]),bits=int(bits[k]),**{c:float(x) for c,x in X[k].items()}) for k in range(n)]
if __name__=='__main__': json.dump(main(int(sys.argv[1]),int(sys.argv[2])),open(sys.argv[3],'w'))
