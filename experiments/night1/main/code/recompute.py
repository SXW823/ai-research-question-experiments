"""从原始记录重算 S1、S3 和 Plan B 的数字。用法：
  python recompute.py                          全部题目
  python recompute.py NF14 RD03                剔除指定题号
  python recompute.py 20道审阅题.xlsx           剔除表中标为“剔除”的题
只需 numpy（读表格时另需 openpyxl）。请在 night1/main/code/ 目录内运行。"""
import json,sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from stats import *
RAW=os.path.join(H,'..','raw',''); I={o['id']:o for o in json.load(open(os.path.join(H,'..','bank','items.json')))}
drop=set()
for a in sys.argv[1:]:
    if a.endswith('.xlsx'):
        import openpyxl; drop|={r[0] for r in openpyxl.load_workbook(a).active.iter_rows(min_row=2,values_only=True) if r[3]=='剔除'}
    else: drop.add(a)
assert drop<=set(I),drop-set(I)
J=lambda f:[r for r in map(json.loads,open(RAW+f))]
fmt=lambda d:f"{d['diff']*100:+.1f} 个百分点 [{d['ci'][0]*100:.1f}, {d['ci'][1]*100:.1f}] p={d['p']:.4f}"
print('剔除：',sorted(drop) or '无')
for s in('dev','test'):
    T={(r['id'],r['wording'],r['cond']):r['z'] for r in J(f's1_{s}.jsonl') if r['id'] not in drop}; ids=sorted({k[0] for k in T})
    print(f'\nS1 {s} n={len(ids)}')
    for w in 'AB': print(' 措辞',w,{c:round(np.mean([acc(T[i,w,c]) for i in ids])*100,1) for c in('none','generic','name','source')})
    if s=='test':
        K={k['key']:k['acc'] for f in('dev','test') for k in J(f's1_check_{f}.jsonl')}
        tg=[i for i in ids if K[i]==1 and K['SRC_'+I[i]['rel']+'_'+I[i]['source']]==1 and acc(T[i,'A','none'])<=.5 and acc(T[i,'A','source'])>.5]; print(' 目标题',tg)
        print(' 甲版 完整来源-无提示',fmt(paired([acc(T[i,'A','source']) for i in ids],[acc(T[i,'A','none']) for i in ids]))); print(' 乙版 关系名-无提示',fmt(paired([acc(T[i,'B','name']) for i in ids],[acc(T[i,'B','none']) for i in ids])))
R=[r for r in J('s3_planB_patch_test.jsonl') if r['id'] not in drop]; A=lambda k:[acc(r['z'][k]) for r in R]
print('\nS3 逐题修补 n=',len(R),{k:round(np.mean(A(k))*100,1) for k in R[0]['z']}); print(' 正确-无提示',fmt(paired(A('correct|22|suffix'),A('none')))); print(' 正确-错误关系',fmt(paired(A('correct|22|suffix'),A('wrong_rel|22|suffix'))))
F={r['id']:r['z'] for r in J('s3_test_fill.jsonl')}; R=[r for r in J('s3_test.jsonl') if r['id'] not in drop]; assert len({r['id'] for r in R})==len(R)
for r in R: r['z'].update({k:v for k,v in F.get(r['id'],{}).items() if k.endswith('|0.3')})
for a in('0.5','0.3'):
    g=lambda ks:np.mean([[acc(r['z'][f'{k}|{a}']) for r in R] for k in ks],0); C=np.array([acc(r['z'][f"rel_{r['rel']}|{a}"]) for r in R]); O=np.array([np.mean([acc(r['z'][f'rel_{q}|{a}']) for q in('NF','PF','RD','HC','CI','RA') if q!=r['rel']]) for r in R]); N=np.array([acc(r['z']['none']) for r in R])
    G={'无提示':N,'置换方向':g([f'perm{k}' for k in range(5)]),'随机方向':g([f'rand{k}' for k in range(3)]),'其他关系':O,'学科主题':g(['topic']),'关系名提示':np.array([acc(r['z']['name']) for r in R])}
    print(f'\nS3 共享向量 强度{a} n={len(R)} 正确关系 {C.mean()*100:.1f}% 关系名+注入 {g(["name+cor"]).mean()*100:.1f}%')
    for k,x in G.items(): print(f'  {k} {x.mean()*100:.1f}%  正确关系减它 {fmt(paired(C,x))}')
    print('  通过：',verdict(N,C,G['置换方向'],G['随机方向'],O)['pass'])
P=os.path.join(H,'..','..','planB','per_item.json')
if os.path.exists(P):
    D=json.load(open(P)); ids=[i for i in D['ids'] if i not in drop and I[i]['split']=='test']; ix=[D['ids'].index(i) for i in ids]; m=np.array(D['p5']['relation_proj_prompted'])[ix]
    print('\nPlan B 检索 前5篇命中率 n=',len(ids))
    for k,x in D['p5'].items(): x=np.array(x)[ix]; print(f'  {k} {x.mean()*100:.1f}%  主方法减它 {fmt(paired(m,x))}')
