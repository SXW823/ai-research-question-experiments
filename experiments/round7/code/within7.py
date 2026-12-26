import json,numpy as np
exec(open('an7.py').read().split("def cell")[0].replace('print(','(lambda *a,**k:None)('))
for s in('claude','neon'):
    a={(q['id'],q['cond'],q['k']):float(S[s]['A'][x]['main']) for x,q in KA.items()}; b={(q['id'],q['cond'],q['k']):float(S[s]['B'][x]['main']) for x,q in KB.items()}
    M={i:np.mean([a[i,'M_abs',k] for k in range(3)]) for i in I}
    A=[i for i in I if M[i]>=.5]; Z=[i for i in I if M[i]<.5]
    f=lambda d,c,l:round(100*np.mean([d[i,c,k] for i in l for k in range(3)]),1)
    print(s,'items mostly understood',len(A),{c:f(a,c,A) for c in('L_none','L_src','L_abs','L_ana')},{c:f(b,c,A) for c in('source','self_src','self_abs','key')}); print(s,'items mostly not',len(Z),{c:f(a,c,Z) for c in('L_none','L_src','L_abs','L_ana')},{c:f(b,c,Z) for c in('source','self_src','self_abs','key')})
    p=[(i,k) for i in I for k in range(3)]; print('  understood but list invalid',sum(a[i,'M_abs',k] and not a[i,'L_abs',k] for i,k in p),'understood',sum(a[i,'M_abs',k] for i,k in p),'any of 3 L_src valid',np.mean([max(a[i,'L_src',k] for k in range(3)) for i in I]),'any of 6',np.mean([max(a[i,c,k] for k in range(3) for c in('L_src','L_abs')) for i in I]))
