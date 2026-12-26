from lib import *; import sys
SD=['neuroscience','immunology','ecology','economics']; Pa=[p for p in json.load(open(B+'passages.json')) if p['domain'] in SD]; y=np.array([p['rel'] for p in Pa]); D=np.array([p['domain'] for p in Pa])
O='/root/pilot/planB/'
if sys.argv[1]=='extract':
    b=Batch('planB_extract'); tk,M=load(); I=items(); LS=list(range(0,37,4))
    def f(t,suf):
        with torch.inference_mode():
            h=M(torch.tensor([tk(t).input_ids]),output_hidden_states=True,logits_to_keep=1).hidden_states; m=np.stack([h[L][0,1:].float().mean(0).numpy() for L in LS])
            h=M(torch.tensor([ask(tk,t+'\n\n'+suf)]),output_hidden_states=True,logits_to_keep=1).hidden_states; return m,np.stack([h[L][0,-1].float().numpy() for L in LS])
    q=[f(o['stemA'],'In one phrase, which general mechanism would solve this problem?') for o in I]; c=[f(p['text'],'In one phrase, which general mechanism does this describe?') for p in Pa]
    b.n=len(q)+len(c); np.savez(O+'acts.npz',qm=[a[0] for a in q],ql=[a[1] for a in q],cm=[a[0] for a in c],cl=[a[1] for a in c]); b.end(True); del M
    os.environ['HF_HUB_OFFLINE']='1'
    from transformers import AutoModel
    t2=AutoTokenizer.from_pretrained('BAAI/bge-base-en-v1.5'); m2=AutoModel.from_pretrained('BAAI/bge-base-en-v1.5').eval()
    def e(T): 
        with torch.inference_mode(): return np.concatenate([torch.nn.functional.normalize(m2(**t2(T[i:i+16],padding=True,return_tensors='pt')).last_hidden_state[:,0],dim=-1).numpy() for i in range(0,len(T),16)])
    np.savez(O+'bge.npz',q=e(['Represent this sentence for searching relevant passages: '+o['stemA'] for o in I]),c=e([p['text'] for p in Pa])); print('bge ok'); sys.exit()
from stats import paired
from sklearn.feature_extraction.text import TfidfVectorizer
I=items(); r=np.array([o['rel'] for o in I]); dev=np.array([o['split']=='dev' for o in I]); Z=np.load(O+'acts.npz'); G=np.load(O+'bge.npz'); LS=list(range(0,37,4))
n=lambda X:X/np.linalg.norm(X,axis=-1,keepdims=True)
def cos(q,c): m=c.mean(0); return n(q-q[dev].mean(0))@n(c-m).T     # queries centred on dev queries only
def proj(q,c):
    V=np.stack([np.mean([c[(D==d)&(y==k)].mean(0)-c[(D==d)&(y!=k)].mean(0) for d in SD],0) for k in RELS]); Q=np.linalg.svd(V,full_matrices=False)[2][:5]
    return cos(q@Q.T,c@Q.T)
v=TfidfVectorizer(stop_words='english',sublinear_tf=True).fit([p['text'] for p in Pa]+[o['stemA'] for o in I if o['split']=='dev'])
S={'tfidf':(v.transform([o['stemA'] for o in I])@v.transform([p['text'] for p in Pa]).T).toarray(),'bge':G['q']@G['c'].T,'embedding':cos(Z['qm'][:,0],Z['cm'][:,0])}
def met(s):
    k=np.argsort(-s,1); p5=(y[k[:,:5]]==r[:,None]).mean(1); p1=(y[k[:,0]]==r).astype(float); rs=np.stack([s[:,y==q].mean(1) for q in RELS],1); rs=rs-rs[dev].mean(0); return p5,p1,(np.array(RELS)[rs.argmax(1)]==r).astype(float)
F={}
for nm,(a,b,fn) in dict(hidden_mean=('qm','cm',cos),hidden_prompted=('ql','cl',cos),relation_proj_mean=('qm','cm',proj),relation_proj_prompted=('ql','cl',proj)).items():
    sc={L:met(fn(Z[a][:,i],Z[b][:,i]))[0][dev].mean() for i,L in enumerate(LS) if L}; L=max(sc,key=sc.get); F[nm]=L; S[nm]=fn(Z[a][:,LS.index(L)],Z[b][:,LS.index(L)]); print(nm,'dev-chosen layer',L,{k:round(float(x),2) for k,x in sc.items()})
res={k:dict(layer=F.get(k),dev=[float(x[dev].mean()) for x in met(s)],test=[float(x[~dev].mean()) for x in met(s)]) for k,s in S.items()}
for k,x in res.items(): print(k,'dev P@5/P@1/rel',np.round(x['dev'],3),'test',np.round(x['test'],3))
hs=[k for k in S if k not in('tfidf','bge','embedding')]; h=max(hs,key=lambda k:res[k]['dev'][0]); t=max(('tfidf','bge','embedding'),key=lambda k:res[k]['test'][0])
c=paired(met(S[h])[0][~dev],met(S[t])[0][~dev]); ch=paired(met(S[h])[0][~dev],np.full((~dev).sum(),1/6)); res['main']=dict(method=h,chosen_on='dev',rival=t,vs_rival=c,vs_chance=ch,passed=c['diff']>=.10 and c['p']<.05,per_rel={q:float(met(S[h])[0][(~dev)&(r==q)].mean()) for q in RELS}); print(res['main']); json.dump(res,open(O+'results.json','w'),indent=1)
