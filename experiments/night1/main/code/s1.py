from lib import *
import sys
# usage: s1.py dev|test   (test: wording A and B, all four prompt conditions, once)
split=sys.argv[1]; P=f'/root/pilot/logs/s1_{split}.jsonl'; K=f'/root/pilot/logs/s1_check_{split}.jsonl'
if split=='test': assert os.path.exists(B+'items.sha256') and os.path.exists('/root/pilot/logs/S1_DEV_DECISION.json'),'lock and dev decision first'
b=Batch('S1_'+split); tk,M=load(); R=Runner(tk,M); src=sources(); d=done(P,['id','wording','cond']); c=True
J=[(o,w,q) for w in 'AB' for o in items(split) for q in ['none','source','name','generic']]
for o,w,q in J:
    if (o['id'],w,q) in d: continue
    if not b.ok(): c=False; break
    ks=orders(o); z=score_orders(R,[ask(tk,item_prompt(o,k,w,q,src)) for k in ks],17,{'z':None},ks)['z']
    append(P,dict(id=o['id'],rel=o['rel'],wording=w,cond=q,z=z)); b.n+=1
if c:
    d=done(K,['key']); from srcq import Q
    T=[(o['id'],o['check']['q'],[o['check']['right'],o['check']['wrong']]) for o in items(split)]
    if split=='dev': T+=[('SRC_'+'_'.join(k),q,[r,*w]) for k,(q,r,w) in Q.items()]
    for k,q,op in T:
        if (k,) in d: continue
        if not b.ok(): c=False; break
        n=len(op); rot=[list(range(n))[i:]+list(range(n))[:i] for i in range(n)]
        idl=[ask(tk,f'Question: {q}\n'+''.join(f'{"ABCD"[j]}. {op[x]}\n' for j,x in enumerate(r))+'\nAnswer with the letter only.') for r in rot]
        z=score_orders(R,idl,17,{'z':None},rot)['z']; append(K,dict(key=k,acc=float(np.mean([max(o,key=o.get)==0 for o in z])))) ; b.n+=1
b.end(c)
