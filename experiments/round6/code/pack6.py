"""Blind pack: 80 items x 4 conditions x 3 answers. Conditions hidden, order shuffled; step 1 of selfmap is not shown."""
import json,random,os,zipfile
B='../../round6/'; X=json.load(open('bank5.json')); RULE=open('../../round3/grading/rule.txt').read()
R=[json.loads(l) for l in open('r6.jsonl')]+[r for r in map(json.loads,open('r4.jsonl')) if r['cond']=='source']+[r for r in map(json.loads,open('r5.jsonl')) if r['cond']=='parts']; C=['none','source','partsonly','parts']; rng=random.Random(1226); X=X[:]; rng.shuffle(X)
assert len(R)==960; d=B+'grading/'; os.makedirs(d+'prompts',exist_ok=True); open(d+'rule.txt','w').write(RULE); n=0; key={}; files=[]
HEAD='You are grading engineering answers written by a small language model. Grade only from the text below; do not use tools, do not read other files, do not search the web.\n\n'+RULE+'''
For EACH answer decide "pass" (true/false). "ambiguous" is only about the problem text and the pass criteria themselves (they contradict each other, or can be read in two ways that change the verdict); an answer that is borderline does not make the item ambiguous. Reply with one JSON object only, no other text:
{"item":"<item id>","ambiguous":false,"ambiguity":"<if true: which words can be read in two ways>","grades":{"<answer id>":{"pass":true,"note":"<max 15 words>"}}}
'''
for j,o in enumerate(X):
    rs=[r for r in R if r['id']==o['id']]; assert sorted((r['cond'],r['k']) for r in rs)==sorted((c,k) for c in C for k in range(3)),o['id']
    rng.shuffle(rs); t=f"PROBLEM\n{o['P']}\n\nPASS CRITERIA\n{o['G']}\n\nFAILS IF\n{o['F']}\n"; a_=''
    for r in rs: n+=1; a=f'Q{n:03d}'; key[a]=dict(id=r['id'],cond=r['cond'],k=r['k']); a_+=f"\n=== {a} ===\n{r['text'].strip()}\n"
    open(d+f"prompts/{o['id']}.txt",'w').write(HEAD+f"\nItem id: {o['id']}\n\n"+t+a_)
    if j%20==0: files.append('# Blind grading, part %d of 4\n\n'%(j//20+1)+RULE)
    files[-1]+=f"\n\n---\n# {o['id']}\n"+t+a_
for i,s in enumerate(files,1): open(d+f'answers_{i}.md','w').write(s)
json.dump(key,open('key6.json','w'))
open(d+'README.md','w').write('''# 盲评说明（960 份）
80 道工程设计题，每题 12 份回答，由小语言模型写成，顺序已打乱。只读本文件夹的 answers_1.md 到 answers_4.md（每个 20 题、240 份），不读项目里的其他文件，不看另一位评分者的结果。
先读开头的 SCORING RULE，再逐份读、逐份判断，不要用脚本或关键词判分。标明 Required 的每一项都要写出或能直接推出；回答只说大意、没说清关键做法时，判不通过。关键步骤说反或自相矛盾，判不通过。
每评完一个文件就存盘：评分者甲写 grades_1_partN.json，乙写 grades_2_partN.json，格式 {"Q001":{"pass":true,"note":""},...}。不通过的写一句理由，拿不准的在 note 里写“拿不准”。最后核对编号齐全。
完成后通知派活的串，并如实说明可能影响独立性的情况（例如系统自动显示了项目记忆，或中途上下文被压缩）。
''')
with zipfile.ZipFile(d+'neon6.zip','w',zipfile.ZIP_DEFLATED) as z:
    for o in X: z.write(d+f"prompts/{o['id']}.txt",f"prompts/{o['id']}.txt")
print(n,[len(s) for s in files],{c:(sum(r['cut'] for r in R if r['cond']==c),sum(r['ntok'] for r in R if r['cond']==c)/240) for c in C})
