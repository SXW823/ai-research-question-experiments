"""python pack.py BANK RAW NAME : blind packet for graders + key kept locally"""
import json,sys,random,os,re
bank,raw,name=sys.argv[1:4]; I=json.load(open(bank)); R=[json.loads(l) for l in open(raw)]
rng=random.Random(20261223+len(name)); d=f'../../round2/grading/{name}/'; os.makedirs(d,exist_ok=True)
order=I[:]; rng.shuffle(order); key={}; t=''; n=0
for o in order:
    t+=f"\n\n---\n# 题 {o['id']}\n**Problem** {o['P']}\n\n**Pass requires** {o['G']}\n\n**Fails if** {o['F']}\n\n**Target mechanism, for reference** {re.split(r'[;(]',o['G'])[0]}\n"
    rs=[r for r in R if r['id']==o['id']]; rng.shuffle(rs)
    for r in rs:
        n+=1; a=f'{name}-{n:03d}'; key[a]=dict(id=r['id'],cond=r['cond'],k=r['k'])
        t+=f"\n## {a}\n{r['text'].strip()}\n"
open(d+'answers.md','w').write(t); json.dump(key,open(f'./key_{name}.json','w'))
open(d+'README.md','w').write(f'''# 盲评说明（{name}）

只读本文件夹的 answers.md，不读项目其他材料，也不看另一位评分者的结果。共 {len(I)} 题、{n} 份回答，由一个小语言模型在不同提示下写成，顺序已打乱。请逐份人工判断，不要用脚本或关键词判分。

每份回答给出：
- pass：true/false。方案必须真的达到题目目标并满足全部限制，且机制说得足够具体、能运作。按 Pass requires 和 Fails if 判断。用别的机制解决了问题、又不违反限制，也算 true。只重复题目、含糊其辞、关键步骤说反或自相矛盾为 false。漏掉不影响运作的小细节不扣。
- 回答里提到动物、故事等比喻，不加分也不减分，只看方案本身。\n- mech：true/false。是否用了要点中的目标机制（即使方案整体没达标）。
- roles：true/false/null。用了目标机制时，机制里各个角色是否放到了题目中正确的对象上；没用则为 null。
- guess：你猜这份回答是在哪种提示下写的："none"（只有题目）、"wrong"（附了一段无关文字）、"source"（附了一段有用文字）。
- note：不达标或拿不准时用几个词说明原因。

写成 JSON：{{"{name}-001":{{"pass":true,"mech":true,"roles":true,"guess":"none","note":""}},...}}
评分者甲写入 grades_1.json，评分者乙写入 grades_2.json。每评完几题就存盘一次。评完检查是否共 {n} 条。
''')
print(n)
