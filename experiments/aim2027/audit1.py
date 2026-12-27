"""子题 1 实验 1 的审查：用时域积分独立核对频域振动计算，并与理想轨迹自身的频带振动比较。"""
import numpy as np, pilot1 as p
def td(u,f,z,sub=4):
    w=2*np.pi*f;h=1/p.FI/sub;y=u[0];v=0.;out=np.empty(len(u))
    ui=np.interp(np.arange((len(u)-1)*sub+1)/sub,np.arange(len(u)),u)
    A=np.array([[0,1],[-w*w,-2*z*w]]); M=np.linalg.inv(np.eye(2)-h/2*A); a,b=M@(np.eye(2)+h/2*A),M@np.array([0,w*w*h]); x=np.array([y,v])
    out[0]=0
    for i in range(len(ui)-1):
        x=a@x+b*(ui[i]+ui[i+1])/2
        if (i+1)%sub==0: out[(i+1)//sub]=x[0]-u[(i+1)//sub]
    return out
cap=[];rel=[];real=p.deflection;rec=[]
for s in range(0,12):
    rec.clear(); p.deflection=lambda u,f,z:(rec.append((u,f,z)) or real(u,f,z)); p.run(s)
    for u,f,z in (rec[0],rec[4],rec[13]):
        a,b=real(u,f,z),td(u,f,z); FS=p.FI; rel.append(p.band_rms(a[FS:],.7*f,1.3*f)/p.band_rms(b[FS:],.7*f,1.3*f)-1)
print('频域对时域: 频带振动最大相对差 %.4f'%max(map(abs,rel)))
