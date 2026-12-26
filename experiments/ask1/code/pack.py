import json,random,zipfile
from pathlib import Path
B=Path(__file__).resolve().parents[1]; K=['最终目的','问题','为什么值得问','怎样检验']
bank=json.loads((B/'bank/bank.json').read_text()); g=json.loads((B/'raw/ask1g_all.json').read_text()); p=json.loads((B/'raw/ask1p_all.json').read_text())
kg=json.loads((B/'code/key_ask1g.json').read_text()); kp=json.loads((B/'code/key_ask1p.json').read_text()); c=json.loads((B/'grading/controls.json').read_text())
rng=random.Random(99)
def fmt(i,topic,v): return f'=== {i} ===\n'+(f'子题：{topic}\n' if topic else '')+'\n'.join(f'{k}：{v[k]}' for k in K)+'\n'
# 考评分者：12 道考题 + 10 道试跑题
cal=[('hollow',j,None,v) for j,v in enumerate(c['hollow'])]+[('real',j,None,v) for j,v in enumerate(c['real'])]+[('pilot',q,bank['dev_topics'][kp[q]['topic']]['name'],v) for q,v in p.items()]
rng.shuffle(cal); (B/'grading/cal').mkdir(exist_ok=True); (B/'grading/main').mkdir(exist_ok=True); (B/'grading/lit').mkdir(exist_ok=True)
(B/'grading/cal/items.md').write_text('\n'.join(fmt(f'C{i+1:02d}',None,v) for i,(_,_,_,v) in enumerate(cal)))
json.dump({f'C{i+1:02d}':[a,b] for i,(a,b,_,_) in enumerate(cal)},open(B/'code/key_cal.json','w'))
# 正式 240：按子题排，子题内打乱；编号随机
ts=list(bank['topics']); rng.shuffle(ts); ids=rng.sample(range(100,1000),240); key={}; blocks=[]; n=0
for t in ts:
    qs=[q for q in g if kg[q]['topic']==t]; rng.shuffle(qs); b=[]
    for q in qs: i=f'N{ids[n]}'; n+=1; key[i]=q; b.append((i,q))
    blocks.append((t,b))
json.dump(key,open(B/'code/key_main.json','w'))
for part in range(4):
    s=''
    for t,b in blocks[part*3:part*3+3]: s+=f"# 子题 {bank['topics'][t]['name']}：{bank['topics'][t]['desc']}\n\n"+'\n'.join(fmt(i,None,g[q]) for i,q in b)+'\n'
    (B/f'grading/main/items_{part+1}.md').write_text(s)
# Neon：随机分批，每批 6 题；考题单独 2 批
rule=(B/'grading/rule.txt').read_text()
tail='''
没有检索工具，前提是否真实凭你的知识判断。逐题评分后，只输出一个 JSON 对象，不要输出别的内容：
{"grades": {"编号": {"test": 0-3, "premise": "没有就写空字符串", "challenge": 0-3, "fact_error": true/false, "hollow": true/false, "purpose_ok": true/false, "note": "一句话理由"}, ...}}
'''
items=[(i,bank['topics'][kg[q]['topic']]['name'],g[q]) for i,q in key.items()]; rng.shuffle(items)
cc=[(f'C{i+1:02d}',None,v) for i,(a,_,_,v) in enumerate(cal) if a!='pilot']
bt=[('K%02d'%(j//6+1),cc[j:j+6]) for j in range(0,12,6)]+[('M%02d'%(j//6+1),items[j:j+6]) for j in range(0,240,6)]
with zipfile.ZipFile(B/'neon/ask1n.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write(B/'code/run_grade.py','ask1n/run_neon.py')
    for n,b in bt: z.writestr(f'ask1n/prompts/{n}.txt',rule+tail+'\n待评的题：\n\n'+'\n'.join(fmt(*x) for x in b))
# 研究者 60 题：每子题每组抽 1 题，再打乱
inv={q:i for i,q in key.items()}; h=[]
for t in ts:
    for gr in range(1,6): h.append(inv[rng.choice([q for q in kg if kg[q]['topic']==t and kg[q]['group']==gr])])
rng.shuffle(h); json.dump(h,open(B/'code/herman60.json','w'))
import statistics as st
L={}; 
for q,v in g.items(): L.setdefault(kg[q]['group'],[]).append(sum(len(v[k]) for k in K))
print({a:(round(st.mean(x)),max(x),sum(y>350 for y in x)) for a,x in sorted(L.items())})
print('提到材料',[q for q,v in g.items() if '附加材料' in ''.join(v[k] for k in K)],len(set(h)))
