import json,random,hashlib
B='../../round5/bank/'; O=json.load(open('./bank4.json')); L={l[:3]:l[4:].rstrip('\n').split('|') for l in open(B+'plain_rhs.txt')}; rng=random.Random(5)
for o in O:
    q=[x.split('=') for x in o['R'].split('; ')]; p=L[o['id']]; assert len(p)==4
    o['RP']='; '.join(a+'='+b for (a,_),b in zip(q,p)); r=[b for _,b in q]; rng.shuffle(r); o['parts']='; '.join(r)
s=json.dumps(O,ensure_ascii=False,indent=1); open(B+'bank5.json','w').write(s); open('./bank5.json','w').write(s); open(B+'bank5.json.sha256','w').write(hashlib.sha256(s.encode()).hexdigest()+'\n')
for h,x in(('A',O[:40]),('B',O[40:])):
    open(f'../../round5/review/plain_{h}.md','w').write('\n\n'.join(f"## {o['id']}\nPROBLEM: {o['P']}\nSOURCE TEXT: {o['S']}\nPASS CRITERIA: {o['G']}\nPLAIN CORRESPONDENCE: {o['RP']}" for o in x))
