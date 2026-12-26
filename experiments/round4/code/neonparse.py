import json,sys
src,keyf,out=sys.argv[1:4]; K=json.load(open(keyf)); g={}; amb=[]
for l in open(src):
    i,a,s,e,b=l.split(); ids=sorted(q for q in K if K[q]['id']==i); assert (ids[0],ids[-1],len(b))==(f'Q{s}',f'Q{e}',12) and len(ids)==12,i
    g.update({q:c=='1' for q,c in zip(ids,b)}); amb+=[i]*(a=='1')
json.dump(dict(grades=g,ambiguous=amb),open(out,'w')); print(len(g),sum(g.values()))
