import json,re,sys
name=sys.argv[1]; bank=sys.argv[2]; d=f'../../round2/grading/{name}/'; k=json.load(open(f'key_{name}.json')); g=[json.load(open(d+f'grades_{i}.json')) for i in(1,2)]
D=[a for a in k if g[0][a]['pass']!=g[1][a]['pass']]; T=open(d+'answers.md').read(); X={o['id']:o for o in json.load(open(bank))}
txt={m[1]:m[2].strip() for m in re.finditer(r'\n## (\S+)\n(.*?)(?=\n## |\n\n\n---|\Z)',T,re.S)}
t='# 待裁定的回答\n\n两位评分者意见不同（不告诉你谁怎么判）。按 README.md 的 pass 标准独立判断。\n'; last=None
for a in D:
    o=X[k[a]['id']]
    if o['id']!=last: t+=f"\n---\n# {o['id']}\n**Problem** {o['P']}\n\n**Pass requires** {o['G']}\n\n**Fails if** {o['F']}\n"; last=o['id']
    t+=f"\n## {a}\n{txt[a]}\n"
open(d+'disputed.md','w').write(t); print(len(D),'of',len(k))
