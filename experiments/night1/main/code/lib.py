import os,json,time,datetime,hashlib,sys
os.environ['HF_HUB_OFFLINE']='1'
import torch,numpy as np
from transformers import AutoModelForCausalLM,AutoTokenizer
torch.set_num_threads(4)
N1='../../night1/'; B='/root/pilot/bank/'
RELS=['NF','PF','RD','HC','CI','RA']
NAME=dict(NF='negative feedback',PF='positive feedback',RD='redundancy',HC='hierarchical control',CI='competitive inhibition',RA='allocation of limited resources')
MODEL=os.environ.get('PILOT_MODEL','Qwen/Qwen3-4B')
START=datetime.datetime.fromisoformat(open('/root/pilot/START').read().strip().replace('Z','+00:00'))
def now(): return datetime.datetime.now(datetime.timezone.utc)
def hours(): return (now()-START).total_seconds()/3600
def load():
    tk=AutoTokenizer.from_pretrained(MODEL); M=AutoModelForCausalLM.from_pretrained(MODEL,dtype=torch.bfloat16).eval(); return tk,M
def items(split=None):
    raw=open(B+'items.json','rb').read()
    lock=B+'items.sha256'
    if os.path.exists(lock): assert hashlib.sha256(raw).hexdigest()==open(lock).read().split()[0],'item bank fingerprint mismatch'
    I=json.loads(raw); return [o for o in I if split is None or o['split']==split]
def sources(): return {(s['rel'],s['domain']):s['text'] for s in json.load(open(B+'sources.json'))}
def hint(o,cond,src):
    if cond=='none': return ''
    if cond=='generic': return 'Before answering, consider analogies from other fields. A principle from another domain may apply here.\n\n'
    if cond=='name': return f'Relevant principle: {NAME[o["rel"]]}.\n\n'
    if cond=='source': return f'Here is a mechanism from {o["source"]}, which may help with the problem below:\n{src[(o["rel"],o["source"])]}\n\n'
def orders(o):
    # base order is a fixed per-item shuffle; the four orders are its rotations
    k=['C','M',*o['others']]; r=np.random.default_rng(int(hashlib.md5(o['id'].encode()).hexdigest()[:8],16)); k=[k[i] for i in r.permutation(4)]
    return [k[i:]+k[:i] for i in range(4)]
def ask(tk,user):
    s=tk.apply_chat_template([{'role':'user','content':user}],tokenize=False,add_generation_prompt=True,enable_thinking=False); return tk(s,add_special_tokens=False).input_ids
def item_prompt(o,ks,wording='A',cond='none',src=None,mask=False):
    stem='[The description of the problem is hidden.]' if mask else o['stem'+wording]
    return hint(o,cond,src)+f'Problem: {stem}\n\nWhich design change best addresses this problem?\n'+''.join(f'{"ABCD"[j]}. {o["opt"][k]}\n' for j,k in enumerate(ks))+'\nAnswer with the letter only.'
class Runner:
    """One computation path for every condition: layers 0..L once, then L+1.. per vector."""
    def __init__(s,tk,M): s.tk,s.M,s.m=tk,M,M.model; s.ab=[tk(x,add_special_tokens=False).input_ids[0] for x in 'ABCD']; s.W=None
    def letters_only(s): s.W=s.M.lm_head.weight[s.ab].float(); return s
    @torch.inference_mode()
    def trunk(s,ids,L):
        x=torch.tensor(ids); h=s.m.embed_tokens(x); s.pos=torch.arange(x.shape[1])[None]; s.pe=s.m.rotary_emb(h,s.pos)
        for l in s.m.layers[:L+1]: h=s._l(l,h)
        return h
    def _l(s,l,h):
        o=l(h,attention_mask=None,position_ids=s.pos,position_embeddings=s.pe); return o[0] if isinstance(o,tuple) else o
    @torch.inference_mode()
    def head(s,h,L,v=None,ret=False):
        if v is not None:
            h=h.clone(); h[:,1:]+=v.to(h.dtype)   # first token carries a massive activation, left untouched
        for l in s.m.layers[L+1:]: h=s._l(l,h)
        z=s.m.norm(h[:,-1:])[:,0].float()
        if s.W is None: return z@s.M.lm_head.weight.float().T
        return z@s.W.T   # only the four letter rows: same arithmetic, no 1.5 GB cast per call
    def letters(s,lg): return (lg if s.W is not None else lg[:,s.ab]).double()
def groups(idl):
    g={}
    for i,x in enumerate(idl): g.setdefault(len(x),[]).append(i)
    return g.values()
def score_orders(R,idl,L,vecs,order_keys):
    """vecs: dict name->tensor or None. Returns name->(4 orders x 4 option logits in key order)"""
    out={n:[None]*len(idl) for n in vecs}
    for g in groups(idl):
        h=R.trunk([idl[i] for i in g],L)
        for n,v in vecs.items():
            lg=R.head(h,L,v); z=R.letters(lg)
            for a,i in enumerate(g): out[n][i]={k:float(z[a,j]) for j,k in enumerate(order_keys[i])}
    return out
def append(path,rec):
    os.makedirs(os.path.dirname(path),exist_ok=True)
    rec['utc']=now().isoformat(timespec='seconds')
    with open(path,'a') as f: f.write(json.dumps(rec)+'\n'); f.flush(); os.fsync(f.fileno())
def done(path,keys):
    if not os.path.exists(path): return set()
    return {tuple(json.loads(l)[k] for k in keys) for l in open(path) if l.strip()}
class Batch:
    """time guard: stop cleanly before 8 min; also refuse past 9h"""
    def __init__(s,step,limit=470): s.t=time.time(); s.step=step; s.limit=limit; s.n=0; s.u0=now().isoformat(timespec='seconds')
    def ok(s): return time.time()-s.t<s.limit and hours()<9
    def end(s,complete):
        append('/root/pilot/logs/timing.jsonl',dict(step=s.step,start=s.u0,seconds=round(time.time()-s.t),units=s.n,complete=complete)); print('BATCH',s.step,'units',s.n,'sec',round(time.time()-s.t),'complete',complete,'elapsed_h',round(hours(),2),flush=True)
def acc(rec): # mean over orders
    return float(np.mean([max(o,key=o.get)=='C' for o in rec]))
def margin(rec): return float(np.mean([o['C']-np.logaddexp.reduce([v for k,v in o.items() if k!='C']) for o in rec]))
