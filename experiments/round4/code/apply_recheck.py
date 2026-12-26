import json,re,sys
sys.path.insert(0,'.'); from parse import load
B='../../round4/'; O=load(B+'bank/fixed.txt'); D={o['id']:o for o in O}; ov=json.load(open(B+'bank/perm_override.json'))
r={**json.load(open(B+'review/A/recheck.json')),**json.load(open(B+'review/B/recheck.json'))}
for k,v in r.items():
    parts=re.split(r'(?:^|\n)Replace (SHUFFLED CORRESPONDENCE|[PSGFR]) with: ',v['fix']); assert not parts[0].strip()
    for f,t in zip(parts[1::2],parts[2::2]):
        t=t.strip().replace('\n',' '); print(k,f,'|',t[:900])
        if f[0:2]!='SH': D[k][f]=t; continue
        q=[x.split('=') for x in D[k]['R'].split('; ')]; z=[x.split('=') for x in t.split('; ')]; assert [a for a,_ in q]==[a for a,_ in z]
        p=[[b for _,b in q].index(b) for _,b in z]; assert sorted(p)==[0,1,2,3] and all(i!=x for i,x in enumerate(p)); ov[k]=p
open(B+'bank/final.txt','w').write('\n'.join('#%s|%s\n'%(o['id'],o['mech'])+'\n'.join(f'{f}: {o[f]}' for f in 'PSGFR') for o in O)+'\n'); json.dump(ov,open(B+'bank/perm_override.json','w'))
