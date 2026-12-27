"""关 1a-1c：单系统数值检查"""
import numpy as np
DT=1e-3; J=.01; wn=2*np.pi*6; Kp=J*wn**2; Kd=2*J*wn*.8; al=1-np.exp(-2*np.pi*100*DT)
def sim(T,g,dly,wc,dfun,ff,ref,sub=4,ideal=False):
    qr,vr,ar=ref; Q,V=qr[0],vr[0]; vm=V; I=J*V; tau=0.; qp=Q-V*DT; buf=[0.]*8; E=np.empty(T)
    for i in range(T):
        qm=Q; vm=V if ideal else vm+al*((qm-qp)/DT-vm); qp=qm; E[i]=qr[i]-Q
        D=g*(I-J*vm); u=J*ar[i]+Kp*(qr[i]-qm)+Kd*(vr[i]-vm)+ff[i]+D; I+=DT*(u-ff[i]-D)
        buf[i%8]=u; ud=buf[(i-dly)%8]; h=DT/sub
        for k in range(sub):
            tau=ud if ideal else tau+(1-np.exp(-wc*h))*(ud-tau)
            Vn=V+h*(tau-dfun(i*DT+(k+.5)*h,Q,V))/J; Q+=h*(V+Vn)/2; V=Vn
    return E
T=8000;t=np.arange(T)*DT; w=2*np.pi*.7; ref=(np.sin(w*t),w*np.cos(w*t),-w*w*np.sin(w*t)); zero=(0*t,0*t,0*t)
print('1a 零扰动 RMS',[float('%.2g'%np.sqrt(np.mean(sim(T,2*np.pi*b,0,1e9,lambda *_:0.,0*t,ref,ideal=True)[1000:]**2))) for b in (0,10,30)])
fr=lambda _,q,v:np.tanh(v/.02)*.15+.02*v+.1*np.sin(9*q)+.2*np.sin(q)
r=[]
for b in (3,10,25):
    a,c=[np.sqrt(np.mean(sim(T,2*np.pi*b,2,2*np.pi*250,fr,0*t,ref,sub=s)[1000:]**2)) for s in (4,16)]; r.append(abs(a/c-1))
print('1b 子步 4 对 16 的相对变化',np.round(r,4))
def W(f,g,dly,wc):
    s=2j*np.pi*f; A=np.exp(-s*(dly+.5)*DT)*wc/(s+wc); z=np.exp(s*DT); F=(al/(1-(1-al)/z))*(1-1/z)/DT/s
    Qf=g*DT/(z-1); C=Kp+Kd*F*s    # 离散积分: I=DT/(z-1)*(u-FF-D)
    # D=g(I-J vm) -> D(1+Qf)=Qf(u-FF)-gJ F s q ; u-FF=-Cq+D
    Dq=-(Qf*C+g*J*F*s); K=C-Dq
    return A,1/(J*s*s+A*K)
import sys; SUB=int(sys.argv[1]) if len(sys.argv)>1 else 4
bad=[]
for b in (3,10,25):
  for f in (1,5,12):
    for dly in (0,3):
      for amp,ph in ((0,0),(1,0),(.7,.6),(1.5,-.8)):
        wc=2*np.pi*200; g=2*np.pi*b; dd=lambda x,*_:.1*np.sin(2*np.pi*f*x); ff=.1*amp*np.sin(2*np.pi*f*t+ph)
        E=sim(T,g,dly,wc,dd,ff,zero,sub=SUB); m=slice(4000,8000); z=2*np.mean(E[m]*np.exp(-2j*np.pi*f*t[m]))
        A,w_=W(f,g,dly,wc); th=.1*abs(w_*(1-A*amp*np.exp(1j*ph))); bad.append((abs(z)/th-1,b,f,dly,amp,ph))
print('1c 解析对仿真 最大相对差 %.4f'%max(abs(x[0]) for x in bad),'最差点',max(bad,key=lambda x:abs(x[0])))
