"""Two separate tasks in fresh contexts: source choice (4 rotations, letter logits) and role mapping (greedy, one answer)."""
import os,json,sys
os.environ['HF_HUB_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4); N='Qwen/Qwen3-4B'
X=json.load(open('test_A_r3.json')); S={o['id']:o['S'] for o in X}
tk=AutoTokenizer.from_pretrained(N,padding_side='left'); M=AutoModelForCausalLM.from_pretrained(N,dtype=torch.bfloat16).eval()
T=lambda u:tk.apply_chat_template([{'role':'user','content':u}],tokenize=False,add_generation_prompt=True,enable_thinking=False)
def rd(p): return [json.loads(l) for l in open(p)] if os.path.exists(p) else []
def wr(p,r):
    with open(p,'a') as f: f.write(json.dumps(r)+'\n'); f.flush(); os.fsync(f.fileno())
ab=[tk(c,add_special_tokens=False).input_ids[0] for c in 'ABCD']
D={r['id'] for r in rd('r3_choice.jsonl')}
for o in X:
    if o['id'] in D: continue
    P=[]
    for r in range(4):
        L=o['list_ids'][r:]+o['list_ids'][:r]
        P.append((L,T('Problem: '+o['P']+'\n\nWhich of the following texts describes a mechanism that is most useful for solving the problem?\n\n'+'\n\n'.join(f'{"ABCD"[i]}. {S[x]}' for i,x in enumerate(L))+'\n\nAnswer with the letter only.')))
    E=tk([p for _,p in P],return_tensors='pt',padding=True,add_special_tokens=False)
    with torch.inference_mode(): z=M(**E,logits_to_keep=1).logits[:,-1][:,ab].float()
    m={x:sum(float(z[i][P[i][0].index(x)]-z[i].mean()) for i in range(4))/4 for x in o['list_ids']}
    wr('r3_choice.jsonl',dict(id=o['id'],each=[P[i][0][int(z[i].argmax())]==o['id'] for i in range(4)],avg_right=max(m,key=m.get)==o['id'],scores=m)); print(o['id'],flush=True)
D={r['id'] for r in rd('r3_map.jsonl')}; todo=[o for o in X if o['id'] not in D]
for a in range(0,len(todo),8):
    b=todo[a:a+8]; U=[]
    for o in b:
        left=[p.split('=')[0].strip() for p in o['R'].split(';')]
        U.append(T('Text: '+o['S']+'\n\nProblem: '+o['P']+'\n\nThe mechanism in the text can be used to solve the problem. For each element of the text listed below, state in a few words what takes its place in an engineering solution to the problem.\n\n'+'\n'.join(f'{i+1}. {x} = ?' for i,x in enumerate(left))+'\n\nAnswer with one numbered line per element.'))
    E=tk(U,return_tensors='pt',padding=True,add_special_tokens=False)
    with torch.inference_mode(): G=M.generate(**E,max_new_tokens=200,do_sample=False,temperature=None,top_p=None,top_k=None,pad_token_id=tk.pad_token_id)
    for o,g in zip(b,G[:,E.input_ids.shape[1]:]): wr('r3_map.jsonl',dict(id=o['id'],text=tk.decode(g,skip_special_tokens=True),ref=o['R']))
    print('map',a+len(b),flush=True)
