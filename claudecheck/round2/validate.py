from pathlib import Path
from statistics import median
import json
keys,cats=json.loads(Path('answers.json').read_text())
items=[x for x in Path('tasks.txt').read_text().splitlines() if ' / ' in x]
assert len(set(items))==len(keys)==300
for i,line in enumerate(items):
 left,opts=line.split(' / ');a=list(map(int,left.split()[1].split(',')));choices=list(map(int,opts.split()))
 assert len(set(choices))==4 and int(left.split()[0])==i+1
 b=i//30
 v=0
 if b==0:v=sum(x*2**j for j,x in enumerate(a))//128
 if b==1:v=sum(max(x,y)-min(x,y) for x,y in zip(a,a[1:]))
 if b==2:
  for x,y in zip(a[::2],a[1::2]):v=max(0,min(20,v+x)-y)
 if b==3:
  for x,y in zip(a[::2],a[1::2]):
   if v<x<=15 and y<=12:v=x
 if b==4:
  for x,y in zip(a[::2],a[1::2]):v+=x*y-max(0,x*(y-3)-23)
 if b==5:
  for j in range(5):v+=abs(median(a[j:j+3])-a[j+3])>5
 if b==6:
  last={}
  for j,x in enumerate(a):
   x%=5;v+=x not in sorted(last,key=last.get,reverse=True)[:3];last[x]=j
 if b==7:v=min(min(a[0]+a[2],a[1]+a[4])+a[6],min(a[0]+a[3],a[1]+a[5])+a[7])
 if b==8:
  for t in range(4):v+=next((a[j+1] for j in [6,4,2,0] if a[j]%4==t),0)
 if b==9:
  for j in range(1,5):v+=max(sum(a[k:2*j:2])-sum(a[k+1:2*j:2]) for k in range(0,2*j+1,2))
 assert choices['ABCD'.index(keys[i])]==v,(i,line,v)
print('300 keys validated')
