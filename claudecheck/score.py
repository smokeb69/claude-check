from pathlib import Path as P
import json,csv,re
def answers(p,n):
 a=''.join(P(p).read_text(encoding='utf-8-sig').split())
 assert len(a)==300 and set(a)<=set('ABCD'[:n])
 return a
allrows=[]
for r in [1,2]:
 d=P(f'round{r}')
 key,cats=json.loads((d/('key.json' if r==1 else 'answers.json')).read_text())
 a,b=[answers(d/f'{x}.txt',2*r) for x in ['loaded','clean']]
 tasks=(d/('questions.txt' if r==1 else 'tasks.txt')).read_text().splitlines()
 rule=''
 rows=[]
 for t in tasks:
  if not t[0].isdigit():rule=t.split(' | ')[1];continue
  i=len(rows)
  assert int(t.split()[0])==i+1
  rows.append([r,i+1,cats[i],rule,t,key[i],a[i],b[i],int(a[i]==key[i]),int(b[i]==key[i])])
 assert len(rows)==300
 allrows.extend(rows)
def write(p,rr):
 with open(p,'w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow('round item category rule prompt key loaded clean loaded_ok clean_ok'.split());w.writerows(rr)
write('round2/paired.csv',rows);write('combined.csv',allrows)
def stat(name,rr):
 a=sum(x[-2] for x in rr);b=sum(x[-1] for x in rr);n=len(rr)
 u=sum(x[-2]>x[-1] for x in rr);v=sum(x[-2]<x[-1] for x in rr)
 assert u-v==a-b
 return f'|{name}|{n}|{a} ({100*a/n:.2f}%)|{b} ({100*b/n:.2f}%)|{100*(a-b)/n:+.2f}|{u}|{v}|'
head='|Group|Tasks|Loaded|Clean|Gap (pp)|Loaded only|Clean only|\n|---|---:|---:|---:|---:|---:|---:|'
s=[head,stat('Pilot',allrows[:300]),stat('Intensive',rows),stat('Combined',allrows),stat('All synthetic',allrows[:150]+rows),stat('Pilot source questions',allrows[150:300]),'',head]
for i in range(0,300,30):s.append(stat(rows[i][2],rows[i:i+30]))
P('scores.md').write_text('\n'.join(s))
print('\n'.join(s))
