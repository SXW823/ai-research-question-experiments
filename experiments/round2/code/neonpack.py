import json,random,os,zipfile
X=json.load(open('test_A.json')); R=[json.loads(l) for f in('r2_4b.jsonl','r3_4b.jsonl') for l in open(f)]; rng=random.Random(777); X=X[:]; rng.shuffle(X)
d='../../round2/grading/neon/'; os.makedirs(d+'prompts',exist_ok=True); key={}; n=0
H='''You are grading engineering answers written by a small language model. Grade only from the text below; do not use tools, do not read other files, do not search the web.

For EACH answer decide "pass": true only if the proposal would really reach the goal of the problem, breaks none of its restrictions, and states the key mechanism concretely enough to work. A different mechanism that works also passes. Vague, contradictory or reversed answers fail. Ignore missing details that do not affect whether it works. Mentions of animals or stories neither help nor hurt.
Also judge the problem itself: "ambiguous" is true if its wording or the pass criteria could make competent graders disagree; explain briefly in "ambiguity".

Reply with one JSON object only, no other text:
{"item":"<item id>","ambiguous":false,"ambiguity":"","grades":{"<answer id>":{"pass":true,"note":"<max 15 words>"}}}
'''
for j,o in enumerate(X):
    rs=[r for r in R if r['id']==o['id']]; assert len(rs)==15; rng.shuffle(rs)
    t=H+f"\nItem id: {o['id']}\n\nPROBLEM\n{o['P']}\n\nPASS REQUIRES\n{o['G']}\n\nFAILS IF\n{o['F']}\n"
    for r in rs: n+=1; a=f'N{n:03d}'; key[a]=dict(id=r['id'],cond=r['cond'],k=r['k']); t+=f"\n=== {a} ===\n{r['text'].strip()}\n"
    open(d+f'prompts/{o["id"]}.txt','w').write(t)
json.dump(key,open('key_neon.json','w')); json.dump(key,open('../../round2/code/key_neon.json','w'))
with zipfile.ZipFile(d+'neon_prompts.zip','w',zipfile.ZIP_DEFLATED) as z:
    for o in X: z.write(d+f'prompts/{o["id"]}.txt',f'prompts/{o["id"]}.txt')
print(n,os.path.getsize(d+'neon_prompts.zip'),max(os.path.getsize(d+f'prompts/{o["id"]}.txt') for o in X))
