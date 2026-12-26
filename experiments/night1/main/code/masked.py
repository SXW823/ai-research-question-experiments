from lib import *
P='/root/pilot/logs/s0_masked_leak.jsonl'; b=Batch('S0_masked'); tk,M=load(); R=Runner(tk,M); d=done(P,['id']); c=True
for o in items():
    if (o['id'],) in d: continue
    if not b.ok(): c=False; break
    ks=orders(o); z=score_orders(R,[ask(tk,item_prompt(o,k,mask=True)) for k in ks],17,{'z':None},ks)['z']; append(P,dict(id=o['id'],z=z)); b.n+=1
b.end(c)
