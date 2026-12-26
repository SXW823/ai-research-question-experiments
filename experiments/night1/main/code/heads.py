from lib import *
b=Batch('S2_planB_heads'); tk,M=load(); c=M.config; nh=c.num_attention_heads; hd=c.head_dim; buf={}
for i,l in enumerate(M.model.layers): l.self_attn.o_proj.register_forward_pre_hook(lambda m,a,i=i: buf.__setitem__(i,a[0][0,1:].float().mean(0)))
P=json.load(open(B+'passages.json')); Mi=json.load(open(B+'mislead.json')); A=[]
with torch.inference_mode():
    for x in P+Mi:
        M(torch.tensor([tk(x['text']).input_ids]),logits_to_keep=1); A.append(torch.stack([buf[i].view(nh,hd) for i in range(len(buf))]).numpy()); b.n+=1
A=np.stack(A); np.save('/root/pilot/logs/heads.npy',A.astype('float32')); b.end(True); del M
from sklearn.linear_model import LogisticRegression as LR
y=np.array([p['rel'] for p in P]); D=np.array([p['domain'] for p in P]); ds=list(dict.fromkeys(D)); H=A[:180].reshape(180,-1,hd); HM=A[180:].reshape(30,-1,hd); ym=np.array([m['rel'] for m in Mi]); lu=np.array([m['lure'] for m in Mi])
def rsa(tr):
    X=H[tr]-0; 
    for d in set(D[tr]): X[D[tr]==d]-=X[D[tr]==d].mean(0)
    X=X/np.linalg.norm(X,axis=-1,keepdims=True); S=np.einsum('ihd,jhd->hij',X,X); cr=D[tr][:,None]!=D[tr][None]; sm=y[tr][:,None]==y[tr][None]
    return S[:,cr&sm].mean(1)-S[:,cr&~sm].mean(1)
def fit(tr,X): 
    s=rsa(tr); k=np.argsort(-s)[:20]; f=lambda Z:(Z[:,k]/np.linalg.norm(Z[:,k],axis=-1,keepdims=True)).reshape(len(Z),-1); m=f(H[tr]).mean(0)
    return LR(C=10,max_iter=1000).fit(f(H[tr])-m,y[tr]).predict(f(X)-m),k
o={}; al=np.arange(180)
for d in ds: te=D==d; p,k=fit(al[~te],H[te]); o[d]=float((p==y[te]).mean())
p,k=fit(al,HM); r=dict(folds=o,mean=float(np.mean(list(o.values()))),mislead_structure=float((p==ym).mean()),mislead_lure=float((p==lu).mean()),heads=[(int(i//nh),int(i%nh)) for i in k]); print(r); json.dump(r,open('/root/pilot/logs/s2_planB_heads.json','w'))
