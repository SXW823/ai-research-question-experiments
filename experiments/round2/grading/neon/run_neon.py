"""Neon grading, resumable. usage: python run_neon.py MODEL_ID [parallel]
One fresh OpenCode conversation per problem. Raw output is always kept."""
import json,re,shutil,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent; P=H/'prompts'; O=H/'out'; O.mkdir(exist_ok=True)
model=sys.argv[1]; par=int(sys.argv[2]) if len(sys.argv)>2 else 2
exe=shutil.which('opencode') or sys.exit('opencode not found on PATH')
EMPTY=Path(tempfile.mkdtemp(prefix='neon_'))   # empty working folder, so no project file or rule is picked up
def one(f):
    out=O/(f.stem+'.json')
    if out.exists(): return f.stem,'exists'
    t=f.read_text(encoding='utf-8'); ids=re.findall(r'^=== (N\d+) ===$',t,re.M)
    for a in range(3):
        try: r=subprocess.run([exe,'run','--model',model],input=t,text=True,encoding='utf-8',errors='replace',capture_output=True,cwd=EMPTY,timeout=600)
        except subprocess.TimeoutExpired: continue
        (O/f'{f.stem}.raw{a}.txt').write_text(r.stdout+'\n--- stderr\n'+r.stderr,encoding='utf-8')
        i,j=r.stdout.find('{'),r.stdout.rfind('}')
        try: d=json.loads(r.stdout[i:j+1])
        except ValueError: continue
        g=d.get('grades',{})
        if set(g)==set(ids) and all(isinstance(v.get('pass'),bool) for v in g.values()):
            d['model']=model; out.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding='utf-8'); return f.stem,'ok'
    return f.stem,'FAILED'
fs=sorted(P.glob('T*.txt')); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
fs=[f for f in fs if not only or f.stem in only]
with ThreadPoolExecutor(par) as ex:
    for r in ex.map(one,fs): print(*r,flush=True)
print('complete',len([x for x in O.glob('T*.json')]),'of 40')
