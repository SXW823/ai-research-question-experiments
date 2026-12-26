from lib import *; import vecs
tk,M=load(); R=Runner(tk,M).letters_only(); o=items('dev')[0]; ks=orders(o); idl=[ask(tk,item_prompt(o,k,'A')) for k in ks]
V=[torch.tensor(vecs.relvec(12,r)*12,dtype=torch.float32) for r in RELS[:4]]
h=R.trunk(idl,12); R.head(h,12,V[0])
t=time.time(); a=torch.cat([R.head(h,12,v) for v in V]); print('4x4',time.time()-t)
@torch.inference_mode()
def big():
    H=torch.cat([h]*4).clone(); 
    for i,v in enumerate(V): H[4*i:4*i+4,1:]+=v.to(H.dtype)
    return R.head(H,12)
t=time.time(); b=big(); print('16',time.time()-t,'max diff',float((a-b).abs().max()))
