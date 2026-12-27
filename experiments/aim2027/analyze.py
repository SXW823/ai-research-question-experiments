"""汇总。用法: python analyze.py（读取同目录 results1.json / results2.json）"""
import json, numpy as np, collections as c
r=np.random.default_rng(1)
def ci(x):
    x=np.log(np.array(x)); b=np.exp(x[r.integers(0,len(x),(10000,len(x)))].mean(1)); return '%.3f [%.3f, %.3f]'%(np.exp(x.mean()),*np.percentile(b,[2.5,97.5]))
A=json.load(open('results1.json')); B=json.load(open('results2.json'))
print('实验1 n=',len(A),'只剩raw比例',np.mean([o['n_ok']<=1 for o in A]),'可选数中位',np.median([o['n_ok'] for o in A]))
print(' raw/最好',ci([o['raw_ratio'] for o in A]))
for k in A[0]['reg']: print(' ',k,'遗憾比',ci([o['reg'][k] for o in A]),'tau %.2f'%np.mean([o['tau'][k] for o in A]),'选对 %.2f'%np.mean([o['pick'][k]==o['best'] for o in A]),'>1.5倍 %.2f'%np.mean([o['reg'][k]>1.5 for o in A]))
print(' 最好:',c.Counter(o['best'] for o in A).most_common()); print(' jerk选:',c.Counter(o['pick']['jerk'] for o in A).most_common())
cl=np.array([o['cl'] for o in B]); print('实验2 n=',len(B),'发散比例',np.mean((~np.isfinite(cl)|(cl>.5)).any((1,2))))
for b in ('0','10','30'):
    R=[o['res'][b] for o in B]; print(' BW',b,'raw/weighted',ci([x['ratio'] for x in R]),'遗憾 raw',ci([x['reg_raw'] for x in R]),'w0',ci([x['reg_w0'] for x in R]),'w',ci([x['reg_w'] for x in R]),'候选差距中位 %.2f'%np.median([x['spread'] for x in R]),'选择不同 %.2f'%np.mean([x['pick'][0]!=x['pick'][1] for x in R]))
print(' 真最好(10Hz):',c.Counter(o['res']['10']['pick'][2] for o in B).most_common())
