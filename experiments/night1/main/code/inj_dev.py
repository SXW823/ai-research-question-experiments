from lib import *; import vecs,sys
P='/root/pilot/logs/s3_dev.jsonl'; b=Batch('S3_dev'); tk,M=load(); R=Runner(tk,M); ok=True; I=items('dev')
NF='/root/pilot/logs/layer_norms.json'; LS=[8,12,16,20,24,28]
if not os.path.exists(NF):
    N={L:[] for L in LS}
    with torch.inference_mode():
        for o in I[:12]:
            h=M(torch.tensor([ask(tk,item_prompt(o,orders(o)[0],'A'))]),output_hidden_states=True,logits_to_keep=1).hidden_states
            for L in LS: N[L].append(float(h[L+1][0,1:].float().norm(dim=-1).median()))
    json.dump({L:float(np.median(v)) for L,v in N.items()},open(NF,'w'))
N={int(k):v for k,v in json.load(open(NF)).items()}; print('norms',N)
grid=json.loads(sys.argv[1]); PL=[vecs.permlab(k) for k in range(2)]; d=done(P,['id','L','a'])
for o in I:
    ks=orders(o); idl=[ask(tk,item_prompt(o,k,'A')) for k in ks]
    for L,al in grid:
        todo=[a for a in al if (o['id'],L,a) not in d]
        if not todo: continue
        if not b.ok(): ok=False; break
        V={}
        for a in todo:
            s=a*N[L]; V[f'cor|{a}']=vecs.relvec(L,o['rel'])*s
            for k in range(2): V[f'perm{k}|{a}']=vecs.relvec(L,o['rel'],PL[k])*s
        z=score_orders(R,idl,L,{'none':None,**{n:torch.tensor(v,dtype=torch.float32) for n,v in V.items()}},ks)
        for a in todo: append(P,dict(id=o['id'],L=L,a=a,z={'none':z['none'],**{n.split('|')[0]:x for n,x in z.items() if n.endswith(f'|{a}')}}))
        b.n+=1
    if not ok: break
b.end(ok)
