from lib import *; import vecs
cfg=json.load(open('/root/pilot/logs/INJECT_CONFIG.json')); L=cfg['layer']; ST=cfg['strengths'][:1]; SD=vecs.SD
P='/root/pilot/logs/s3_test.jsonl'; b=Batch('S3_test_exploratory',430); tk,M=load(); R=Runner(tk,M); d=done(P,['id']); ok=True
T=lambda v:torch.tensor(v*cfg['norm'],dtype=torch.float32)   # unit strength; scaled below
REL={r:T(vecs.relvec(L,r)) for r in RELS}; PM={(k,r):T(vecs.relvec(L,r,vecs.permlab(100+k))) for k in range(5) for r in RELS}; RD={k:T(vecs.rand(L,k)) for k in range(3)}; TP={x:T(vecs.topic(L,x)) for x in SD}
KP='/root/pilot/logs/s3_side_effects.json'
if not os.path.exists(KP):
    neutral=["The museum opens at nine and closes at five on weekdays.","She bought two apples, a loaf of bread and some cheese at the market.","The capital of Norway is Oslo, a city by the sea.","Rain fell all night, and by morning the garden path was under water.","To bake the cake, mix flour, sugar and eggs in a large bowl."]
    o={}
    for n,v in [(f'{n}|{a}',v*a) for a in ST for n,v in [('rel_'+r,REL[r]) for r in RELS]+[(f'rand{k}',RD[k]) for k in RD]+[(f'perm{k}',PM[k,'NF']) for k in range(5)]]:
        kl=[];nr=[]
        for t in neutral:
            h=R.trunk([tk(t).input_ids],L); a=R.head(h,L).log_softmax(-1); q=R.head(h,L,v).log_softmax(-1); kl.append(float((a.exp()*(a-q)).sum())); nr.append(float(((h[0,1:].float()+v).norm(dim=-1)/h[0,1:].float().norm(dim=-1)).median()))
        o[n]=dict(kl=float(np.mean(kl)),norm_ratio=float(np.mean(nr)))
    json.dump(o,open(KP,'w'),indent=1)
R.letters_only()
for o in items('test'):
    if (o['id'],) in d: continue
    if not b.ok(): ok=False; break
    ks=orders(o); r=o['rel']; Z={}
    V={**{'rel_'+q:REL[q] for q in RELS},**{f'perm{k}':PM[k,r] for k in range(5)},**{f'rand{k}':RD[k] for k in range(3)},'topic':TP[o['source']]}; V={'none':None,**{f'{n}|{a}':v*a for a in ST for n,v in V.items()}}
    Z.update(score_orders(R,[ask(tk,item_prompt(o,k,'B')) for k in ks],L,V,ks))
    x=score_orders(R,[ask(tk,item_prompt(o,k,'B','name')) for k in ks],L,{'name':None,**{f'name+cor|{a}':REL[r]*a for a in ST}},ks); Z.update(x)
    x=score_orders(R,[ask(tk,item_prompt(o,k,'B',mask=True)) for k in ks],L,{'none':None,**{f'rel_{q}|{a}':REL[q]*a for a in ST[:1] for q in RELS}},ks); Z.update({'mask_'+k:v for k,v in x.items()})
    append(P,dict(id=o['id'],rel=r,z=Z)); b.n+=1
b.end(ok)
