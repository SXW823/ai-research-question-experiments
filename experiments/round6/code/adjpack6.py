import json,re,os
B='../../round6/'; D=set(json.load(open('disputed6.json'))); s=open(B+'grading/rule.txt').read(); os.makedirs(B+'adjudication',exist_ok=True); n=0
for p in(1,2,3,4):
    for sec in open(B+f'grading/answers_{p}.md').read().split('\n\n---\n')[1:]:
        head,*ans=re.split(r'\n=== (Q\d+) ===\n',sec); a=[(q,t) for q,t in zip(ans[::2],ans[1::2]) if q in D]
        if a: s+='\n\n---\n'+head+''.join(f'\n=== {q} ===\n{t.strip()}\n' for q,t in a); n+=len(a)
open(B+'adjudication/disputed.md','w').write('# Disputed answers\n\n'+s)
open(B+'adjudication/README.md','w').write(open('../../round4/adjudication/README.md').read()); print(n)
