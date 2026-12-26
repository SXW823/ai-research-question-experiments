"""usage: mkprompts.py pilot|main  -> neon/<name>.zip with prompts/, run_neon.py"""
import json,random,sys,zipfile,hashlib
from pathlib import Path
B=Path(__file__).resolve().parents[1]; K=json.loads((B/'bank/bank.json').read_text())
ASK='提出一个值得研究的问题。'; OPT='附加材料可以用，也可以不用。'
CH='先找出储备池计算研究者普遍接受的一个前提，想清楚它在什么条件下、因为什么原因可能不成立，再据此'+ASK+OPT
G={1:('in',ASK+OPT),2:('in',CH),3:('far',ASK+OPT),4:('far','先从附加材料中选一种做法，想清楚它怎样用到储备池计算上，再据此'+ASK),5:('far',CH)}
P='''你是一位研究储备池计算的科研人员。请针对下面的子题工作。

子题：{name}。{desc}

附加材料：
{mat}

任务：{instr}

要求：
- 只提一个问题。问题要具体，能用实验、仿真或理论分析检验，并尽量避开你知道已经有人做过的工作。
- “最终目的”要用外行也能懂的话说明：答案会帮谁解决什么实际困难；答案不同，会改变什么做法。
- “怎样检验”要写出比较什么、测量什么，以及出现什么结果就说明你的设想是错的。
- 前四项合计不超过 350 个汉字，不得提到“附加材料”，也不要出现其他学科的例子或术语，只用储备池计算及其应用的语言。
- 用中文书写。只输出一个 JSON 对象，不要输出别的内容，键名如下：
{{"最终目的": "...", "问题": "...", "为什么值得问": "...", "怎样检验": "...", "材料用法": "用一句话说明你用了附加材料的哪一点；没有用就写“没有用”"}}
'''
mode=sys.argv[1]; name={'pilot':'ask1p','main':'ask1g'}[mode]
tp=K['dev_topics'] if mode=='pilot' else K['topics']; af,ai=(K['dev_far'],K['dev_in']) if mode=='pilot' else (K['assign_far'],K['assign_in'])
rows=[]
for t,v in tp.items():
    for g,(src,ins) in G.items():
        for r,m in enumerate((af if src=='far' else ai)[t]):
            rows.append(dict(topic=t,group=g,rep=r,mat=m,prompt=P.format(name=v['name'],desc=v['desc'],mat=K[src][m]['text'],instr=ins)))
random.Random(7 if mode=='pilot' else 8).shuffle(rows)
key={}
with zipfile.ZipFile(B/f'neon/{name}.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write(B/'code/run_gen.py',f'{name}/run_neon.py')
    for i,r in enumerate(rows):
        q=f'Q{i+1:03d}'; z.writestr(f'{name}/prompts/{q}.txt',r.pop('prompt')); key[q]=r
(B/f'code/key_{name}.json').write_text(json.dumps(key,indent=1)); print(name,len(rows))
