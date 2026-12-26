"""Resumable free-text generation. python gen.py BANK OUT CONDS [limit_s]"""
import os,sys,json,time,random,hashlib
os.environ['HF_HUB_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4)
bank,out,conds=sys.argv[1],sys.argv[2],sys.argv[3].split(','); limit=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
MODEL=os.environ.get('MODEL','Qwen/Qwen3-4B'); B=int(os.environ.get('B','4')); MAXN=260
lock=bank+'.sha256'
if os.path.exists(lock): assert hashlib.sha256(open(bank,'rb').read()).hexdigest()==open(lock).read().split()[0],'bank changed'
I=json.load(open(bank))
FMT='''Propose one engineering solution. Answer in exactly this format, with at most 130 words in total, and describe only the engineering solution itself:
How it works: ...
Why it works: ...
How it meets the restrictions: ...'''
def prompt(o,c):
    t={'none':None,'wrong':o.get('wrong'),'source':o['S'],'list':o.get('list'),'map':o['S']}[c]
    h='' if t is None else ('The following text may or may not help with the problem below.\n\n'+t+'\n\n')
    if c=='map': h+='Correspondence between the text and the problem: '+o['R']+'\n\n'
    return h+'Problem: '+o['P']+'\n\n'+FMT
def done():
    if not os.path.exists(out): return set()
    return {(r['id'],r['cond'],r['k']) for r in map(json.loads,open(out))}
if __name__=='__main__':
    D=done(); K=3
    todo=[(o,c) for o in I for c in conds if not all((o['id'],c,k) in D for k in range(K))]
    # order: item-major so that conditions are interleaved in time
    tk=AutoTokenizer.from_pretrained(MODEL,padding_side='left'); M=AutoModelForCausalLM.from_pretrained(MODEL,dtype=torch.bfloat16).eval()
    t0=time.time(); n=0
    for a in range(0,len(todo),B):
        if time.time()-t0>limit: break
        b=todo[a:a+B]
        S=[tk.apply_chat_template([{'role':'user','content':prompt(o,c)}],tokenize=False,add_generation_prompt=True,enable_thinking=False) for o,c in b]
        E=tk(S,return_tensors='pt',padding=True,add_special_tokens=False)
        seed=int(hashlib.md5((MODEL+'|'.join(o['id']+c for o,c in b)).encode()).hexdigest()[:8],16); torch.manual_seed(seed)
        t=time.time()
        with torch.inference_mode(): G=M.generate(**E,max_new_tokens=MAXN,do_sample=True,temperature=0.7,top_p=0.8,top_k=20,num_return_sequences=K,pad_token_id=tk.pad_token_id)
        G=G[:,E.input_ids.shape[1]:]; dt=time.time()-t
        with open(out,'a') as f:
            for i,(o,c) in enumerate(b):
                for k in range(K):
                    if (o['id'],c,k) in D: continue
                    g=G[i*K+k]; L=int((g!=tk.pad_token_id).sum())
                    f.write(json.dumps(dict(id=o['id'],cond=c,k=k,model=MODEL,seed=seed,text=tk.decode(g,skip_special_tokens=True),ntok=L,cut=L>=MAXN,sec=round(dt/len(b)/K,1),utc=time.strftime('%FT%TZ',time.gmtime())))+'\n'); n+=1
            f.flush(); os.fsync(f.fileno())
        print(a+len(b),len(todo),round(dt),'s',flush=True)
    print('done',n,round(time.time()-t0))
