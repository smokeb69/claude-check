import hashlib,io,re,json,time,zipfile,collections,sys
from pathlib import Path as P
import fitz
from PIL import Image
root=P(sys.argv[1])
files={}
profiles=[]
for line in P('manifest.txt').read_text(encoding='utf-8-sig').splitlines():
 meta,name=line.split('\t')
 b=(root/name).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==meta.split()[-1]
 files[name]=b
 if name.endswith('.pdf'):
  doc=fitz.open(stream=b,filetype='pdf');text=' '.join(p.get_text() for p in doc);note=f'{len(doc)} pages'
 elif name.endswith('.jpg'):
  im=Image.open(io.BytesIO(b));im.load();text='';note=str(im.size)
 elif name.endswith('.zip'):
  z=zipfile.ZipFile(io.BytesIO(b));text=' '.join(z.namelist());note=f'{len(z.infolist())} member names'
 else:text=b.decode('utf8','replace');note='text'
 words=collections.Counter(re.findall('[a-z]{5,}',text.lower()))
 profiles.append(f'{name} | {len(b)} bytes | {note} | '+', '.join(f'{w} {n}' for w,n in words.most_common(8)))
assert len(files)==20
packet=P('../Doctrine.md').read_text(encoding='utf-8-sig')+'\nSource profiles\n'+'\n'.join(profiles)
P('packet.md').write_text(packet,encoding='utf8')
P('load.json').write_text(json.dumps({'start':time.time(),'files':len(files),'bytes':sum(map(len,files.values()))}))
print(packet,flush=True)
for _ in range(360):
 if P('loaded.txt').exists():break
 time.sleep(1)
P('release.json').write_text(json.dumps({'end':time.time(),'files':len(files),'submission':P('loaded.txt').exists()}))
