import json,sys
def load(p):
    O=[];c=None
    for l in open(p):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='#': i,m=l[1:].split('|'); c=dict(id=i,mech=m,fam=i[0]); O.append(c)
        else: k,v=l.split(': ',1); c[k]=v
    for o in O: assert all(k in o for k in 'PSGFR'),o['id']
    return O
if __name__=='__main__':
    O=load(sys.argv[1]); W=lambda s:len(s.split())
    for f in 'AC':
        x=[o for o in O if o['fam']==f]; print(f,len(x),'P',[W(o['P']) for o in x],'S',[W(o['S']) for o in x])
