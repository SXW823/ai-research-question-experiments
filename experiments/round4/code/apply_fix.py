"""Apply both reviewers' replacement texts to the draft; write bank/fixed.txt, perm_override.json and recheck files."""
import json,re,sys
sys.path.insert(0,'.'); from parse import load
B='../../round4/'; O=[o for i in(1,2,3,4) for o in load(B+f'bank/draft_{i}.txt')]; D={o['id']:o for o in O}
r={**json.load(open(B+'review/A/step2_review.json')),**json.load(open(B+'review/B/step2_review.json'))}; ov={}; log=[]
for k in sorted(r):
    if not r[k]['fix'].strip(): continue
    parts=re.split(r'(?:^|\n)(?:\[替换 ([^\]]+)\] |Replace (SHUFFLED CORRESPONDENCE|[PSGFR]) with: )',r[k]['fix'])
    assert parts[0].strip()=='',(k,parts[0]); sh=None
    for i in range(1,len(parts),3):
        f=parts[i] or parts[i+1]; t=parts[i+2].strip().replace('\n',' ')
        if f[0]=='S' and len(f)>1: sh=t
        else: assert f in 'PSGFR',(k,f); D[k][f]=t; log.append((k,f))
    if sh:
        q=[x.split('=') for x in D[k]['R'].split('; ')]; z=[x.split('=') for x in sh.split('; ')]
        assert [a for a,_ in q]==[a for a,_ in z],(k,q,z); R=[b for _,b in q]; p=[R.index(b) for _,b in z]
        assert sorted(p)==[0,1,2,3] and all(i!=x for i,x in enumerate(p)),k; ov[k]=p; log.append((k,'RX'))
open(B+'bank/fixed.txt','w').write('\n'.join('#%s|%s\n'%(o['id'],o['mech'])+'\n'.join(f'{f}: {o[f]}' for f in 'PSGFR') for o in O)+'\n')
json.dump(ov,open(B+'bank/perm_override.json','w')); print(len({a for a,_ in log}),len(ov),sum(f in 'PSGFR' for _,f in log))
json.dump(log,open(B+'bank/changes.json','w'))
