import json,re,pathlib
p=pathlib.Path
k,c=json.loads(p('key.json').read_text())
q=p('questions.txt').read_text().splitlines()
assert len(q)==len(set(q))==len(k)==300
for i,s in enumerate(q[:150]):
 t,a=s.split(' A=');a,b=a.split(' B=')
 v=list(map(int,re.findall(r'\d+',t)))[1:]
 if i<30:r=sum(x*y for x,y in zip(v[:3],v[3:]))
 elif i<60:r=v[1]-v[0]
 elif i<90:r=v[0]+v[1]-v[2]
 elif i<120:r=max((e,x) for x,e,w in zip(v[:3],v[3:6],v[6:9]) if e<=v[9] and w<=v[10])[1]
 else:r=min({'literal':v[0]*v[1],'pattern':v[0]*v[2]+v[3]},key={'literal':v[0]*v[1],'pattern':v[0]*v[2]+v[3]}.get)
 assert str(r)==(a if k[i]=='A' else b),(i,s,r)
print('150 independent transfer checks passed')
lines=p('evidence.txt').read_text(encoding='utf8').splitlines()
stats={l.split()[0]:l.split(' | ') for l in lines[:15]}
for i,s in enumerate(q[150:],150):
 t,opts=s.split(' A=');a,b=opts.split(' B=')
 if i<210:
  r=max([a,b],key=lambda x:int(stats[x][1 if i<180 else 3].split()[0]))
 elif i<240:
  f=dict(u.split(':') for u in stats[t.split()[-1][:-1]][4].split());r=max([a,b],key=lambda x:int(f[x]))
 else:
  phrase=t.split('"')[1];matches=[l for l in lines[15:] if phrase in l]
  r=matches[0].split()[0] if i<270 else matches[0].split(phrase)[1].split()[0]
 assert r==(a if k[i]=='A' else b),(i,s,r)
print('150 packet checks passed')
