from lib import *; O='/root/pilot/planB/'
SD=['neuroscience','immunology','ecology','economics']; Pa=[p for p in json.load(open(B+'passages.json')) if p['domain'] in SD]; I=items()
from transformers import AutoModel
def last(T,tk,m):
    o=[]
    with torch.inference_mode():
        for t in T: o.append(torch.nn.functional.normalize(m(**tk(t,return_tensors='pt')).last_hidden_state[0,-1].float(),dim=0).numpy())
    return np.stack(o)
if not os.path.exists(O+'q3emb.npz'):
    b=Batch('planB_robust_q3emb'); t=AutoTokenizer.from_pretrained('Qwen/Qwen3-Embedding-0.6B'); m=AutoModel.from_pretrained('Qwen/Qwen3-Embedding-0.6B',dtype=torch.float32).eval()
    print('last tok',t.convert_ids_to_tokens(t('a').input_ids))
    ins='Instruct: Given an engineering problem, retrieve a passage from another field that describes the general mechanism that would solve it\nQuery:'
    np.savez(O+'q3emb.npz',q=last([ins+o['stemA'] for o in I],t,m),c=last([p['text'] for p in Pa],t,m)); b.n=240; b.end(True); del m
G=O+'gen.jsonl'; d=done(G,['id']); b=Batch('planB_robust_generate'); tk,M=load(); ok=True; R=Runner(tk,M).letters_only(); g=np.random.default_rng(4)
for o in I:
    if (o['id'],) in d: continue
    if not b.ok(): ok=False; break
    ids=torch.tensor([ask(tk,o['stemA']+'\n\nIn one short sentence, describe the general mechanism that would solve this problem, without mentioning the equipment.')])
    with torch.inference_mode(): x=M.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=40,do_sample=False)
    pr=[]
    for k in range(6):   # six cyclic orders of the six relation names
        rr=RELS[k:]+RELS[:k]; u=o['stemA']+'\n\nWhich general mechanism would solve this problem?\n'+''.join(f'{"ABCDEF"[j]}. {NAME[q]}\n' for j,q in enumerate(rr))+'\nAnswer with the letter only.'
        with torch.inference_mode(): lg=M(torch.tensor([ask(tk,u)]),logits_to_keep=1).logits[0,-1].float()
        L=[tk(c,add_special_tokens=False).input_ids[0] for c in 'ABCDEF']; pr.append(rr[int(lg[L].argmax())])
    append(G,dict(id=o['id'],text=tk.decode(x[0,ids.shape[1]:],skip_special_tokens=True),named=pr)); b.n+=1
b.end(ok)
