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
PRE='The correct answer is **'   # the model opens with this phrase by itself; the letter is read right after it
import sys
tk=AutoTokenizer.from_pretrained(N); M=AutoModelForCausalLM.from_pretrained(N,dtype=torch.bfloat16).eval(); ids=[tk.encode(l,add_special_tokens=False)[0] for l in 'ABCD']
def enc(p): return tk(tk.apply_chat_template([{'role':'user','content':p}],tokenize=False,add_generation_prompt=True,enable_thinking=False)+PRE,add_special_tokens=False).input_ids
def score(T):   # shared prefix computed once
    n=0
    while all(n<len(t)-1 and t[n]==T[0][n] for t in T): n+=1
    L=max(len(t) for t in T)-n; X=torch.full((len(T),L),tk.pad_token_id); A=torch.zeros((len(T),n+L),dtype=torch.long); A[:,:n]=1
    for j,t in enumerate(T): X[j,:len(t)-n]=torch.tensor(t[n:]); A[j,n:len(t)]=1
    with torch.inference_mode():
        c=M.model(input_ids=torch.tensor([T[0][:n]]),use_cache=True).past_key_values; c.batch_repeat_interleave(len(T))
        h=M.model(input_ids=X,attention_mask=A,position_ids=torch.arange(n,n+L)[None].expand(len(T),-1),past_key_values=c,use_cache=True).last_hidden_state
        return M.lm_head(h[torch.arange(len(T)),torch.tensor([len(t)-n-1 for t in T])]).float()
G={}
for t in todo: G.setdefault(t[0][:2],[]).append(t)
if len(sys.argv)>1:   # check cached scoring against plain scoring
    for k in list(G)[:2]:
        T=[enc(x[1]) for x in G[k]]; a=score(T)
        for j in(0,7):
            with torch.inference_mode(): b=M(input_ids=torch.tensor([T[j]]),logits_to_keep=1).logits[0,-1].float()
            print(k,j,[round(float(v),2) for v in a[j][ids]],[round(float(v),2) for v in b[ids]],'top',repr(tk.decode([int(b.argmax())])))
    sys.exit()
t0=time.time()
for z,(k,b) in enumerate(G.items()):
    g=score([enc(x[1]) for x in b])
    with open(OUT,'a') as f:
        for x,l in zip(b,g): q=l[ids[:x[2]]]; f.write(json.dumps(dict(key=x[0],pick=int(q.argmax()),gold=x[3],logits=[round(float(v),3) for v in q],top_is_letter=int(l.argmax()) in ids[:x[2]]))+'\n')
    if z%10==0: print('choice',z,len(G),round(time.time()-t0),flush=True)
print('done choice')
