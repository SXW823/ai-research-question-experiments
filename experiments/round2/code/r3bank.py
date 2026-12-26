"""R3 bank: written before any R2 grade exists. Adds the 4-candidate list (one useful) to the locked items."""
import json,random,hashlib
X=json.load(open('test_A.json')); S={o['id']:o['S'] for o in X}; rng=random.Random(33)
for i,o in enumerate(X):
    d=[X[(i+j)%40]['id'] for j in (7,22,31)]; assert o['id'] not in d and len(set(d))==3
    L=[o['id']]+d; rng.shuffle(L); o['list_ids']=L; o['list_pos']=L.index(o['id'])
    o['list']='\n\n'.join(f'Text {k+1}: {S[x]}' for k,x in enumerate(L))
json.dump(X,open('test_A_r3.json','w'),indent=1); from collections import Counter; print(Counter(o['list_pos'] for o in X))
