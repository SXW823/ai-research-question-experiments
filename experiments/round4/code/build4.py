"""Build bank4.json: 80 items + deranged correspondence (same pairs, right halves permuted, none in place)."""
import sys,json,random,hashlib,itertools
sys.path.insert(0,'.'); from parse import load
B='../../round4/bank/'; O=[]
for p in sys.argv[2:]: O+=load(p)
assert len({o['id'] for o in O})==len(O); rng=random.Random(20261224)
DR=[p for p in itertools.permutations(range(4)) if all(i!=x for i,x in enumerate(p))]
try: ov=json.load(open(B+'perm_override.json'))
except FileNotFoundError: ov={}
W=lambda s:len(s.split())
for o in O:
    q=[x.split('=') for x in o['R'].split('; ')]; assert len(q)==4 and all(len(x)==2 for x in q),(o['id'],q)
    d=rng.choice(DR); d=ov.get(o['id'],d); o['perm']=list(d); o['RX']='; '.join(q[i][0]+'='+q[d[i]][1] for i in range(4))
s=json.dumps(O,ensure_ascii=False,indent=1); open(sys.argv[1],'w').write(s)
open(sys.argv[1]+'.sha256','w').write(hashlib.sha256(s.encode()).hexdigest()+'\n')
for k in 'PSGR': v=[W(o[k]) for o in O]; print(k,min(v),sum(v)/len(v),max(v))
print(len(O),hashlib.sha256(s.encode()).hexdigest())
