import json,numpy as np,warnings; warnings.filterwarnings('ignore')
from sklearn.linear_model import LogisticRegression as LR
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer,CountVectorizer
B='/root/pilot/bank/'; A=np.load('/root/pilot/logs/act.npy').astype('float64')
P=json.load(open(B+'passages.json')); Mi=json.load(open(B+'mislead.json'))
y=np.array([p['rel'] for p in P]); dom=np.array([p['domain'] for p in P]); sc=np.array([p['scene'] for p in P]); tx=np.array([p['text'] for p in P]); ym=np.array([m['rel'] for m in Mi]); lu=np.array([m['lure'] for m in Mi]); tm=[m['text'] for m in Mi]
D=list(dict.fromkeys(dom)); H=A[:180]; HM=A[180:210]; Cs=[.001,.01,.1,1]
def dense(X):
    # work in the span of the training rows: identical ridge solution, much smaller matrices
    def f(tr,te,c,Xte=None):
        s=StandardScaler().fit(X[tr]); a=s.transform(X[tr]); b=s.transform(X[te] if Xte is None else Xte); U,S,V=np.linalg.svd(a,full_matrices=False); k=S>1e-6; a,b=a@V[k].T,b@V[k].T
        z=np.sqrt(X.shape[1]); return LR(C=c,max_iter=500).fit(a/z*10,y[tr]).predict(b/z*10)
    return f
def text(mk):
    def f(tr,te,c,Xte=None):
        v=mk(); a=v.fit_transform(tx[tr]); b=v.transform(tx[te] if Xte is None else Xte); return LR(C=c*1000,max_iter=1000).fit(a,y[tr]).predict(b)
    return f
layers=list(range(4,37,4))
M={'hidden':{L:dense(H[:,L]) for L in layers},'embedding':{0:dense(H[:,0])},
 'word_tfidf':{0:text(lambda:TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True))},'word_count':{0:text(lambda:TfidfVectorizer(use_idf=False,norm='l2'))},'char_ngram':{0:text(lambda:TfidfVectorizer(analyzer='char_wb',ngram_range=(2,5),sublinear_tf=True))}}
res={}
for name,fs in M.items():
    pred=np.empty(180,dtype='<U2'); fold={}
    for d in D:
        te=np.where(dom==d)[0]; tr=np.where(dom!=d)[0]; best=(-1,)
        for L,f in fs.items():
            for c in Cs:
                s=np.mean([np.mean(f(tr[dom[tr]!=e],tr[dom[tr]==e],c)==y[tr[dom[tr]==e]]) for e in D if e!=d])
                if s>best[0]: best=(s,L,c)
        pred[te]=fs[best[1]](tr,te,best[2]); fold[d]=dict(acc=float(np.mean(pred[te]==y[te])),n=len(te),layer=int(best[1]),C=best[2],inner=float(best[0]))
    al=np.arange(180); b=max(((np.mean([np.mean(f(al[dom!=e],al[dom==e],c)==y[dom==e]) for e in D]),L,c) for L,f in fs.items() for c in Cs))
    pm=fs[b[1]](al,None,b[2],HM[:,b[1]] if name in('hidden','embedding') else tm)
    res[name]=dict(mean=float(np.mean(pred==y)),folds=fold,pred=pred.tolist(),mislead_structure=float(np.mean(pm==ym)),mislead_lure=float(np.mean(pm==lu)),mislead_pred=pm.tolist(),per_rel={r:float(np.mean(pred[y==r]==r)) for r in dict.fromkeys(y)})
    print(name,round(res[name]['mean'],3),{d:(round(v['acc'],3),v['layer']) for d,v in fold.items()},'mislead struct/lure',round(res[name]['mislead_structure'],2),round(res[name]['mislead_lure'],2),flush=True)
bs=max((k for k in res if k!='hidden'),key=lambda k:res[k]['mean']); a=np.array(res['hidden']['pred'])==y; b=np.array(res[bs]['pred'])==y; S=np.unique(sc+dom); g=np.random.default_rng(1); idx=[np.where(sc+dom==s)[0] for s in S]; df=np.array([(a[i].astype(int)-b[i]).mean() for i in idx])
bo=[df[g.integers(0,30,30)].mean() for _ in range(10000)]
res['summary']=dict(best_baseline=bs,gain=float(df.mean()),ci=[float(x) for x in np.percentile(bo,[2.5,97.5])],passed=bool(df.mean()>=.10)); print(res['summary'])
res['layer_curve_exploratory']={L:float(np.mean([np.mean(M['hidden'][L](np.where(dom!=d)[0],np.where(dom==d)[0],.01)==y[dom==d]) for d in D])) for L in layers}; print(res['layer_curve_exploratory'])
json.dump(res,open('/root/pilot/logs/s2_results.json','w'),indent=1)
