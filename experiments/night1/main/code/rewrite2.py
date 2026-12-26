N={'RD08':(None,"Add to the controller a second shutdown routine with its own temperature sensor that can act by itself."),
'RD13':(None,"Add a third receiver and better cables, from which the crane can work out its position at any time."),
'RD15':(None,"Add two more sensors of this model on the same start date and use the median of five."),
'RD12':(None,"Run a better shielded lead to the present port, so that the pulses can always be read from there."),
'RD09':("Add a hand lever with which the crew can drop the ballast directly at any time.","Add a second battery with which the magnet can hold the ballast directly at any time.")}
p='bank/rd_hc.txt'; L=open(p).read().split('\n'); cur=None
for i,l in enumerate(L):
    if l.startswith('#'): cur=l[1:5]
    if cur in N:
        if l.startswith('C: ') and N[cur][0]: L[i]='C: '+N[cur][0]
        if l.startswith('M: '): L[i]='M: '+N[cur][1]
open(p,'w').write('\n'.join(L))
