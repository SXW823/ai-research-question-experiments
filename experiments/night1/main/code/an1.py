import json,sys,numpy as np,collections
split=sys.argv[1]
R=[json.loads(l) for l in open(f'/root/pilot/logs/s1_{split}.jsonl')]
acc=lambda z:np.mean([max(o,key=o.get)=='C' for o in z]); mar=lambda z:np.mean([o['C']-np.logaddexp.reduce([v for k,v in o.items() if k!='C']) for o in z])
T={(r['id'],r['wording'],r['cond']):r['z'] for r in R}; ids=sorted({r['id'] for r in R})
for w in 'AB':
    for c in ['none','generic','name','source']:
        z=[T[i,w,c] for i in ids if (i,w,c) in T]
        if z: print(w,c,len(z),'acc',round(np.mean([acc(x) for x in z]),3),'margin',round(np.mean([mar(x) for x in z]),2),'M picked',round(np.mean([np.mean([max(o,key=o.get)=='M' for o in x]) for x in z]),3),{q:round(np.mean([acc(T[i,w,c]) for i in ids if i[:2]==q]),2) for q in ['NF','PF','RD','HC','CI','RA']})
try:
    K=[json.loads(l) for l in open(f'/root/pilot/logs/s1_check_{split}.jsonl')]
    print('target check',np.mean([k['acc'] for k in K if k['key'][:3]!='SRC']),'fail',[k['key'] for k in K if k['acc']<1 and k['key'][:3]!='SRC']); print('source check',[(k['key'],k['acc']) for k in K if k['key'][:3]=='SRC' and k['acc']<1])
except FileNotFoundError: pass
