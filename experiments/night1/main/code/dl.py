import sys,time
from huggingface_hub import snapshot_download
for m in sys.argv[1:]:
    t=time.time()
    for k in range(5):
        try: print(m,snapshot_download(m,ignore_patterns=["*.pth","original/*","*.gguf"]),round(time.time()-t),flush=True); break
        except Exception as e: print("retry",k,repr(e)[:300],flush=True); time.sleep(5)
