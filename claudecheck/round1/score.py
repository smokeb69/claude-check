from pathlib import Path as P
import json,math,csv,re
k,c=json.loads(P('key.json').read_text())
def load(n):
 s=re.sub(r'\s','',P(n+'.txt').read_text(encoding='utf-8-sig'))
 assert len(s)==300 and set(s)<=set('AB'),(n,len(s))
 return s
a,b=map(load,['loaded','clean'])
q=P('questions.txt').read_text().splitlines()
with open('paired.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['item','domain','key','loaded','clean','loaded_ok','clean_ok'])
 for i in range(300):w.writerow([q[i],c[i],k[i],a[i],b[i],int(a[i]==k[i]),int(b[i]==k[i])])
out=['|Block|N|Loaded|Clean|Gain pp|Loaded only|Clean only|','|---|---:|---:|---:|---:|---:|---:|']
for n,l,h in [(c[i],i,i+30) for i in range(0,300,30)]+[('Transfer',0,150),('Corpus',150,300),('Total',0,300)]:
 x,y,u,v=[sum(f(a[i]==k[i],b[i]==k[i]) for i in range(l,h)) for f in (lambda x,y:x,lambda x,y:y,lambda x,y:x and not y,lambda x,y:y and not x)]
 assert x-y==u-v
 out.append(f'|{n}|{h-l}|{x}|{y}|{100*(x-y)/(h-l):+.1f}|{u}|{v}|')
print('\n'.join(out))
P('results.md').write_text('\n'.join(out))
