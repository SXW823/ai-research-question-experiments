import json,random,os,zipfile
X=json.load(open('bank3.json')); re_=set(json.load(open('regen.json'))); RULE=open('rule.txt').read()
R=[r for r in map(json.loads,open('r3.jsonl'))]
for f in('r2_4b','r3_4b'):
    R+=[r for r in map(json.loads,open(f'./{f}.jsonl')) if r['cond'] in('source','map') and r['id'] not in re_]
C=['source','map','maponly','selfmap','selfsum']; n=0; key={}; rng=random.Random(1223); X=X[:]; rng.shuffle(X)
d='../../round3/grading/'; os.makedirs(d+'prompts',exist_ok=True); allt='# 盲评材料\n\n'+RULE
HEAD='You are grading engineering answers written by a small language model. Grade only from the text below; do not use tools, do not read other files, do not search the web.\n\n'+RULE+'''
For EACH answer decide "pass" (true/false). Reply with one JSON object only, no other text:
{"item":"<item id>","ambiguous":false,"ambiguity":"<if true: what could make competent graders disagree>","grades":{"<answer id>":{"pass":true,"note":"<max 15 words>"}}}
'''
for o in X:
    rs=[r for r in R if r['id']==o['id']]; assert sorted((r['cond'],r['k']) for r in rs)==sorted((c,k) for c in C for k in range(3)),(o['id'],len(rs))
    rng.shuffle(rs); t=f"PROBLEM\n{o['P']}\n\nPASS CRITERIA\n{o['G']}\n\nFAILS IF\n{o['F']}\n"; a_=''
    for r in rs: n+=1; a=f'Q{n:03d}'; key[a]=dict(id=r['id'],cond=r['cond'],k=r['k']); a_+=f"\n=== {a} ===\n{r['text'].strip()}\n"
    open(d+f"prompts/{o['id']}.txt",'w').write(HEAD+f"\nItem id: {o['id']}\n\n"+t+a_); allt+=f"\n\n---\n# {o['id']}\n"+t+a_
json.dump(key,open('key3.json','w')); 
half=allt
open(d+'answers.md','w').write(allt)
open(d+'README.md','w').write(f'''# 盲评说明（第三轮，{n} 份）
只读 answers.md。40 题，每题 15 份回答，由小语言模型在不同提示下写成，顺序已打乱。先读开头的 SCORING RULE，再逐份人工判断，不要用脚本或关键词判分，不要沿用以前批次的旧评分：有 12 题的题面或要点已经改过。
评分要严格按 PASS CRITERIA：标明 Required 的每一项都要写出或能直接推出。上一轮外部评分者比你们严，主要差别在于回答只说了大意、没说清关键做法时算不算过；这种情况按规则应判不通过。
写成 JSON：{{"Q001":{{"pass":true,"note":""}},...}}。评分者甲写 grades_1.json，乙写 grades_2.json。不看对方结果。
''')
with zipfile.ZipFile(d+'neon3.zip','w',zipfile.ZIP_DEFLATED) as z:
    for o in X: z.write(d+f"prompts/{o['id']}.txt",f"prompts/{o['id']}.txt")
print(n,len(allt),[sum(r['cut'] for r in R if r['cond']==c) for c in C])
