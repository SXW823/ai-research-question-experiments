import json; from stats import *; import collections
G=collections.defaultdict(list)
for l in open('/root/pilot/logs/s3_dev.jsonl'): r=json.loads(l); G[r['L'],r['a']].append(r['z'])
S={}
for k,v in sorted(G.items()):
    m=lambda f,q:np.mean([f(z[q]) for z in v]); pm=(m(pc,'perm0')+m(pc,'perm1'))/2; S[k]=m(pc,'cor')-pm
    print(k,len(v),'none',round(m(acc,'none'),3),'cor',round(m(acc,'cor'),3),'perm',round((m(acc,'perm0')+m(acc,'perm1'))/2,3),'| p cor-none',round(m(pc,'cor')-m(pc,'none'),3),'cor-perm',round(S[k],3))
print(sorted(S.items(),key=lambda x:-x[1])[:4])
