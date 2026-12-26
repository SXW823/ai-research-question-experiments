import json,numpy as np
RELS=['NF','PF','RD','HC','CI','RA']; B='/root/pilot/bank/'
P=json.load(open(B+'passages.json')); A=np.load('/root/pilot/logs/act.npy')[:180]
y=np.array([p['rel'] for p in P]); D=np.array([p['domain'] for p in P]); S=np.array([p['domain']+p['scene'] for p in P]); SD=['neuroscience','immunology','ecology','economics']
u=lambda v:v/np.linalg.norm(v)
def relvec(L,r,lab=y):   # layer L output = hidden_states[L+1]; control engineering excluded
    H=A[:,L+1]; return u(np.mean([H[(D==d)&(lab==r)].mean(0)-H[(D==d)&(lab!=r)].mean(0) for d in SD],0))
def permlab(k):
    g=np.random.default_rng(1000+k); l=y.copy()
    for s in dict.fromkeys(S): i=np.where(S==s)[0]; l[i]=l[g.permutation(i)]
    return l
def topic(L,d): H=A[:,L+1]; return u(H[D==d].mean(0)-np.mean([H[D==e].mean(0) for e in SD if e!=d],0))
def rand(L,k): return u(np.random.default_rng(5000+k).normal(size=A.shape[-1]))
