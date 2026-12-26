import torch,time,sys,resource
from transformers import AutoModelForCausalLM,AutoTokenizer
m=sys.argv[1]; t=time.time()
tk=AutoTokenizer.from_pretrained(m); M=AutoModelForCausalLM.from_pretrained(m,dtype=torch.bfloat16).eval()
print(m,'load',round(time.time()-t,1),'layers',len(M.model.layers))
txt=("A motor controller must keep shaft speed constant while the load changes at random. "*22)
ids=tk(txt,return_tensors='pt').input_ids[:,:300]; b=ids.repeat(4,1)
with torch.inference_mode():
    M(ids)
    t=time.time(); o=M(b,output_hidden_states=True); dt=time.time()-t
    print('4x300 tok forward s',round(dt,2),'per item',round(dt/4,2))
    base=o.logits[0,-1].float().log_softmax(-1)
    L=len(M.model.layers)//2; h=o.hidden_states[L+1][0]; v=torch.randn(h.shape[-1]); v=(v/v.norm()*h.float().norm(dim=-1).median()*.2).to(h.dtype)
    def hook(mod,i,out): return (out[0]+v,)+out[1:] if isinstance(out,tuple) else out+v
    H=M.model.layers[L].register_forward_hook(hook); q=M(ids).logits[0,-1].float().log_softmax(-1); H.remove()
    print('hook max logprob change',float((q-base).abs().max()))
    t=time.time(); M.generate(ids[:,:100],max_new_tokens=24,min_new_tokens=24,do_sample=False); print('gen tok/s',round(24/(time.time()-t),2))
print('peak GB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1))
