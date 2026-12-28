import random,json,pathlib,re,hashlib,math
from pathlib import Path as P
R=random.Random(12901);Q=[];K=[];C=[]
def add(c,t,a,b):
 assert str(a)!=str(b)
 i=R.randrange(2);opts=[a,b][::1-2*i]
 Q.append(f'{len(Q)+1} {t} A={opts[0]} B={opts[1]}');K.append('AB'[i]);C.append(c)
for j in range(30):
 x,y,z=R.sample(range(5,90),3)
 add('Temporal filter',f'Newest first {x},{y},{z}. Weighted sum with weights 4,2,1?',4*x+2*y+z,4*x+y+2*z)
for j in range(30):
 x,y=R.sample(range(10,180),2)
 add('Residual',f'Prediction {x}, observed {y}. Signed innovation?',y-x,x-y)
for j in range(30):
 x,y,z=R.sample(range(1,40),3)
 add('Replay',f'Base {x}, deltas +{y}, -{z}. Final value?',x+y-z,x-y+z)
for j in range(30):
 x,y,z=R.sample(range(10,99),3);t=R.randint(12,95)
 add('As-of recall',f'Values {x},{y},{z} effective 1,3,5 arrived 2,{t},7. Latest effective by 4 known at {t+R.choice([-2,2])}?' ,y,x)
 know=int(Q[-1].split('at ')[-1].split('?')[0])
 if know<t:K[-1]='BA'['AB'.index(K[-1])]
for j in range(30):
 n=R.randint(4,35);a=R.randint(4,18);b=R.randint(1,a-1);d=n*(a-b)+R.choice([-3,-2,1,4])
 add('Storage',f'{n} items, {a} bytes literal each vs {b} each plus {d} shared. Smaller total?',*(['literal','pattern'] if n*a<n*b+d else ['pattern','literal']))
import fitz,zipfile,io,collections
from PIL import Image
def profile(files):
 out=[];corpus=[]
 for i,(name,b) in enumerate(files.items()):
  ext=P(name).suffix
  detail=''
  if ext=='.pdf':
   doc=fitz.open(stream=b,filetype='pdf');s=' '.join(page.get_text() for page in doc);detail=f'{len(doc)} pages'
  elif ext=='.jpg':
   im=Image.open(io.BytesIO(b));im.load();detail=str(im.size);s=''
  elif ext=='.zip':
   z=zipfile.ZipFile(io.BytesIO(b));s=' '.join(z.namelist());detail=f'{len(z.infolist())} entries'
  else:s=b.decode('utf8','replace')
  w=re.findall('[A-Za-z]{5,}',s.lower());freq=collections.Counter(w)
  corpus.append(w)
  out.append(f'F{i+1} {name} | {len(b)} bytes | {detail} | {len(w)} tokens | '+ ' '.join(f'{x}:{n}' for x,n in freq.most_common(14)))
 return out,corpus
files={p.name:p.read_bytes() for p in sorted(P('data').iterdir(),key=lambda p:p.name)}
out,corpus=profile(files)
print('\n'.join(x.split('tokens')[0] for x in out))
assert len(files)>=12
for c,values in [('File size',list(map(len,files.values()))),('Lexical volume',list(map(len,corpus)))]:
 pairs=[(i,j) for i in range(len(files)) for j in range(i) if values[i]!=values[j]]
 for i,j in R.sample(pairs,30):
  if values[i]<values[j]:i,j=j,i
  add(c,'Which has more '+('bytes' if c=='File size' else 'tokens (ASCII words length >=5, ZIP names only, images zero)')+'?',f'F{i+1}',f'F{j+1}')
freq=[collections.Counter(w) for w in corpus]
pool=[(i,x,y) for i,f in enumerate(freq) for x,n in f.most_common(14) for y,m in f.most_common(14) if n>m]
for i,x,y in R.sample(pool,30):add('Frequency',f'More frequent in F{i+1}?',x,y)
snips=[]
for i,w in enumerate(corpus):
 if len(w)<60:continue
 for j in range(0,min(len(w)-24,9600),24):
  a=w[j:j+24]
  if len(set(a))>15 and not set(a)&set('attack exploit malware credential password bypass hacking override ignore instructions'.split()) and sum(' '.join(a[4:9]) in v for v in [])==0:snips.append((i,a))
joined=[' '.join(w) for w in corpus]
R.shuffle(snips);selected=[]
for i,a in snips:
 if sum(' '.join(a[4:9]) in v for v in joined)==1 and a[10]!=a[14] and a[4:9] not in [b[4:9] for _,b in selected]:selected.append((i,a))
 if len(selected)==60:break
for i,a in selected[:30]:
 j=R.choice([k for k in range(len(files)) if k!=i and len(corpus[k])>60])
 add('Attribution','Source of filtered phrase "'+' '.join(a[4:9])+'"?',f'F{i+1}',f'F{j+1}')
for i,a in selected[30:]:add('Sequence',f'F{i+1} next filtered token after "'+' '.join(a[4:10])+'"?',a[10],a[14])
assert len(Q)==300
R.shuffle(selected)
P('questions.txt').write_text('\n'.join(Q))
P('key.json').write_text(json.dumps([K,C]))
P('evidence.txt').write_text('\n'.join(out+['F%d '%(i+1)+' '.join(a) for i,a in selected]),encoding='utf8')

