import json,csv
K=json.load(open('blind_key.json')); d='../../night1/blind_check/'
D={n:json.load(open(f'bank/{n}.json')) for n in ['passages','mislead','sources']}; I={o['id']:o for o in json.load(open('bank/items_raw.json'))}
n=0;bad=0
for l in open(d+'labels_texts.tsv'):
    a=l.rstrip('\n').split('\t'); s,i=K[a[0]]; x=D[s][i]; n+=1
    if a[1]!=x['rel']: bad+=1
    if a[1]!=x['rel'] or a[2] not in('-','') or a[3]=='0': print(a,s,x['rel'],x['text'])
print('texts',n,'mismatch',bad); n=bad=cb=0
for l in open(d+'labels_items.tsv'):
    a=l.rstrip('\n').split('\t'); i,ks=K[a[0]]; n+=1; c=ks['ABCD'.index(a[1])]; k=int(a[0][1:])-1; right='1' if k%2 else '2'
    bad+=c!='C'; cb+=a[4]!=right
    if c!='C' or a[2] not in('-','') or a[3]=='0' or a[4]!=right or a[5]!='-': print(a,i,'chose',c,'second',ks['ABCD'.index(a[2])] if a[2] in 'ABCD' else a[2])
print('items',n,'mismatch',bad,'check mismatch',cb)
