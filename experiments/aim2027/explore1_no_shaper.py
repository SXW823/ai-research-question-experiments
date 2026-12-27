"""事后探索（不属于预先方案）：去掉 ZV/ZVD 候选，用新种子 1000 起。用法: python explore1_no_shaper.py 起始种子 个数 输出.json"""
import sys, json, pilot1
pilot1.shaper=lambda u,f,z,kind:u.copy()   # 两个整形候选退化为“不处理”
a,n,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
json.dump([pilot1.run(s) for s in range(a,a+n)],open(out,'w'))
