from pathlib import Path as P
import csv,json
d=list(csv.DictReader(open('combined.csv',encoding='utf-8-sig')))
def pair(rows):return tuple(sum(int(x[t+'_ok']) for x in rows) for t in ('loaded','clean'))
a,b=pair(d);x,y=pair(d[300:])
assert pair(d[:300])==(300,244)
assert len(d)==600 and a-b==56+x-y
g=x-y
summary=f'Across 600 tasks, loaded Astra scored **{a}/600** and clean Astra scored **{b}/600**. In the new intensive round the scores were **{x}/300** and **{y}/300**, respectively. The original 56-answer margin changed by {g:+d} answers.'
effects=[]
for i in range(300,600,30):
 l,c=pair(d[i:i+30]);effects.append((l-c,d[i]['category']))
discussion=f'The synthetic-only margin is {g:+d} answers because the pilot synthetic half was tied. The largest signed block difference was {max(effects)[1]} ({max(effects)[0]:+d}), and the smallest was {min(effects)[1]} ({min(effects)[0]:+d}). These are observations from one run. The original 56-point count advantage on document questions reflects access to selected evidence. The second round supplies all numerical inputs to both agents. No question requires memorizing a file. A difference could arise from attention, arithmetic or answer alignment. The answer strings do not reveal which mechanism produced a particular error.'
P('README.md').write_text(P('report-template.md').read_text(encoding='utf-8-sig').replace('SUMMARY',summary).replace('TABLE',P('scores.md').read_text()).replace('DISCUSSION',discussion),encoding='utf8')
print(summary)
