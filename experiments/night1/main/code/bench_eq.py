from lib import *; import vecs
tk,M=load(); R=Runner(tk,M); o=items('dev')[0]; ks=orders(o); idl=[ask(tk,item_prompt(o,k,'A')) for k in ks]; v=torch.tensor(vecs.relvec(12,'NF')*12,dtype=torch.float32)
h=R.trunk(idl,12); R.head(h,12,v)
t=time.time(); a=R.letters(R.head(h,12,v)); print('old',time.time()-t)
R.letters_only(); t=time.time(); b=R.letters(R.head(h,12,v)); print('new',time.time()-t,'max diff',float((a-b).abs().max()))
