"""事后敏感性检查：延迟不免费（偏差不做平移对齐）时，结论是否改变。用法: python sensitivity.py <数据目录>"""
import sys, json, numpy as np, analyze as A
A.adev=lambda x,raw:float(np.sqrt(((x-raw)[A.FS:]**2).mean())); A.defl=lambda u,f,z:u   # 振动沿用已存结果
R=json.load(open(__file__.replace('sensitivity.py','results.json')))
from multiprocessing import Pool
def one(a): c,h,i=a; return {k:v['dev'] for k,v in A.episode(c,h,7000+i)['res'].items()}
if __name__=='__main__':
    for key,eps in R.items():
        t,h=key.rsplit('_',1); ch,_=A.load(sys.argv[1],t,int(h))
        with Pool(4) as p: D=p.map(one,[(c,int(h),i) for i,c in enumerate(ch)])
        for e,d in zip(eps,D):
            for k in d: e['res'][k]['dev']=d[k]
        X,best,pick,_,_=A.regret(eps,False); import collections
        print(key,'jerk 遗憾比',A.ci(X['jerk']),'最好',collections.Counter(best).most_common(3))
