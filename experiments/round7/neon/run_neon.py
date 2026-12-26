"""Neon grading, resumable. usage: python run_neon.py MODEL_ID [parallel]
One fresh OpenCode conversation per problem. Raw output is always kept."""
import json,os,re,sqlite3,subprocess,sys,tempfile,threading,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent; P=H/'prompts'; O=H/'out'; O.mkdir(exist_ok=True)
model=sys.argv[1]; par=int(sys.argv[2]) if len(sys.argv)>2 else 2
exe=str(Path.home()/'AppData/Local/Programs/ai.opencode.desktop/resources/opencode-cli.exe')
DB=Path.home()/'.local/share/opencode/opencode.db'
CAP=9.0; TRIES=int(os.environ.get('NEON_TRIES','2')); lock=threading.Lock(); active=0
EMPTY=Path(tempfile.mkdtemp(prefix='neon_'))   # empty working folder, so no project file or rule is picked up
ENV={**os.environ,'OPENCODE_CONFIG_CONTENT':json.dumps({'agents':{'grader':{'mode':'primary','system':'Follow the user message exactly. You have no tools.',
    'permissions':[{'action':'*','resource':'*','effect':'deny'}]}}})}
def costs(variant='%'):
    c=sqlite3.connect(f'file:{DB.as_posix()}?mode=ro',uri=True,timeout=30)
    try: return [x[0] or 0 for x in c.execute("select cost from session_v2 where title like ? and coalesce(json_extract(model,'$.variant'),'') like ?",(H.name+' U%',variant))]
    finally: c.close()
def reserve():
    global active
    with lock:
        c=costs(); worst=max(costs(model.partition('#')[2] or '%')+[0.2])
        if sum(c)+worst*(active+1)>CAP: return False
        active+=1; return True
def release():
    global active
    with lock: active-=1
def good(v):
    if 'pass' in v: return isinstance(v['pass'],bool) and isinstance(v.get('other'),bool)
    if 'right' in v: return isinstance(v['right'],bool)
    return isinstance(v.get('feasible'),bool) and isinstance(v.get('parts'),list) and all(isinstance(x,int) for x in v['parts'])
def one(f):
    out=O/(f.stem+'.json')
    if out.exists(): return f.stem,'exists'
    t=f.read_text(encoding='utf-8'); ids=re.findall(r'^=== ([NQ]\d+) ===$',t,re.M)
    for a in range(TRIES):
        if not reserve(): return f.stem,'BUDGET STOP'
        try: r=subprocess.run([exe,'run','--standalone','--archived','--agent','grader','--title',f'{H.name} {f.stem} {int(time.time())}','--model',model],input=t,text=True,encoding='utf-8',errors='replace',capture_output=True,cwd=EMPTY,env=ENV,timeout=600)
        except subprocess.TimeoutExpired: continue
        finally: release()
        (O/f'{f.stem}.raw{a}.txt').write_text(r.stdout+'\n--- stderr\n'+r.stderr,encoding='utf-8')
        i,j=r.stdout.find('{'),r.stdout.rfind('}')
        try: d=json.loads(r.stdout[i:j+1])
        except ValueError: continue
        g=d.get('grades',{})
        if set(g)==set(ids) and all(good(v) for v in g.values()):
            d['model']=model; out.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8'); return f.stem,'ok'
    return f.stem,'FAILED'
fs=sorted(P.glob('U*.txt')); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
fs=[f for f in fs if not only or f.stem in only]
with ThreadPoolExecutor(par) as ex:
    for r in ex.map(one,fs): print(*r,flush=True)
print('cost_usd',round(sum(costs()),4),'sessions',len(costs()))
print('complete',len([x for x in O.glob('U*.json')]),'of 80')

import collections
D=[json.loads(x.read_text(encoding='utf-8'))|{'f':x.stem} for x in sorted(O.glob('U*.json'))]
Path(H/'neon_all.json').write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8')
