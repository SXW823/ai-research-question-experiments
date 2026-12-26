from lib import *
import resource
I=json.load(open(B+'items_raw.json')); t=time.time(); tk,M=load(); R=Runner(tk,M); print('load',time.time()-t)
src=sources(); o=I[0]
for rep in range(3):
    for c in ['none','source']:
        ks=orders(o); idl=[ask(tk,item_prompt(o,k,'A',c,src)) for k in ks]; print([len(x) for x in idl])
        t=time.time(); a=score_orders(R,idl,17,{'z':None},ks)['z']; print(c,round(time.time()-t,2),acc(a),round(margin(a),2),flush=True)
t=time.time(); v=torch.randn(M.config.hidden_size); v=v/v.norm()*20
a=score_orders(R,idl,17,{'z':None,'v':v,'v2':-v},ks); print('3 vec',time.time()-t,[round(margin(x),2) for x in a.values()])
with torch.inference_mode(): full=M(torch.tensor(idl[0])[None]).logits[0,-1].float()
print('manual vs hf',[round(float(full[i]),2) for i in R.ab],a['z'][0],ks[0])
print(tk.decode(idl[0])[-300:]); print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
