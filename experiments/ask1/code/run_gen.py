"""Neon generation, resumable. usage: python run_neon.py MODEL_ID [parallel]. One fresh OpenCode conversation per prompt."""
import json,os,sqlite3,subprocess,sys,tempfile,threading,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent; P=H/'prompts'; O=H/'out'; O.mkdir(exist_ok=True)
model=sys.argv[1]; par=int(sys.argv[2]) if len(sys.argv)>2 else 2
exe=str(Path.home()/'AppData/Local/Programs/ai.opencode.desktop/resources/opencode-cli.exe')
DB=Path.home()/'.local/share/opencode/opencode.db'
CAP=1.0 if H.name=='ask1p' else 21.2; TRIES=2; lock=threading.Lock(); active=0
KEYS=['最终目的','问题','为什么值得问','怎样检验','材料用法']
EMPTY=Path(tempfile.mkdtemp(prefix='neon_'))
ENV={**os.environ,'OPENCODE_CONFIG_CONTENT':json.dumps({'agents':{'grader':{'mode':'primary','system':'Follow the user message exactly. You have no tools.',
    'permissions':[{'action':'*','resource':'*','effect':'deny'}]}}})}
def costs():
    c=sqlite3.connect(f'file:{DB.as_posix()}?mode=ro',uri=True,timeout=30)
    try: return [x[0] or 0 for x in c.execute("select cost from session_v2 where title like ?",(H.name+' Q%',))]
    finally: c.close()
def reserve():
    global active
    with lock:
        c=costs(); worst=max(c+[0.05])
        if sum(c)+worst*(active+1)>CAP: return False
        active+=1; return True
def release():
    global active
    with lock: active-=1
def one(f):
    out=O/(f.stem+'.json')
    if out.exists(): return f.stem,'exists'
    t=f.read_text(encoding='utf-8')
    for a in range(TRIES):
        if not reserve(): return f.stem,'BUDGET STOP'
        try: r=subprocess.run([exe,'run','--standalone','--archived','--agent','grader','--title',f'{H.name} {f.stem} {int(time.time())}','--model',model],input=t,text=True,encoding='utf-8',errors='replace',capture_output=True,cwd=EMPTY,env=ENV,timeout=600)
        except subprocess.TimeoutExpired: continue
        finally: release()
        (O/f'{f.stem}.raw{int(time.time())}.txt').write_text(r.stdout+'\n--- stderr\n'+r.stderr,encoding='utf-8')
        i,j=r.stdout.find('{'),r.stdout.rfind('}')
        try: d=json.loads(r.stdout[i:j+1])
        except ValueError: continue
        if all(isinstance(d.get(k),str) and d[k].strip() for k in KEYS):
            out.write_text(json.dumps({'model':model,**{k:d[k] for k in KEYS}},ensure_ascii=False,indent=1),encoding='utf-8'); return f.stem,'ok'
    return f.stem,'FAILED'
fs=sorted(P.glob('Q*.txt'))
with ThreadPoolExecutor(par) as ex:
    for r in ex.map(one,fs): print(*r,flush=True)
D={x.stem:json.loads(x.read_text(encoding='utf-8')) for x in sorted(O.glob('Q*.json'))}
(H/f'{H.name}_all.json').write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8')
print('cost_usd',round(sum(costs()),4),'sessions',len(costs()),'complete',len(D),'of',len(fs))
