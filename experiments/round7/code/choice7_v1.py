"""Recognition test. Pick the right parts list. 4-way (correct option in each position once) and pairwise (both orders). Contexts: source+problem, problem only, options only. Answer = most probable option letter."""
import os,json,random,time
os.environ['HF_HUB_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4); N='Qwen/Qwen3-4B'; OUT='c7.jsonl'
I=json.load(open('bank5.json')); W=json.load(open('wrong7.json')); H='The following text may or may not help with the problem below.\n\n'
D={tuple(r['key']) for r in map(json.loads,open(OUT))} if os.path.exists(OUT) else set(); todo=[]
for o in I:
    u=o['id']; rng=random.Random('c7'+u); sh=lambda p:'; '.join(rng.sample(p,len(p))); good=sh(o['parts'].split('; ')); bad=[sh(x) for x in W[u]]
    sets=[]; b=bad[:]; rng.shuffle(b)
    for r in range(4): x=b[:]; x.insert(r,good); sets.append((f'4way{r}',x,r))
    for i,x in enumerate(bad): sets+= [(f'pair{i}a',[good,x],0),(f'pair{i}b',[x,good],1)]
    for c in('src','prob','opt'):
        ctx={'src':H+o['S']+'\n\nProblem: '+o['P']+'\n\n','prob':'Problem: '+o['P']+'\n\n','opt':''}[c]
        ask='Which list of elements belongs to an engineering solution that really solves the problem within its restrictions?' if c!='opt' else 'Each list gives the elements of an engineering solution to the same problem, which is not shown. Only one of the solutions really works. Which one is most likely?'
        for n,x,g in sets:
            L='ABCD'[:len(x)]
            if (u,c,n) not in D: todo.append(((u,c,n),ctx+ask+'\n'+'\n'.join(f'{l}. {t}' for l,t in zip(L,x))+'\n\nAnswer with one letter only.',len(x),g))
todo.sort(key=lambda t:len(t[1]))
tk=AutoTokenizer.from_pretrained(N,padding_side='left'); M=AutoModelForCausalLM.from_pretrained(N,dtype=torch.bfloat16).eval(); ids=[tk.encode(l,add_special_tokens=False)[0] for l in 'ABCD']
for i in range(0,len(todo),16):
    b=todo[i:i+16]; t=time.time(); S=[tk.apply_chat_template([{'role':'user','content':x[1]}],tokenize=False,add_generation_prompt=True,enable_thinking=False) for x in b]; E=tk(S,return_tensors='pt',padding=True,add_special_tokens=False)
    with torch.inference_mode(): g=M(**E,logits_to_keep=1).logits[:,-1].float()
    with open(OUT,'a') as f:
        for x,l in zip(b,g):
            q=l[ids[:x[2]]]; f.write(json.dumps(dict(key=x[0],pick=int(q.argmax()),gold=x[3],logits=[round(float(v),3) for v in q],top_is_letter=int(l.argmax()) in ids[:x[2]]))+'\n')
    if i%160==0: print(i,len(todo),round(time.time()-t,1),flush=True)
print('done choice')
