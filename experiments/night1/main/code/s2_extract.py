from lib import *
import resource
b=Batch('S2_extract'); tk,M=load(); T=[]
for n in ['passages','mislead','sources']: T+=[(n,i,x['text']) for i,x in enumerate(json.load(open(B+n+'.json')))]
A=[]
with torch.inference_mode():
    for n,i,t in T:
        h=M(torch.tensor([tk(t).input_ids]),output_hidden_states=True,logits_to_keep=1).hidden_states
        A.append(torch.stack([x[0,1:].float().mean(0) for x in h]).numpy()); b.n+=1
np.save('/root/pilot/logs/act.npy',np.stack(A).astype('float32')); json.dump([(n,i) for n,i,_ in T],open('/root/pilot/logs/act_index.json','w'))
b.end(True)
