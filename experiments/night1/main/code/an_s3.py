import json,sys,numpy as np; from stats import *
# optional: an_s3.py ID1,ID2  -> recompute without rejected items
drop=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set(); LOG=globals().get('LOG','/root/pilot/logs/')
I={o['id']:o for o in json.load(open('/root/pilot/bank/items.json'))}
R=[r for r in map(json.loads,open(LOG+'s3_test.jsonl')) if r['id'] not in drop]; assert len({r['id'] for r in R})==len(R); print('items',len(R))
import os
if os.path.exists(LOG+'s3_test_fill.jsonl'):
    FL={r['id']:r['z'] for r in map(json.loads,open(LOG+'s3_test_fill.jsonl'))}
    for r in R: r['z'].update({k:v for k,v in FL.get(r['id'],{}).items() if k.endswith('|0.3')})
RL=['NF','PF','RD','HC','CI','RA']; lo=lambda z,k:float(np.mean([o[k]-np.logaddexp.reduce([v for q,v in o.items() if q!=k]) for o in z])); out={}
A=lambda f,k:np.array([f(r['z'][k]) for r in R])
avg=lambda f,ks:np.mean([A(f,k) for k in ks],0)
oth=lambda f,a:np.array([np.mean([f(r['z'][f'rel_{q}|{a}']) for q in RL if q!=r['rel']]) for r in R]); cor=lambda f,a,p='':np.array([f(r['z'][f'{p}rel_{r["rel"]}|{a}']) for r in R])
base=A(acc,'none'); print('none',base.mean().round(3),'name',A(acc,'name').mean().round(3))
for a in (0.5,0.3):
    if not all(f'topic|{a}' in r['z'] for r in R): print('strength',a,'incomplete, no conclusion'); continue
    C=cor(acc,a); G=dict(none=base,perm=avg(acc,[f'perm{k}|{a}' for k in range(5)]),rand=avg(acc,[f'rand{k}|{a}' for k in range(3)]),other=oth(acc,a),topic=A(acc,f'topic|{a}'),name=A(acc,'name'))
    v=verdict(base,C,G['perm'],G['rand'],G['other']); e=dict(acc={'correct':float(C.mean()),**{k:float(x.mean()) for k,x in G.items()},'name+correct':float(A(acc,f'name+cor|{a}').mean())},main=v,vs_topic=paired(C,G['topic']),vs_name=paired(C,G['name']),combo_vs_name=paired(A(acc,f'name+cor|{a}'),G['name']))
    e['prob']=dict(none=float(A(pc,'none').mean()),correct=float(cor(pc,a).mean()),perm=float(avg(pc,[f'perm{k}|{a}' for k in range(5)]).mean()),rand=float(avg(pc,[f'rand{k}|{a}' for k in range(3)]).mean()),other=float(oth(pc,a).mean()))
    e['C_vs_M_shift']=paired([np.mean([x['C']-x['M'] for x in r['z'][f'rel_{r["rel"]}|{a}']])-np.mean([x['C']-x['M'] for x in r['z']['none']]) for r in R],np.zeros(len(R)))
    def sens(p=''):
        x=[lo(r['z'][f'{p}rel_{r["rel"]}|{a}'],'C')-lo(r['z'][p+'none'],'C') for r in R]; y=[np.mean([lo(r['z'][f'{p}rel_{q}|{a}'],q)-lo(r['z'][p+'none'],q) for q in I[r['id']]['others']]) for r in R]; return dict(lift_when_correct=float(np.mean(x)),lift_when_distractor=float(np.mean(y)),**paired(x,y))
    e['sensitivity']=sens()
    if all(f'mask_rel_NF|{a}' in r['z'] for r in R):
        e['mask_sensitivity']=sens('mask_'); e['mask']=dict(none=float(A(acc,'mask_none').mean()),correct=float(cor(acc,a,'mask_').mean()),diff=paired(cor(acc,a,'mask_'),A(acc,'mask_none')))
    e['by_rel']={q:dict(none=float(base[[r['rel']==q for r in R]].mean()),correct=float(C[[r['rel']==q for r in R]].mean())) for q in RL}
    e['by_difficulty']={q:dict(n=sum(I[r['id']]['difficulty']==q for r in R),none=float(base[[I[r['id']]['difficulty']==q for r in R]].mean()),correct=float(C[[I[r['id']]['difficulty']==q for r in R]].mean())) for q in 'LMH' if any(I[r['id']]['difficulty']==q for r in R)}
    out[str(a)]=e; print('\n== strength',a); print(json.dumps(e,indent=0,default=float))
if not drop: json.dump(out,open(LOG+'s3_stats.json','w'),indent=1)
