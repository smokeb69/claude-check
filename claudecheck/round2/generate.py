from pathlib import Path as P
import random,json
r=random.Random(740312)
Q=[];K=[];labels=[];seen=set()
def block(name,rule,fn):
 Q.append(name+' | '+rule+' | choices A B C D in order')
 for _ in range(30):
  while True:
   a=[r.randint(2,19) for _ in range(8)]
   if tuple(a) not in seen:break
  seen.add(tuple(a))
  y=fn(a); base=y-r.randrange(4)
  opts=list(range(base,base+4));r.shuffle(opts)
  K.append('ABCD'[opts.index(y)]);labels.append(name)
  Q.append(str(len(K))+' '+','.join(map(str,a))+' / '+' '.join(map(str,opts)))
block('Decay','Start 0. For each x set s=floor(s/2)+x. Final s?',lambda a:__import__('functools').reduce(lambda s,x:s//2+x,a,0))
block('Innovation','Sum absolute differences of consecutive entries',lambda a:sum(abs(x-y) for x,y in zip(a,a[1:])))
block('Replay','Start 0. Alternate adding and subtracting entries starting +. Clamp to [0,20] AFTER each step',lambda a:__import__('functools').reduce(lambda s,p:min(20,max(0,s+(-1)**p[0]*p[1])),enumerate(a),0))
block('As-of','Four effective,arrival pairs. Latest effective <=15 with arrival <=12, default 0',lambda a:max([0]+[x for x,y in zip(a[::2],a[1::2]) if x<=15 and y<=12]))
block('Storage','Four count,bytes pairs. Sum min(count*bytes, 23+3*count) separately over pairs',lambda a:sum(min(x*y,23+3*x) for x,y in zip(a[::2],a[1::2])))
block('Anomaly','Count positions 4..8 whose value differs from median of previous three by >=6',lambda a:sum(abs(a[i]-sorted(a[i-3:i])[1])>=6 for i in range(3,8)))
def cache(a):
 c=[];cost=0
 for x in a:
  v=x%5
  if v in c:c.remove(v)
  else:cost+=1
  c=([v]+c)[:3]
 return cost
block('Eviction','Empty LRU cache capacity 3. Each request is x modulo 5. Total misses?',cache)
block('Lattice','Edges SA,SB,AC,AD,BC,BD,CT,DT respectively. Minimum directed S to T cost?',lambda a:min(a[0]+a[2]+a[6],a[0]+a[3]+a[7],a[1]+a[4]+a[6],a[1]+a[5]+a[7]))
block('Correction','Four id,value pairs. ID modulo 4. Last value wins per ID. Sum final values',lambda a:sum({x%4:y for x,y in zip(a[::2],a[1::2])}.values()))
block('Backlog','Queue starts 0. Four arrivals,service pairs. Add arrivals then serve up to service. Sum four POST-service queue lengths',lambda a:sum(__import__('itertools').accumulate([x-y for x,y in zip(a[::2],a[1::2])],lambda s,z:max(0,s+z),initial=0)))
P('tasks.txt').write_text('\n'.join(Q))
P('answers.json').write_text(json.dumps([K,labels]))
