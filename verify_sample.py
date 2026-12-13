from pathlib import Path
import csv,statistics,collections
from radar31 import MODES,PLANS,export
def read(n):
 with open(n,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
rows=read('sample-trades.csv')
groups=collections.defaultdict(list)
unique={}
for t in rows:
 groups[t['strategy'],t['fillID']].append(t)
 unique[t['fillID']]=t
 assert 5000<=int(t['delayMs'])<=10000
 if t['entryCost']:assert abs(float(t['entryCost'])-(10-float(t['firstReverse']))*10)<1e-6
 for side in ['Buy','Sell']:
  key=side.lower()
  if t[key+'Gap']:
   assert abs(float(t[key+'Gap'])-(float(t[key+'Px'])/float(t['dex'+side])-1)*100)<1e-6
 if t['reason']=='SL':assert abs(float(t['slOver'])-(-float(t['net'])*10-float(t['sl'])))<1e-6
for v in groups.values():
 assert sorted(t['variant'] for t in v)==['A','B','C']
 assert len(set((t['units'],t['entry'],t['buyImpact']) for t in v))==1
def avg(x):return round(statistics.mean(x),6) if x else None
cs=[float(t['entryCost']) for t in unique.values() if t['entryCost']]
print(len(rows),len(groups),len(unique),len(cs),avg(cs),sum(x>0 for x in cs),avg([x for x in cs if x>0]))
print('gap records',sum(bool(x['buyGap']) for x in unique.values()),sum(bool(x['sellGap']) for x in unique.values()))
report=[]
for k in MODES:
 sub=[x for x in rows if x['variant']==k];sl={x['fillID']:float(x['slOver']) for x in sub if x['reason']=='SL'}
 print(k,collections.Counter(x['reason'] for x in sub),len(sl),avg(list(sl.values())))
 for name in PLANS:
  g=[x for x in sub if x['strategy']==name];p=[float(t['net']) for t in g if t['exit']]
  equity=round(1000+sum(float(t['mark'])-10 for t in g),6) if all(t['mark'] for t in g) else None
  if name=='Control':base=equity
  report.append(dict(variant=k,strategy=name,positions=len(g),closed=len(p),realized=round(sum(p),6),equityAtLastMarks=equity,controlDelta=round(equity-base,6) if equity and base else None,initialCostPct=avg([float(t['entryCost']) for t in g if t['entryCost']]),slOverPP=avg([float(t['slOver']) for t in g if t['reason']=='SL'])))
export(Path('sample-summary.csv'),list(report[0]),report)
