import torch,time,json,sys,datetime
from transformers import AutoModelForCausalLM,AutoTokenizer
from transformers.cache_utils import DynamicCache
m='Qwen/Qwen3-4B'; log=open('../../outline/smoke_timing.jsonl','a')
def rec(**k): k.update(model=m,utc=datetime.datetime.utcnow().isoformat(timespec='seconds'),kind='smoke_synthetic_text'); log.write(json.dumps(k)+'\n'); print(k)
t=time.time(); tk=AutoTokenizer.from_pretrained(m); M=AutoModelForCausalLM.from_pretrained(m,dtype=torch.bfloat16).eval(); rec(what='load',s=round(time.time()-t,2))
stem=tk("A motor controller must keep shaft speed constant while the load changes at random. "*13,return_tensors='pt').input_ids[:,:180]
tail=tk("Option: measure the output and act against the deviation. "*12,return_tensors='pt').input_ids[:,:120]
v=torch.randn(M.config.hidden_size).to(torch.bfloat16); v=v/v.float().norm()*10
h=M.model.layers[18].register_forward_hook(lambda mod,i,o:(o[0]+v,)+o[1:] if isinstance(o,tuple) else o+v)
with torch.inference_mode():
    M(stem)
    for k in range(2):
        t=time.time(); c=M(stem,use_cache=True).past_key_values; c.batch_repeat_interleave(4); a=M(tail.repeat(4,1),past_key_values=c,logits_to_keep=1).logits[:,-1]; rec(what='item_4orders_cached_injected',s=round(time.time()-t,2))
    t=time.time(); b=M(torch.cat([stem,tail],1).repeat(4,1),logits_to_keep=1).logits[:,-1]; rec(what='item_4orders_uncached_injected',s=round(time.time()-t,2))
    print('max logit diff cached/uncached',float((a.float()-b.float()).abs().max()),'top1 same',bool((a.argmax(-1)==b.argmax(-1)).all()))
    x=stem[:,:150].repeat(6,1); t=time.time(); M.generate(x,max_new_tokens=24,min_new_tokens=24,do_sample=True); dt=time.time()-t; rec(what='generate_batch6_24tok',s=round(dt,2),tok_per_s=round(144/dt,2))
