"""Pack the 240 self-written correspondences for a per-line check. No condition results shown."""
import json,random,os
B='../../round4/'; X={o['id']:o for o in json.load(open('bank4.json'))}; d=B+'mapcheck/'; os.makedirs(d,exist_ok=True)
R=[r for r in map(json.loads,open('r4.jsonl')) if r['cond']=='selfmap']; ids=sorted(X); random.Random(77).shuffle(ids); n=0; key={}; s=''
for i in ids:
    o=X[i]; s+=f"\n\n---\n# {i}\nPROBLEM: {o['P']}\nSOURCE TEXT: {o['S']}\nREFERENCE CORRESPONDENCE: {o['R']}\n"
    rs=[r for r in R if r['id']==i]; random.Random(i).shuffle(rs)
    for r in rs: n+=1; key[f'M{n:03d}']=dict(id=i,k=r['k']); s+=f"\n=== M{n:03d} ===\n{r['step1'].strip()}\n"
open(d+'maps.md','w').write(s); json.dump(key,open('mapkey.json','w')); json.dump(key,open(B+'code/mapkey.json','w'))
open(d+'README.md','w').write('''# 检查模型自己写的对应（240 份）
只读本文件夹。maps.md 有 80 道题，每题 3 份，由小语言模型看过来源和题目后写成：每行左边应是来源里的元素，右边应是它在工程方案里的对应物。
逐份人工判断，不用脚本。对每份的每一行选一个标签：
- ok：来源元素在机制里起作用，右边给出了起同样作用的、可行的工程部件或做法（可以和参考对应不同，只要说得通）
- wrong：配错，或右边的东西不能起那个作用，或违反题目限制
- copy：右边只是重抄题目条件、来源原话或空话，没有说出方案里的部件或做法
再给整份一个 key：true 表示四行合起来抓住了参考对应里最关键的机制步骤，照此能推出可行方案；否则 false。
存 mapgrades.json：{"M001":{"lines":["ok","copy","wrong","ok"],"key":false,"note":"一句话"},...}。行数不是 4 时按实际行数写。每 20 题存一次盘。完成后通知派活的串。
''')
print(n,len(s))
