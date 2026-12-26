"""Round 3 generation, resumable. python gen3.py CONDS [ids]. Two-step conditions keep step 1 in the conversation; only step 2 is graded."""
import os,sys,json,time,hashlib
os.environ['HF_HUB_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4); N='Qwen/Qwen3-4B'; B=4; K=3; OUT='r3.jsonl'
conds=sys.argv[1].split(','); I=json.load(open('bank3.json')); only=sys.argv[2].split(',') if len(sys.argv)>2 else None
sys.path.insert(0,'.')
FMT='''Propose one engineering solution. Answer in exactly this format, with at most 130 words in total, and describe only the engineering solution itself:
How it works: ...
Why it works: ...
How it meets the restrictions: ...'''
H='The following text may or may not help with the problem below.\n\n'
S1={'selfmap':'Do not solve the problem yet. First pick the four most important elements of the mechanism in the text and state for each one what takes its place in an engineering solution to the problem. Answer with exactly four numbered lines of the form "element of the text = its counterpart in the engineering solution".',
    'selfsum':'Do not solve the problem yet. First pick the four most important elements of the mechanism in the text and state for each one what it does in the text. Answer with exactly four numbered lines of the form "element of the text = what it does in the text".'}
def first(o,c):
    if c in S1: return H+o['S']+'\n\nProblem: '+o['P']+'\n\n'+S1[c]
    h={'source':H+o['S']+'\n\n','map':H+o['S']+'\n\nCorrespondence between the text and the problem: '+o['R']+'\n\n','maponly':'The following notes may or may not help with the problem below.\n\nCorrespondence between a mechanism from another field and the problem: '+o['R']+'\n\n'}[c]
    return h+'Problem: '+o['P']+'\n\n'+FMT
D={(r['id'],r['cond']) for r in map(json.loads,open(OUT))} if os.path.exists(OUT) else set()
todo=[(o,c) for o in I if not only or o['id'] in only for c in conds if (o['id'],c) not in D]
tk=AutoTokenizer.from_pretrained(N,padding_side='left'); M=AutoModelForCausalLM.from_pretrained(N,dtype=torch.bfloat16).eval()
def gen(msgs,n,mx):
    S=[tk.apply_chat_template(m,tokenize=False,add_generation_prompt=True,enable_thinking=False) for m in msgs]; E=tk(S,return_tensors='pt',padding=True,add_special_tokens=False)
    with torch.inference_mode(): G=M.generate(**E,max_new_tokens=mx,do_sample=True,temperature=0.7,top_p=0.8,top_k=20,num_return_sequences=n,pad_token_id=tk.pad_token_id)[:,E.input_ids.shape[1]:]
    return [(tk.decode(g,skip_special_tokens=True),int((g!=tk.pad_token_id).sum())) for g in G]
todo.sort(key=lambda x:(x[1] in S1)); i=0
while i<len(todo):
    two=todo[i][1] in S1; b=[x for x in todo[i:i+B] if (x[1] in S1)==two]; i+=len(b); t=time.time()
    torch.manual_seed(int(hashlib.md5(('r3'+'|'.join(o['id']+c for o,c in b)).encode()).hexdigest()[:8],16)); m=[[{'role':'user','content':first(o,c)}] for o,c in b]
    if two:
        a=gen(m,K,200); m=[m[j//K]+[{'role':'assistant','content':a[j][0]},{'role':'user','content':'Now solve the problem. '+FMT}] for j in range(len(b)*K)]; g=gen(m,1,260)
    else: a=None; g=gen(m,K,260)
    with open(OUT,'a') as f:
        for j,(x,L) in enumerate(g):
            o,c=b[j//K]; f.write(json.dumps(dict(id=o['id'],cond=c,k=j%K,text=x,ntok=L,cut=L>=260,step1=a[j][0] if a else None,utc=time.strftime('%FT%TZ',time.gmtime())))+'\n')
        f.flush(); os.fsync(f.fileno())
    print(i,len(todo),round(time.time()-t),'s',flush=True)
print('done')
