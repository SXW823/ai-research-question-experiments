"""Blind packs. A: 12 part lists + 3 statements of the source mechanism per item. B: 12 solutions per item. Conditions hidden, order shuffled."""
import json,random,os,zipfile,sys
B='../../round7/'; X=json.load(open('bank5.json')); KP=json.load(open('key_parts.json')); RULE=open('../../round3/grading/rule.txt').read(); R=[json.loads(l) for l in open('r7.jsonl')]
def norm(t): return t.strip()
def build(name,seed,which):
    d=B+f'grading/{name}/'; os.makedirs(d+'prompts',exist_ok=True); rng=random.Random(seed); xs=X[:]; rng.shuffle(xs); key={}; files=[]; n=0
    for j,o in enumerate(xs):
        rs=[r for r in R if r['id']==o['id']]; body=''
        if which=='A':
            L=[dict(cond=r['cond'],k=r['k'],t=r['text']) for r in rs if r['cond'].startswith('L_')]; M=[dict(cond='M_abs',k=r['k'],t=r['step1']) for r in rs if r['cond']=='L_abs']; assert (len(L),len(M))==(12,3),o['id']
            rng.shuffle(L); rng.shuffle(M)
            t=f"SOURCE TEXT\n{o['S']}\n\nPROBLEM\n{o['P']}\n\nPASS CRITERIA FOR A FULL SOLUTION\n{o['G']}\n\nFAILS IF\n{o['F']}\n\nKEY ELEMENTS\n"+''.join(f'{i}. {x}\n' for i,x in enumerate(KP[o['id']],1))+'\n--- LISTS ---\n'; g=[('',L),('\n--- STATEMENTS OF THE SOURCE MECHANISM ---\n',M)]
        else:
            L=[dict(cond=r['cond'],k=r['k'],t=r['text']) for r in rs if not r['cond'].startswith('L_')]; assert sorted((r['cond'],r['k']) for r in L)==sorted((c,k) for c in('source','self_src','self_abs','key') for k in range(3)),o['id']
            rng.shuffle(L); t=f"PROBLEM\n{o['P']}\n\nPASS CRITERIA\n{o['G']}\n\nFAILS IF\n{o['F']}\n"; g=[('',L)]
        for h,l in g:
            body+=h
            for r in l: n+=1; a=f'Q{n:04d}'; key[a]=dict(id=o['id'],cond=r['cond'],k=r['k']); body+=f"\n=== {a} ===\n{norm(r['t'])}\n"
        head='You are grading short texts written by a small language model. Grade only from the text below; do not use tools, do not read other files, do not search the web.\n\n'+RULES[which]+JS[which]
        open(d+f"prompts/{o['id']}.txt",'w').write(head+f"\nItem id: {o['id']}\n\n"+t+body)
        if j%20==0: files.append('# Blind grading, part %d of 4\n\n'%(j//20+1)+RULES[which])
        files[-1]+=f"\n\n---\n# {o['id']}\n"+t+body
    for i,s in enumerate(files,1): open(d+f'answers_{i}.md','w').write(s)
    json.dump(key,open(f'key7{which}.json','w')); open(d+'rule.md','w').write('# 评分规则\n'+RULES[which])
    f_={'A':'每份清单写 {"parts":[1,3],"feasible":true,"note":""}，每份做法陈述写 {"right":true,"note":""}','B':'每份写 {"pass":true,"other":false,"note":""}'}[which]
    open(d+'README.md','w').write(f'''# 盲评说明（{n} 份）
80 道工程设计题，文字由小语言模型写成，顺序已打乱。只读本文件夹的 answers_1.md 到 answers_4.md（每个 20 题），不读项目里的其他文件，不看另一位评分者的结果，不开子代理。
先读开头的 GRADING / SCORING RULE，再逐份读、逐份判断，不要用脚本或关键词判分。
每评完一个文件就存盘：评分者甲写 grades_1_partN.json，乙写 grades_2_partN.json，以编号为键。{f_}。判否的写一句理由，拿不准的在 note 里写“拿不准”。最后核对编号齐全。
完成后通知派活的串，并如实说明可能影响独立性的情况（例如系统自动显示了项目记忆，或中途上下文被压缩）。
''')
    with zipfile.ZipFile(B+f'neon/neon7{which.lower()}.zip','w',zipfile.ZIP_DEFLATED) as z:
        for o in xs: z.write(d+f"prompts/{o['id']}.txt",f"prompts/{o['id']}.txt")
    print(which,n,[len(s) for s in files])
RULES={'A':'''GRADING RULE
Each LIST names up to four elements of an engineering solution to the problem. Judge two things separately.
(a) "parts": the numbers of the KEY ELEMENTS that the list contains. An element counts if the list states it in any words, or if it follows directly from what is written. A vague phrase that would fit many different solutions ("efficient mechanism", "adaptive control") does not count. A line that only repeats the problem does not count. Several lines together may state one key element.
(b) "feasible": true if a competent engineer who builds a solution around exactly these elements, adding only routine detail, would reach the goal within all restrictions. This does not have to be the reference route: a different route counts when it really works. False if the decisive idea is missing and the engineer would have to supply it, or if a named element breaks a restriction or contradicts the goal.
Each STATEMENT describes the mechanism of the SOURCE TEXT in general terms. "right": true if it correctly states what is done in the source and why that works, clearly enough to carry over; general wording is fine. False if the decisive step is missing, wrong or contradictory, or if it describes something other than the mechanism in the source text.
''','B':RULE+'\n"other": set to true only if the answer passes with a mechanism that is really different from the one in the pass criteria; otherwise false.\n'}
JS={'A':'''
Reply with one JSON object only, no other text. Every LIST gets "parts", "feasible", "note"; every STATEMENT gets "right", "note":
{"item":"<item id>","ambiguous":false,"ambiguity":"","grades":{"<list id>":{"parts":[1,3],"feasible":true,"note":"<max 12 words>"},"<statement id>":{"right":true,"note":"<max 12 words>"}}}
"ambiguous" is only about the problem text and the criteria themselves.
''','B':'''
For EACH answer decide "pass" (true/false) and "other" (true/false). "ambiguous" is only about the problem text and the pass criteria themselves (they contradict each other, or can be read in two ways that change the verdict). Reply with one JSON object only, no other text:
{"item":"<item id>","ambiguous":false,"ambiguity":"<if true: which words can be read in two ways>","grades":{"<answer id>":{"pass":true,"other":false,"note":"<max 15 words>"}}}
'''}
for w in sys.argv[1]: build({'A':'lists','B':'solutions'}[w],{'A':1231,'B':1232}[w],w)
