import sys; sys.argv=['x','analyze']; exec(open('/root/pilot/planB.py').read())
print('\n=== robustness (post hoc, exploratory) ===')
Q=np.load(O+'q3emb.npz'); T={j['id']:j for j in map(json.loads,open(O+'gen.jsonl'))}; te=~dev
if not os.path.exists(O+'bge_gen.npz'):
    from transformers import AutoModel
    t2=AutoTokenizer.from_pretrained('BAAI/bge-base-en-v1.5'); m2=AutoModel.from_pretrained('BAAI/bge-base-en-v1.5').eval()
    with torch.inference_mode(): X=np.concatenate([torch.nn.functional.normalize(m2(**t2([T[o['id']]['text']],return_tensors='pt')).last_hidden_state[:,0],dim=-1).numpy() for o in I])
    np.savez(O+'bge_gen.npz',q=X)
X=np.load(O+'bge_gen.npz')['q']
E={'qwen3emb_instruct':Q['q']@Q['c'].T,'qwen3emb_proj':proj(Q['q'],Q['c']),'bge_proj':proj(G['q'],G['c']),'generate_then_bge':X@G['c'].T,'generate_then_bge_proj':proj(X,G['c'])}
main=met(S[h])[0]; un=met(S['hidden_prompted'])[0]; ro={}
for k,s in E.items():
    m=met(s); ro[k]=dict(test=[float(x[te].mean()) for x in m],dev=[float(x[dev].mean()) for x in m],main_minus=paired(main[te],m[0][te]),unsup_minus=paired(un[te],m[0][te])); print(k,'dev',np.round(ro[k]['dev'],3),'test',np.round(ro[k]['test'],3),'| main-',{a:np.round(b,3) for a,b in ro[k]['main_minus'].items()},'| hidden_prompted-',np.round(ro[k]['unsup_minus']['diff'],3),round(ro[k]['unsup_minus']['p'],4))
nm=np.array([np.mean([x==o['rel'] for x in T[o['id']]['named']]) for o in I]); ro['model_names_relation']=dict(test=float(nm[te].mean()),dev=float(nm[dev].mean()),main_minus=paired(main[te],nm[te])); print('model picks relation from 6 names',ro['model_names_relation'],{q:round(float(nm[te&(r==q)].mean()),2) for q in RELS})
json.dump(ro,open(O+'robustness.json','w'),indent=1)
for o in I[:4]: print(o['id'],T[o['id']]['text'][:200],T[o['id']]['named'])
json.dump(dict(ids=[o['id'] for o in I],p5={**{k:met(s)[0].tolist() for k,s in S.items()},**{k:met(s)[0].tolist() for k,s in E.items()},'model_names_relation':nm.tolist()}),open(O+'per_item.json','w'))
