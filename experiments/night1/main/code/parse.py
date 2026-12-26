import re,json,collections,glob
R=['NF','PF','RD','HC','CI','RA']; O=[]
D=['neuroscience','immunology','ecology','economics']
for f in ['nf_pf','rd_hc','ci_ra']:
    cur=None
    for l in open(f'/root/pilot/bank/{f}.txt'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='#':
            i,d,x=l[1:].split('|'); cur=dict(id=i,rel=i[:2],difficulty=d,others=x.split(','),opt={}); O.append(cur)
        else:
            k,v=l.split(': ',1)
            if k in 'AB': cur['stem'+k]=v
            elif k=='K': q,r,w=v.split('|'); cur['check']=dict(q=q,right=r,wrong=w)
            else: cur['opt'][k]=v
for o in O:
    assert set(o['opt'])=={'C','M',*o['others']},(o['id'],o['opt'].keys())
    o['source']=D[(int(o['id'][2:])-1)%4]
if __name__=='__main__':
    json.dump(O,open('/root/pilot/bank/items_raw.json','w'),indent=1)
    print(len(O),collections.Counter(o['rel'] for o in O),collections.Counter((o['rel'],x) for o in O for x in o['others']))
    print(collections.Counter(o['difficulty'] for o in O), collections.Counter((o['rel'],o['difficulty']) for o in O))
    L=lambda s:len(s.split())
    import statistics as st
    for k in 'CM': print(k,st.mean(L(o['opt'][k]) for o in O))
    print('oth',st.mean(L(o['opt'][x]) for o in O for x in o['others']))
    print('C longest',sum(L(o['opt']['C'])>max(L(v) for k,v in o['opt'].items() if k!='C') for o in O),'C shortest',sum(L(o['opt']['C'])<min(L(v) for k,v in o['opt'].items() if k!='C') for o in O))
