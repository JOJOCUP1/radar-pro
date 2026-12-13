import csv,statistics
from collections import defaultdict
from decimal import Decimal
import radar as r
from datetime import datetime
def read(name):
 with open(name,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
rows=read('trades.csv')
shared=defaultdict(set)
for x in rows:
 shared[x['mint']].add(x['strategy'])
 assert 5000<=int(x['delayMs'])<=10000 and int(x['units'])>0
 assert round((datetime.fromisoformat(x['requested'].replace('Z','+00:00'))-datetime.fromisoformat(x['signal'].replace('Z','+00:00'))).total_seconds()*1000)==int(x['delayMs'])
 if x['strategy']=='Safe':
  assert x['mintOff']==x['freezeOff']=='true' and float(x['lockPct'])==100 and float(x['top10'])<30 and float(x['liquidity'])>=20000
 if x['exit']:
  q={'at':0,'received':int(x['markTime']),'impact':float(x['sellImpact'] or 0),'out':str(int(Decimal(x['returnedUSDC'])*1000000)),'error':x['error']}
  t={'buyOutTime':int(x['buyOutTime'])};r.mark(t,q,None)
  assert t['reason']==x['reason'] and abs(t['net']-float(x['net']))<1e-7
assert {k:len(v) for k,v in shared.items() if len(v)>1}=={x['mint']:int(x['count']) for x in read('overlap.csv')}
print(len(rows),len(shared),min(int(t['delayMs']) for t in rows),max(int(t['delayMs']) for t in rows))
out=[]
for name in r.PLANS:
 a=[t for t in rows if t['strategy']==name];p=[float(t['net']) for t in a if t['exit']]
 eq=round(1000+sum(p)+sum(float(t['mark'])-10 for t in a if not t['exit']),6) if all(t['mark'] for t in a) else None
 if name=='Control':ref=eq
 out.append(dict(strategy=name,closed=len(p),active=len(a)-len(p),net=round(sum(p),6),median=statistics.median(p) if p else None,withoutBest=round(sum(p)-max(p),6) if len(p)>1 else None,equity=eq,delta=round(eq-ref,6) if eq!=None and ref!=None else None,unsellable=sum(t['reason']=='გაუყიდავი' for t in a)))
 print(out[-1])
from pathlib import Path
r.export(Path('summary.csv'),list(out[0]),out)
