"""python adjpack7.py A|B : disputed units only, original verdicts not shown."""
import json,sys,os,re
w=sys.argv[1]; d={'A':'lists','B':'solutions'}[w]; G=f'../../round7/grading/{d}/'; O=f'../../round7/adjudication/{d}/'; os.makedirs(O,exist_ok=True); D=json.load(open(f'disputed7{w}.json')); K=json.load(open(f'key7{w}.json')); out=open(G+'rule.md').read()
for u in sorted({K[a]['id'] for a in D}):
    t=open(G+f'prompts/{u}.txt').read(); t=t[t.index('\nItem id: '):]; h=t[t.index('\n\n')+2:]; first=h.index('\n=== Q'); head=h[:first].replace('--- LISTS ---',''); B=dict(re.findall(r'=== (Q\d+) ===\n(.*?)(?=\n=== Q|\n--- STATEMENTS|\Z)',h[first:],re.S))
    out+=f'\n\n---\n# {u}\n'+head.strip()+'\n'
    for a in D:
        if K[a]['id']==u: out+=f"\n=== {a} ({'statement' if K[a]['cond']=='M_abs' else 'list' if w=='A' else 'answer'}) ===\n{B[a].strip()}\n"
open(O+'disputed.md','w').write(out)
fmt={'A':'清单：{"parts":[1,3],"feasible":true,"note":"一句理由"}；做法陈述：{"right":true,"note":"一句理由"}','B':'{"pass":true,"other":false,"note":"一句理由"}'}[w]
open(O+'README.md','w').write(f"""# 裁定说明\n只读本文件夹的 disputed.md（{len(D)} 份）：两位评分者判得不同。先读开头的规则，再逐份独立判断（不会告诉你原来谁判了什么）。不读项目里其他文件，不用脚本判分，不开子代理。\n结果写同文件夹的 adjudication.json，以编号为键，每份的格式是 {fmt}，编号要齐全。完成后通知派活的串，并说明可能影响独立性的情况。\n""")
print(len(D))
