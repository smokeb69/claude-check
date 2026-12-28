from pathlib import Path
import time,hashlib,json,subprocess
files={p.name:p.read_bytes() for p in sorted(Path('data').iterdir())}
ids={n:h.split()[-1] for h,n in [l.split('\t') for l in subprocess.check_output(['git','-C','source','-c','core.quotePath=false','ls-tree','-r','HEAD']).decode().splitlines()]}
for n,b in files.items():assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==ids[n]
Path('resident.json').write_text(json.dumps(dict(start=time.time(),sizes={k:len(v) for k,v in files.items()})))
print(Path('evidence.txt').read_text(encoding='utf8'),flush=True)
for i in range(300):
 if Path('loaded.txt').exists():break
 time.sleep(1)
print('released',time.time(),len(files))
