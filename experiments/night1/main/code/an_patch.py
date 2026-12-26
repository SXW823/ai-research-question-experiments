import json; from stats import *
R=[json.loads(l) for l in open('/root/pilot/logs/s3_planB_patch_test.jsonl')]; assert len({r['id'] for r in R})==len(R)==64
S1={(r['id'],r['cond']):r['z'] for r in map(json.loads,open('/root/pilot/logs/s1_test.jsonl')) if r['wording']=='B'}
K=list(R[0]['z']); out={}
print('none path check vs S1', np.mean([acc(r['z']['none']) for r in R]),np.mean([acc(S1[r['id'],'none']) for r in R]))
for k in K: print(k,'acc',round(np.mean([acc(r['z'][k]) for r in R]),3),'p',round(np.mean([pc(r['z'][k]) for r in R]),3))
c=[k for k in K if k.startswith('correct')][0]; a=[acc(r['z'][c]) for r in R]
for k in K:
    if k!=c: out[k]=paired(a,[acc(r['z'][k]) for r in R]); print('correct -',k,out[k])
for q in('name','source','generic'): out['prompt_'+q]=paired(a,[acc(S1[r['id'],q]) for r in R]); print('correct - prompt',q,out['prompt_'+q])
json.dump(out,open('/root/pilot/logs/s3_planB_patch_stats.json','w'),indent=1)
