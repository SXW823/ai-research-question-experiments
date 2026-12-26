import json,random,collections,subprocess
subprocess.run(['python','parse.py'],check=True,stdout=subprocess.DEVNULL)
I=json.load(open('bank/items_raw.json')); r=random.Random(20261222)
rels=['NF','PF','RD','HC','CI','RA']; six=set(r.sample(rels,2)); dev=set()
for q in rels:
    n=6 if q in six else 5; it=[o for o in I if o['rel']==q]; H=[o['id'] for o in it if o['difficulty']=='H']; O=[o['id'] for o in it if o['difficulty']!='H']
    h=2 if len(H)>=5 else 1
    dev|=set(r.sample(H,h))|set(r.sample(O,n-h))
for o in I: o['split']='dev' if o['id'] in dev else 'test'
json.dump(I,open('bank/items.json','w'),indent=1)
print(collections.Counter(o['split'] for o in I),collections.Counter((o['split'],o['difficulty']) for o in I),collections.Counter((o['split'],o['source']) for o in I))
import re
S={(s['rel'],s['domain']):s['text'] for s in json.load(open('bank/sources.json'))}
st=set('the a an of to and in is it its by so that as when each on for with one more at be are has into from which than not or no if other others they their this'.split())
w=lambda s:{x for x in re.findall('[a-z]+',s.lower()) if x not in st}
ov=collections.defaultdict(list)
for o in I:
    s=w(S[(o['rel'],o['source'])])
    for k,v in o['opt'].items(): ov[k if k in 'CM' else 'other'].append(len(w(v)&s)/len(w(v)))
print('source-option overlap',{k:round(sum(v)/len(v),3) for k,v in ov.items()})
g=lambda s:set(zip(*[re.findall('[a-z]+',s.lower())[i:] for i in range(5)]))
print('5gram reuse source->C',[o['id'] for o in I if g(S[(o['rel'],o['source'])])&g(o['opt']['C'])])
J=[]
for i,a in enumerate(I):
    for b in I[i+1:]:
        x,y=w(a['stemA']),w(b['stemA']); J.append((len(x&y)/len(x|y),a['id'],b['id']))
print('most similar stems',sorted(J)[-4:])
