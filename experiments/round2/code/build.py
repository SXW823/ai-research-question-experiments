import sys,json,hashlib
sys.path.insert(0,'.'); from parse import load
SWAP={('dev.txt','A'):[(10,9),(7,8)],('dev.txt','C'):[(11,10)]}  # 0-based pairs whose irrelevant texts are exchanged after review
O=load(sys.argv[1]); out=sys.argv[2]
for f in 'AC':
    X=[o for o in O if o['fam']==f]; n=len(X)
    m={i:(i+5)%n for i in range(n)}
    for a,b in SWAP.get((sys.argv[1].split('/')[-1],f),[]): m[a],m[b]=m[b],m[a]
    for i,o in enumerate(X): assert m[i]!=i; o['wrong_id']=X[m[i]]['id']; o['wrong']=X[m[i]]['S']
json.dump(O,open(out,'w'),indent=1); print(len(O),hashlib.sha256(open(out,'rb').read()).hexdigest())
