import json,random,hashlib
B='../../round5/'; O=json.load(open(B+'bank/bank5.json'))
r={**json.load(open(B+'review/recheck_A.json')),**json.load(open(B+'review/recheck_B.json'))}
for o in O:
    if o['id'] in r:
        f=r[o['id']]['fix'].strip(); f=f.split('PLAIN CORRESPONDENCE: ')[-1]; a=[x.split('=')[0] for x in f.split('; ')]; b=[x.split('=')[0] for x in o['RP'].split('; ')]; assert a==b,(o['id'],a,b); o['RP']=f; print(o['id'],f)
s=json.dumps(O,ensure_ascii=False,indent=1)
for p in(B+'bank/bank5.json','bank5_final.json'): open(p,'w').write(s)
h=hashlib.sha256(s.encode()).hexdigest(); open(B+'bank/bank5.json.sha256','w').write(h+'\n'); print(len(r),h)
