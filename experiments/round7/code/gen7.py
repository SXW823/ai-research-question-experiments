"""Round 7 generation, resumable. python gen7.py STAGE. Stage lists: 4 ways to list parts. Stage sols: solutions from source only / own lists. Stage key: solutions from the reference key parts."""
import os,sys,json,time,hashlib,random,re
os.environ['HF_HUB_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4); N='Qwen/Qwen3-4B'; K=3; NB=24; OUT=os.environ.get('OUT','r7.jsonl'); stage=sys.argv[1]
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
I=[o for o in json.load(open('bank5.json')) if not only or o['id'] in only]
FMT='''Propose one engineering solution. Answer in exactly this format, with at most 130 words in total, and describe only the engineering solution itself:
How it works: ...
Why it works: ...
How it meets the restrictions: ...'''
LST='List the four most essential parts of one concrete engineering solution to the problem. Each part must be a specific thing, material, arrangement, action or rule that someone could build or carry out, not a goal, a requirement or a restatement of the problem. Answer with exactly four numbered lines, each a short phrase of at most 12 words.'
H='The following text may or may not help with the problem below.\n\n'
S1={'abs':'Do not solve the problem yet. First state the key mechanism in the text in general terms, without the names of the things in the text: what is done and why it works. Use at most 60 words.',
    'ana':'Do not solve the problem yet. First analyze the problem in general terms, without proposing a solution: what must be achieved and what makes it difficult. Use at most 60 words.'}
def rows(): return [json.loads(l) for l in open(OUT)] if os.path.exists(OUT) else []
def clean(t):
    L=[re.sub(r'^\s*(?:\d+[.)]|[-*])\s*','',x).replace('**','').strip().rstrip('.;') for x in t.strip().split('\n') if x.strip()]
    return [x for x in L if x][:4]
OLD={(r['id'],r['cond'],r['k']):(r['step1'],r['step1_ntok']) for r in map(json.loads,open('r7_v1.jsonl')) if r['step1']}  # step 1 texts do not depend on the list prompt, reused from the first run
R=rows(); D={(r['id'],r['cond'],r['k']) for r in R}; todo=[]
for o in I:
    src=H+o['S']+'\n\n'; P='Problem: '+o['P']+'\n\n'
    for k in range(K):
        if stage=='lists':
            todo+=[(o['id'],'L_none',k,P+LST,None),(o['id'],'L_src',k,src+P+LST,None)]+[(o['id'],'L_'+c,k,src+P+S1[c],'Now do this. '+LST) for c in S1]
        else:
            q={}
            if stage=='sols':
                q['source']=None
                for c in('src','abs'):
                    m=[r for r in R if (r['id'],r['cond'],r['k'])==(o['id'],'L_'+c,k)]; assert m,('list missing',o['id'],c,k); q['self_'+c]=clean(m[0]['text'])
            else: q['key']=json.load(open('key_parts.json'))[o['id']]
            for c,p in q.items():
                if p: p=p[:]; random.Random(f"{o['id']}{c}{k}").shuffle(p); a='Possible elements of an engineering solution, in random order: '+'; '.join(p)+'\n\n'
                else: a=''
                todo.append((o['id'],c,k,src+a+P+FMT,None))
todo=[t for t in todo if t[:3] not in D]
todo.sort(key=lambda t:(t[4] is not None,I.index(next(o for o in I if o['id']==t[0]))//16,t[1],len(t[3])))
tk=AutoTokenizer.from_pretrained(N,padding_side='left'); M=AutoModelForCausalLM.from_pretrained(N,dtype=torch.bfloat16).eval()
def gen(msgs,mx):
    S=[tk.apply_chat_template(m,tokenize=False,add_generation_prompt=True,enable_thinking=False) for m in msgs]; E=tk(S,return_tensors='pt',padding=True,add_special_tokens=False)
    with torch.inference_mode(): G=M.generate(**E,max_new_tokens=mx,do_sample=True,temperature=0.7,top_p=0.8,top_k=20,pad_token_id=tk.pad_token_id)[:,E.input_ids.shape[1]:]
    return [(tk.decode(g,skip_special_tokens=True),int((g!=tk.pad_token_id).sum())) for g in G]
i=0
while i<len(todo):
    two=todo[i][4] is not None; b=[x for x in todo[i:i+NB] if (x[4] is not None)==two]; i+=len(b); t=time.time()
    torch.manual_seed(int(hashlib.md5(('r7'+'|'.join(x[0]+x[1]+str(x[2]) for x in b)).encode()).hexdigest()[:8],16)); m=[[{'role':'user','content':x[3]}] for x in b]; a=None; mx=100 if stage=='lists' else 260
    if two: a=[OLD[x[0],x[1],x[2]] for x in b]; m=[m[j]+[{'role':'assistant','content':a[j][0]},{'role':'user','content':b[j][4]}] for j in range(len(b))]
    g=gen(m,mx)
    with open(OUT,'a') as f:
        for j,(x,L) in enumerate(g): f.write(json.dumps(dict(id=b[j][0],cond=b[j][1],k=b[j][2],text=x,ntok=L,cut=L>=mx,step1=a[j][0] if a else None,step1_ntok=a[j][1] if a else None,prompt=b[j][3],utc=time.strftime('%FT%TZ',time.gmtime())))+'\n')
        f.flush(); os.fsync(f.fileno())
    print(stage,i,len(todo),round(time.time()-t),'s',flush=True)
print('done',stage)
