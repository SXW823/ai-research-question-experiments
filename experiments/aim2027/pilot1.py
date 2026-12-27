"""实验 1：动作块平滑指标与结构振动。用法: python pilot1.py 起始种子 个数 输出.json"""
import sys, json, numpy as np
FS, UP, H = 30, 34, 15              # 30 Hz 动作, 插值到 1020 Hz, 每 15 步换块
N = 30*20
FI = FS*UP
def ema(x,a):
    y=x.copy()
    for i in range(1,len(x)): y[i]=a*x[i]+(1-a)*y[i-1]
    return y
def lp2(x,fc):
    # 二阶 Butterworth, 双线性变换
    K=np.tan(np.pi*fc/FS); n=1/(1+np.sqrt(2)*K+K*K)
    b=[K*K*n,2*K*K*n,K*K*n]; a1=2*(K*K-1)*n; a2=(1-np.sqrt(2)*K+K*K)*n
    y=np.full_like(x,x[0])
    for i in range(2,len(x)): y[i]=b[0]*x[i]+b[1]*x[i-1]+b[2]*x[i-2]-a1*y[i-1]-a2*y[i-2]
    return y
def interp(x): return np.interp(np.arange((N-1)*UP+1)/UP,np.arange(N),x)
def shaper(u,f,z,kind):
    k=np.exp(-z*np.pi/np.sqrt(1-z*z)); d=int(round(FI/(2*f*np.sqrt(1-z*z))))
    A=np.array([1,k] if kind=='ZV' else [1,2*k,k*k]); A/=A.sum()
    pad=np.concatenate([np.full(d*(len(A)-1),u[0]),u]); L=len(u); o=d*(len(A)-1)
    return sum(a*pad[o-i*d:o-i*d+L] for i,a in enumerate(A))
def band_rms(x,f0,f1):
    x=(x-x.mean())*np.hanning(len(x)); X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/FI)
    return float(np.sqrt(np.sum(np.abs(X[(f>=f0)&(f<=f1)])**2))/len(x))
def deflection(u,f,z):
    # 频域求单模态相对变形 y-u 的传递函数
    P=2*FI; v=np.concatenate([np.full(P,u[0]),u,np.linspace(u[-1],u[0],P)])-u[0]
    s=2j*np.pi*np.fft.rfftfreq(len(v),1/FI); w=2*np.pi*f
    return np.fft.irfft(np.fft.rfft(v)*(-s*s/(s*s+2*z*w*s+w*w)),len(v))[P:P+len(u)]
def tau(a,b):
    i,j=np.triu_indices(len(a),1); return float(np.mean(np.sign(a[i]-a[j])*np.sign(b[i]-b[j])))
def run(seed):
    r=np.random.default_rng(seed); t=np.arange(N+60)/FS
    f=r.uniform(4,12); z=r.uniform(.01,.05); fh=f*r.uniform(.9,1.1)
    base=sum(r.uniform(.1,.3)*np.sin(2*np.pi*r.uniform(.05,.6)*t+r.uniform(0,6.28)) for _ in range(4))
    off=r.uniform(.005,.03); nz=r.uniform(0,.002)
    nc=N//H+1; tt=np.arange(2*H)/FS
    ch=[base[c*H:c*H+2*H]+off*r.normal()+off*r.normal()*tt+nz*r.normal(size=2*H) for c in range(nc)]
    def cross(K):
        x=np.empty(nc*H)
        for c in range(nc):
            x[c*H:c*H+H]=ch[c][:H]
            if c and K:
                w=(np.arange(K)+1)/(K+1); x[c*H:c*H+K]=(1-w)*ch[c-1][H:H+K]+w*ch[c][:K]
        return x[:N]
    raw=cross(0); C={'raw':raw}
    for K in (2,4,8,15): C[f'cross{K}']=cross(K)
    for a in (.7,.5,.35,.2): C[f'ema{a}']=ema(raw,a)
    for fc in (8,5,3,2): C[f'lp{fc}']=lp2(raw,fc)
    U={k:interp(x) for k,x in C.items()}
    U['ZV']=shaper(U['raw'],fh,z,'ZV'); U['ZVD']=shaper(U['raw'],fh,z,'ZVD')
    names=list(U); ideal=interp(base[:N]); s=FI   # 去掉第 1 秒
    vib,dev,m=[],[],{k:[] for k in('jerk','acc','vel','jump','band')}
    for k in names:
        u=U[k]; a=u[::UP]
        vib.append(band_rms(deflection(u,f,z)[s:],.7*f,1.3*f)); dev.append(np.sqrt(np.mean((u-ideal)[s:]**2)))
        a=a[FS:]; m['jerk'].append(np.mean(np.diff(a,3)**2)); m['acc'].append(np.mean(np.diff(a,2)**2)); m['vel'].append(np.mean(np.diff(a)**2))
        d=np.abs(np.diff(a)); m['jump'].append(np.mean(d[H-1::H])); m['band'].append(band_rms(u[s:],.7*fh,1.3*fh)*1.0)
    vib,dev=np.array(vib),np.array(dev); ok=np.where(dev<=1.5*dev[0])[0]
    o=dict(seed=seed,f=f,z=z,n_ok=len(ok),best=names[ok[np.argmin(vib[ok])]],raw_ratio=float(vib[0]/vib[ok].min()),reg={},tau={},pick={})
    for k,v in m.items():
        v=np.array(v); i=ok[np.argmin(v[ok])]; o['reg'][k]=float(vib[i]/vib[ok].min()); o['pick'][k]=names[i]; o['tau'][k]=tau(v,vib)
    return o
if __name__=='__main__':
    a,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    json.dump([run(s) for s in range(a,a+n)],open(out,'w'))
