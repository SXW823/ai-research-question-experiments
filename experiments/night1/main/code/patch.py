from lib import *
import sys
split=sys.argv[1]; W='A' if split=='dev' else 'B'; P=f'/root/pilot/logs/s3_planB_patch_{split}.jsonl'
if split=='test': cfg=json.load(open('/root/pilot/logs/PATCH_CONFIG.json')); CF=[tuple(cfg['config'])]
else: CF=[(L,s) for L in (10,16,22) for s in ('last','suffix')]
b=Batch('S3_planB_patch_'+split); tk,M=load(); R=Runner(tk,M); src=sources(); d=done(P,['id']); ok=True
def wrong(o): r=o['others'][int(o['id'][2:])%2]; return dict(o,rel=r)
@torch.inference_mode()
def trace(idl,layers):
    x=torch.tensor(idl); h=R.m.embed_tokens(x); R.pos=torch.arange(x.shape[1])[None]; R.pe=R.m.rotary_emb(h,R.pos); o={}
    for i,l in enumerate(R.m.layers[:max(layers)+1]):
        h=R._l(l,h)
        if i in layers: o[i]=h
    return o
for o in items(split):
    if (o['id'],) in d: continue
    if not b.ok(): ok=False; break
    ks=orders(o); base=[ask(tk,item_prompt(o,k,W)) for k in ks]; LS=sorted({c[0] for c in CF}); n=len(base[0]); assert len({len(x) for x in base})==1
    out={}; S={}
    conds={'correct':(o,'source'),'wrong_rel':(wrong(o),'source')}
    if split=='test': conds['generic']=(o,'generic')
    for c,(oo,q) in conds.items():
        idl=[ask(tk,hint(oo,q,src)+item_prompt(o,k,W)) for k in ks]; m=0
        while m<n and all(a[-1-m]==z[-1-m] for a,z in zip(idl,base)): m+=1
        S[c]=(trace(idl,LS),m)
    B0=trace(base,LS)
    lt=lambda lg:[{k:float(z[j]) for j,k in enumerate(kk)} for z,kk in zip(R.letters(lg),ks)]
    out['none']=lt(R.head(B0[LS[0]],LS[0]))
    for L,s in CF:
        for c,(T,m) in S.items():
            h=B0[L].clone(); w=1 if s=='last' else m; h[:,-w:]=T[L][:,-w:]; out[f'{c}|{L}|{s}']=lt(R.head(h,L))
    append(P,dict(id=o['id'],z=out)); b.n+=1
b.end(ok)
