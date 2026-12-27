"""关 1d 与关 2。用法: python boundary.py audit|sweep 起始种子 个数 输出.json"""
import sys, json, numpy as np
DT=1e-3; T=8000; W0=1000; P=27; al=1-np.exp(-2*np.pi*100*DT); BWS=np.geomspace(3,40,8); f=np.fft.rfftfreq(T,DT)[:,None]; s=2j*np.pi*f
def H(q,v):
    F=[v,np.tanh(v/.05)]
    for k in range(1,13): F+=[np.sin(k*q),np.cos(k*q)]
    return np.stack(F+[np.ones_like(q)],-1)
class S: pass
def make(a,n):
    R=[np.random.default_rng(x) for x in range(a,a+n)]; o=S(); o.R=R;o.n=n
    U=o.U=lambda lo,hi:np.array([r.uniform(lo,hi) for r in R]); L=lambda lo,hi:np.exp(U(np.log(lo),np.log(hi)))
    o.J=L(.003,.03); wn=2*np.pi*6; o.Kp=o.J*wn**2; o.Kd=2*o.J*wn*.8; sc=o.J/.01
    o.Fc=U(.02,.2)*sc;o.Fs=U(.02,.15)*sc;o.vs=U(.05,.4);o.B=U(.005,.03)*sc;o.Ac=U(0,.15)*sc;o.pc=U(0,6.28);o.G=U(0,.3)*sc;o.pg=U(0,6.28)
    o.nc=np.array([int(r.integers(4,17)) for r in R]); o.speed=L(.3,2.); o.fb=L(3,40); o.ns=L(50,2000).astype(int)
    o.dl=np.array([int(r.integers(0,5)) for r in R]); o.wc=2*np.pi*U(100,400); o.qz=2*np.pi/2.**np.array([int(r.integers(12,18)) for r in R]); return o
def dist(o,q,v): return np.tanh(v/.02)*(o.Fc+o.Fs*np.exp(-(v/o.vs)**2))+o.B*v+o.Ac*np.sin(o.nc*q+o.pc)+o.G*np.sin(q+o.pg)
def coef(o): return [(2*np.pi*o.U(.1,1.)*o.speed,o.U(.3,1.),o.U(0,6.28)) for _ in range(4)]
def traj(c,sh=0.):
    t=np.arange(T)[:,None]*DT+sh; q=v=ac=0.
    for w,A,p in c: x=t*w+p; q=q+A*np.sin(x);v=v+A*w*np.cos(x);ac=ac-A*w*w*np.sin(x)
    return q,v,ac
def sim(o,ref,ar,FF,fb,match=True,nod=False):
    qr,vr,_=ref; n=o.n;K=np.arange(n);g=2*np.pi*fb;J=o.J;Q=qr[0].copy();V=vr[0].copy();vm=V.copy();I=J*V;tau=np.zeros(n);e2=0;log=np.empty((2,T,n));buf=np.zeros((5,n));qp=np.round(Q/o.qz)*o.qz-V*DT; ax=1-np.exp(-o.wc*DT/4); ay=1-np.exp(-o.wc*DT); vmr=vr[0].copy(); qrp=qr[0]-vr[0]*DT; bx=np.zeros((5,n)); xa=np.zeros(n); xf=np.zeros(n)
    for i in range(T):
        qm=np.round(Q/o.qz)*o.qz; vm=vm+al*((qm-qp)/DT-vm); qp=qm; e=qr[i]-Q
        vmr=vmr+al*((qr[i]-qrp)/DT-vmr); qrp=qr[i]; vref=vmr if match else vr[i]
        D=g*(I-J*vm); u=J*ar[i]+o.Kp*(qr[i]-qm)+o.Kd*(vref-vm)+FF[i]+D; 
        bx[i%5]=u-FF[i]; xa=xa+ay*((bx[(i-o.dl)%5,K] if i>=5 else bx[i%5])-xa); xf=xf+al*(xa-xf)
        I=I+DT*((xf if match else u-FF[i])-D); log[:,i]=qm,u
        buf[i%5]=u; ud=buf[(i-o.dl)%5,K] if i>=5 else u
        for _ in range(4): tau=tau+ax*(ud-tau); Vn=V+DT/4*(tau-(0. if nod else dist(o,Q,V)))/J; Q=Q+DT/8*(V+Vn); V=Vn
        if i>=W0: e2=e2+e**2
    return np.sqrt(e2/(T-W0)),log
def detr(x): l=np.linspace(0,1,T)[:,None]; b=x[0]*(1-l)+x[-1]*l; return x-b,b
LP=1/(1+(f/40)**8)
def smooth(x): y,b=detr(x); return np.fft.irfft(np.fft.rfft(y,axis=0)*LP,T,axis=0)+b
def act(o): return np.exp(-s*(o.dl+.5)*DT)*o.wc/(s+o.wc)
def fair_label(o,log):
    q,u=log; y,b=detr(q); X=np.fft.rfft(y,axis=0)*LP; sl=(q[-1]-q[0])/((T-1)*DT)
    qs=np.fft.irfft(X,T,axis=0)+b; v=np.fft.irfft(X*s,T,axis=0)+sl; a=np.fft.irfft(X*s*s,T,axis=0)
    y,b=detr(u); tau=np.fft.irfft(np.fft.rfft(y,axis=0)*LP*act(o),T,axis=0)+b
    return qs,v,tau-o.J*a
def old_label(o,log):
    q,u=log; vm=np.empty_like(q); x=np.gradient(q,DT,axis=0)[0]*0+ (q[20]-q[0])/(20*DT); p=q[0]-x*DT
    for i in range(T): x=x+al*((q[i]-p)/DT-x); p=q[i]; vm[i]=x
    return q,vm,smooth(u-o.J*np.gradient(vm,DT,axis=0))
def fit(o,lab):
    q,v,d=lab; w=np.empty((P,o.n))
    for k,r in enumerate(o.R):
        ix=300+r.choice(T-600,o.ns[k],replace=False); X=H(q[ix,k],v[ix,k]); w[:,k]=np.linalg.solve(X.T@X+1e-4*o.ns[k]*np.eye(P),X.T@d[ix,k])
    return w
ev=lambda ref,w:np.einsum('tnp,pn->tn',H(ref[0],ref[1]),w)
def Wg(o,fb):
    g=2*np.pi*fb; z=np.exp(s*DT); den=1-(1-al)/z; sF=al/den*(1-1/z)/DT
    with np.errstate(all='ignore'): Qf=g*DT/(z-1); C=o.Kp+o.Kd*sF; AF=np.exp(-s*o.dl*DT)*(1-np.exp(-o.wc*DT))/(1-np.exp(-o.wc*DT)/z)*al/den; Kc=C+(Qf*AF*C+g*o.J*sF)/(1+Qf*(1-AF)); W=1/(o.J*s*s+act(o)*Kc)
    W[0]=0; return np.abs(W)**2
def main(mode,a,n):
    o=make(a,n); c1=coef(o); c2=coef(o); Z=np.zeros((T,n)); lead=(o.dl+.5)*DT+1/o.wc
    tr=traj(c1); trL=traj(c1,lead); te=traj(c2); teL=traj(c2,lead)
    if mode=='audit':
        e_tr,lg=sim(o,tr,tr[2],Z,o.fb,False); wo=fit(o,old_label(o,lg)); e0,_=sim(o,te,te[2],Z,o.fb,False); e1,_=sim(o,te,te[2],ev(te,wo),o.fb,False)
        _,lg=sim(o,tr,trL[2],Z,o.fb); wf=fit(o,fair_label(o,lg)); f0,_=sim(o,te,teL[2],Z,o.fb); f1,_=sim(o,te,teL[2],ev(teL,wf),o.fb); f2,_=sim(o,te,teL[2],dist(o,teL[0],teL[1]),o.fb)
        n0,_=sim(o,te,te[2],Z,o.fb,False,True); n1,_=sim(o,te,teL[2],Z,o.fb,True,True)
        return [dict(seed=a+k,nod_old=float(n0[k]),nod_fair=float(n1[k]),old0=float(e0[k]),old1=float(e1[k]),fair0=float(f0[k]),fair1=float(f1[k]),oracle=float(f2[k]),ns=int(o.ns[k]),fb=float(o.fb[k])) for k in range(n)]
    six=np.full(n,6.); _,lg=sim(o,tr,trL[2],Z,six); w=fit(o,fair_label(o,lg)); FF=ev(teL,w)
    b0,lt=sim(o,te,teL[2],Z,six); b1,_=sim(o,te,teL[2],FF,six); _,_,dt=fair_label(o,lt)
    win=np.hanning(T)[:,None]; sp=lambda x:np.abs(np.fft.rfft((x-x.mean(0))*win,axis=0))**2
    # 提前量抵消时延, 执行器后的有效前馈 = 用目标轨迹(不提前)求值, 再乘剩余幅频
    fe=ev(te,w); r=sp(dt-fe); D=sp(dt); E0=np.empty((8,n));E1=E0.copy();Pr=E0.copy()
    for j,b in enumerate(BWS):
        fb=np.full(n,b); E0[j],_=sim(o,te,teL[2],Z,fb); E1[j],_=sim(o,te,teL[2],FF,fb); W=Wg(o,fb); Pr[j]=np.sqrt((r*W).sum(0)/(D*W).sum(0))
    B0=np.sqrt(r.sum(0)/D.sum(0))
    return [dict(seed=a+k,e0=E0[:,k].tolist(),e1=E1[:,k].tolist(),pred=Pr[:,k].tolist(),B0=float(B0[k]),B1=float(b1[k]/b0[k]),ns=int(o.ns[k])) for k in range(n)]
if __name__=='__main__': json.dump(main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3])),open(sys.argv[4],'w'))
