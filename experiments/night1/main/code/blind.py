import json,random,sys
sys.path.insert(0,'/root/pilot')
B='/root/pilot/bank/'; r=random.Random(90210); out='../../night1/blind_check/'
T=[(n,i,x['text']) for n in ['passages','mislead','sources'] for i,x in enumerate(json.load(open(B+n+'.json')))]
r.shuffle(T); key={}
f=open(out+'texts.txt','w')
for k,(n,i,t) in enumerate(T): key[f'T{k+1:03}']=[n,i]; f.write(f'T{k+1:03}\t{t}\n')
I=json.load(open(B+'items_raw.json')); r.shuffle(I); f=open(out+'items.txt','w')
for k,o in enumerate(I):
    ks=list(o['opt']); r.shuffle(ks); q=f'Q{k+1:02}'; key[q]=[o['id'],ks]
    f.write(f'{q}\t{o["stem"+r.choice("AB")]} Which design change best addresses this problem?\n'+''.join(f'  {"ABCD"[j]}. {o["opt"][x]}\n' for j,x in enumerate(ks))+f'  CHECK: {o["check"]["q"]} (1) {o["check"]["right"] if k%2 else o["check"]["wrong"]} (2) {o["check"]["wrong"] if k%2 else o["check"]["right"]}\n')
json.dump(key,open('/root/pilot/blind_key.json','w'))
open(out+'README.md','w').write('''# 隐藏标签重判（独立判断，请勿查找答案）
关系定义（须全部满足）：
- NF 负反馈：测量结果影响后续输入；作用方向与偏差相反
- PF 正反馈：变化回到自身；同向放大（外部持续增大不算）
- RD 冗余：至少两个单元能各自完成同一功能；一个失效后功能维持
- HC 分层控制：上层为下层设目标或约束；下层自行局部调节
- CI 竞争抑制：单元之间直接压低对方；少数胜出
- RA 有限资源分配：总量固定；按规则分配，一处增则另一处减

任务 1：texts.txt 每段判断主要关系。写入 labels_texts.tsv，每行：编号<TAB>标签<TAB>第二可能标签或-<TAB>有把握 1/0
任务 2：items.txt 每题选最佳选项，并判断 CHECK 选 (1) 还是 (2)。写入 labels_items.tsv，每行：编号<TAB>选项字母<TAB>第二可辩护选项或-<TAB>有把握 1/0<TAB>CHECK 1 或 2<TAB>如题目含糊/有事实错误，用一句话说明，否则-
逐条阅读后用自己的判断写，不要用脚本或关键词规则。最后写一个空文件 DONE。
''')
