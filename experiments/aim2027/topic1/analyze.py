"""用法: python analyze.py check|run <数据目录> <输出.json>"""
import sys, json, glob, numpy as np
FS=50; UP=20; FI=FS*UP; IDX=[i for i in range(14) if i not in (6,13)]
def plan_blend(ch,h,K):          # 递归交叉淡化: 新块前 K 步与旧计划混合
    n=len(ch); p=ch[0].copy(); out=[p[:h]]
    for c in range(1,n):
        old=p[h:]; p=ch[c].copy(); k=min(K,len(old)); w=((np.arange(k)+1)/(k+1))[:,None]; p[:k]=(1-w)*old[:k]+w*p[:k]; out.append(p[:h])
    return np.concatenate(out)
def ensemble(ch,h,m):            # 重叠动作块按 exp(-m*i) 加权, i=0 为最旧
    n,L=ch.shape[:2]; out=np.empty((n*h,ch.shape[2]))
    for t in range(n*h):
        cs=[c for c in range(n) if c*h<=t<c*h+L]; w=np.exp(-m*np.arange(len(cs))); w/=w.sum(); out[t]=sum(a*ch[c,t-c*h] for a,c in zip(w,cs))
    return out
def ema(x,a):
    y=x.copy()
    for i in range(1,len(x)): y[i]=a*x[i]+(1-a)*y[i-1]
    return y
def lp2(x,fc):
    K=np.tan(np.pi*fc/FS); n=1/(1+np.sqrt(2)*K+K*K); b=K*K*n; a1=2*(K*K-1)*n; a2=(1-np.sqrt(2)*K+K*K)*n; y=np.repeat(x[:1],len(x),0).copy()
    for i in range(2,len(x)): y[i]=b*(x[i]+2*x[i-1]+x[i-2])-a1*y[i-1]-a2*y[i-2]
    return y
def up(x): t=np.arange((len(x)-1)*UP+1)/UP; return np.stack([np.interp(t,np.arange(len(x)),x[:,j]) for j in range(x.shape[1])],1)
def shaper(u,f,z,kind):
    k=np.exp(-z*np.pi/np.sqrt(1-z*z)); d=int(round(FI/(2*f*np.sqrt(1-z*z)))); A=np.array([1,k] if kind=='ZV' else [1,2*k,k*k]); A/=A.sum()
    o=d*(len(A)-1); pad=np.concatenate([np.repeat(u[:1],o,0),u]); return sum(a*pad[o-i*d:o-i*d+len(u)] for i,a in enumerate(A))
def defl(u,f,z):
    P=3*FI; r=np.linspace(0,1,P)[:,None]; v=np.concatenate([np.repeat(u[:1],P,0),u,u[-1:]*(1-r)+u[:1]*r])-u[0]; s=2j*np.pi*np.fft.rfftfreq(len(v),1/FI)[:,None]; w=2*np.pi*f
    return np.fft.irfft(np.fft.rfft(v,axis=0)*(-s*s/(s*s+2*z*w*s+w*w)),len(v),axis=0)[P:P+len(u)]
def band(x,a,b):
    x=(x-x.mean(0))*np.hanning(len(x))[:,None]; X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/FI); return float(np.sqrt((np.abs(X[(f>=a)&(f<=b)])**2).sum())/len(x))
def td(u,f,z,sub=4):
    w=2*np.pi*f;hh=1/FI/sub;A=np.array([[0,1],[-w*w,-2*z*w]]);M=np.linalg.inv(np.eye(2)-hh/2*A);a=M@(np.eye(2)+hh/2*A);b=M@np.array([0,w*w*hh]);x=np.stack([u[0],0*u[0]]);out=[0*u[0]]
    for i in range(len(u)-1):
        for k in range(sub): m=(k+.5)/sub; x=a@x+b[:,None]*((1-m)*u[i]+m*u[i+1])
        out.append(x[0]-u[i+1])
    return np.array(out)
def adev(x,raw):                 # 平移对齐后的偏差
    best=1e9
    for s in range(0,26): d=x[FS+s:]-raw[FS:len(raw)-s]; best=min(best,float(np.sqrt((d**2).mean())))
    return best
def episode(ch,h,seed):
    r=np.random.default_rng(seed); f,z,fh=r.uniform(4,20),r.uniform(.01,.05),r.uniform(.9,1.1); fh*=f
    ch=ch[:,:,IDX].astype(float); L=ch.shape[1]-h; raw=ch[:,:h].reshape(-1,12); C={'raw':raw}
    if L>0:
        for K in (4,12,35,L): C[f'cross{K}']=plan_blend(ch,h,K)
        for m in (-1.5,-.5,0.,.5): C[f'ens{m}']=ensemble(ch,h,m)
    for a in (.7,.5,.3,.15): C[f'ema{a}']=ema(raw,a)
    for fc in (10,6,3.5,2): C[f'lp{fc}']=lp2(raw,fc)
    U={k:up(x) for k,x in C.items()}
    for k in ('ZV','ZVD'): U[k]=shaper(U['raw'],fh,z,k)
    res={}
    for k,u in U.items():
        a=u[::UP][FS:]; d=np.diff(a,axis=0); j=[i for i in range(h-1-FS%h,len(d),h)]
        res[k]=dict(vib=band(defl(u,f,z)[FI:],.7*f,1.3*f),dev=adev(u[::UP],raw),jerk=float((np.diff(a,3,axis=0)**2).sum(1).mean()),acc=float((np.diff(a,2,axis=0)**2).sum(1).mean()),vel=float((d**2).sum(1).mean()),jump=float(np.linalg.norm(d[j],axis=1).mean()) if j else 0.,band=band(u[FI:],.7*fh,1.3*fh))
    return dict(f=f,z=z,res=res)
def load(d,task,h):
    F=[np.load(p) for p in sorted(glob.glob(f'{d}/{task}_h{h}_*.npz'))]; return np.concatenate([x['chunks'] for x in F]),np.concatenate([x['reward'] for x in F])
def regret(eps,shp):
    R={k:[] for k in('jerk','acc','vel','jump','band')};best=[];pick=[];rr=[];T=[]
    for e in eps:
        N=[k for k in e['res'] if shp or k[:2]!='ZV']; g=lambda q:np.array([e['res'][k][q] for k in N]); dv=g('dev'); ok=np.where(dv<=np.median(dv[1:]))[0]; v=g('vib'); b=v[ok].min(); best.append(N[ok[v[ok].argmin()]]); rr.append(v[0]/b)
        for q in R: i=ok[g(q)[ok].argmin()]; R[q].append(v[i]/b); pick.append(N[i]) if q=='jerk' else None
        i,j=np.triu_indices(len(ok),1); T.append(np.mean(np.sign(g('jerk')[ok][i]-g('jerk')[ok][j])*np.sign(v[ok][i]-v[ok][j])))
    return R,best,pick,rr,T
def ci(x): r=np.random.default_rng(1); x=np.log(np.maximum(x,1e-12)); b=np.exp(x[r.integers(0,len(x),(10000,len(x)))].mean(1)); return '%.3f [%.3f, %.3f]'%(np.exp(x.mean()),*np.percentile(b,[2.5,97.5]))
if __name__=='__main__':
    import collections
    if sys.argv[1]=='check':
        print('零输入振动',band(defl(np.ones((8000,2)),8,.02),5,11)); ch=np.load(sys.argv[2])['chunks'][0]; u=up(ch[:,:int(sys.argv[3]),IDX].reshape(-1,12).astype(float))
        for f in (4.5,9,19): a,b=[band(x[FI:],.7*f,1.3*f) for x in (defl(u,f,.02),td(u,f,.02))]; print('频域/时域-1 = %.4f'%(a/b-1))
        x=plan_blend(ch.astype(float),int(sys.argv[3]),0)-ch[:,:int(sys.argv[3])].reshape(-1,14); print('K=0 应等于原始',abs(x).max()); e=episode(ch,int(sys.argv[3]),0); print({k:{q:float('%.3g'%w) for q,w in v.items()} for k,v in e['res'].items()}); sys.exit()
    out={}
    for task in ('transfer_cube','insertion'):
        for h in (25,50,100):
            ch,rw=load(sys.argv[2],task,h); eps=[episode(c,h,7000+i) for i,c in enumerate(ch)]; out[f'{task}_{h}']=eps
            print('\n##',task,'h',h,'n',len(eps),'成功率 %.2f'%(rw.max(1)==4).mean())
            for shp in (False,True):
                R,best,pick,rr,T=regret(eps,shp); print(' 含整形' if shp else ' 主要(不含整形)','raw/最好',ci(rr),'jerk tau %.2f'%np.mean(T)); [print('   ',k,ci(v)) for k,v in R.items()]
                print('    最好',collections.Counter(best).most_common(6)); print('    jerk选',collections.Counter(pick).most_common(6))
    json.dump(out,open(sys.argv[3],'w'))
