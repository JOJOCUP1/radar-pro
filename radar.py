"""Radar PRO 3. Python 3.10+, standard library. Read-only paper trading."""
import argparse, csv, json, math, os, re, sqlite3, statistics, time, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
from decimal import Decimal
USD='EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v'
JUP='https://api.jup.ag/'
DEX='https://api.dexscreener.com/'
PLANS=['Control','Momentum','Dip','Buy Pressure','High Volume','Safe']
REASONS=['Base filters','5m +3..35%','5m -35..-3%','20+ swaps and buys >=1.5x sells','1h turnover >=2x liquidity, 5m positive','Authorities off, LP 100%, top10 <30%, liquidity >=20k']
FIELDS='mint strategy signal requested entry exit entryReason reason liquidity exitLiquidity holders top10 buyImpact sellImpact units spentUSDC returnedUSDC net pool mintOff freezeOff lockPct delayMs error mark markTime exitRequest buyOutTime metadataAt source'.split()
def now():return time.time_ns()//1000000
def iso(t):return datetime.fromtimestamp(t/1000,timezone.utc).isoformat(timespec='milliseconds')
def num(v):return type(v) in (float,int) and math.isfinite(v)
def valid(s):return bool(re.fullmatch('[1-9A-HJ-NP-Za-km-z]{32,44}',s or ''))
def get(url):
    headers={'Accept':'application/json','User-Agent':'RadarPaper/3'}
    if url.startswith(JUP) and os.getenv('JUP_API_KEY'):headers['x-api-key']=os.environ['JUP_API_KEY']
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=11) as f:return json.load(f)
def err(e):return 'HTTP '+str(e.code) if isinstance(e,urllib.error.HTTPError) else str(e)[:160]
next_call=0
def slot():
    global next_call
    time.sleep(max(0,next_call-time.monotonic()))
    next_call=time.monotonic()+2.2
def quote(a,b,n,signal=None):
    slot()
    at=now()
    if signal is not None and not 5000<=at-signal<=10000:return dict(error='STALE_SIGNAL',at=at,received=at)
    try:
        o=get(f'{JUP}swap/v2/order?inputMint={a}&outputMint={b}&amount={n}&slippageBps=100')
        if o.get('inputMint')!=a or o.get('outputMint')!=b or str(o.get('inAmount'))!=str(n) or not o.get('routePlan') or not str(o.get('outAmount')).isdigit() or int(o['outAmount'])<=0:raise ValueError('NO_ROUTE')
        impact=float(o['priceImpact']) if num(o.get('priceImpact')) else float(Decimal(str(o['priceImpactPct']))*100)
        if not math.isfinite(impact):raise ValueError('NO_IMPACT')
        return dict(out=str(o['outAmount']),impact=impact,at=at,received=now())
    except Exception as e:return dict(at=at,received=now(),error=err(e))
def meta(r,x,j):
    lp=next((m.get('lp') or {} for m in x.get('markets') or [] if m.get('pubkey')==r['pool']),{})
    owners=defaultdict(float)
    for t in x.get('topHolders') or []:
        if t.get('owner') and num(t.get('pct')) and t['pct']>=0:owners[t['owner']]+=t['pct']
    top=sum(sorted(owners.values(),reverse=True)[:10]) if len(owners)>=10 else None
    token=x.get('token') or {}
    return dict(mintOff=token.get('mintAuthority',1) is None,freezeOff=token.get('freezeAuthority',1) is None,lockPct=lp.get('lpLockedPct'),top10=top,holders=j.get('holderCount',x.get('totalHolders')),metadataAt=iso(now()),source='RugCheck + Jupiter if available' if token else 'Jupiter only / missing')
def safe(r,m):return r['L']>=20000 and m['mintOff'] and m['freezeOff'] and m['lockPct']==100 and num(m['top10']) and 0<m['top10']<30
def eligible(r):return r['L']>=5000 and 1/12<=r['h']<=72 and min(r['buys'],r['sells'])>=3 and num(r['c']) and abs(r['c'])<80 and r['V']>0
def match(i,r):
    c,b,s=r['c'],r['buys'],r['sells']
    return [True,3<=c<=35,-35<=c<=-3,b>=1.5*s and b+s>=20,r['V']>=2*r['L'] and c>0][i]
def market(watch):
    profiles=get(DEX+'token-profiles/latest/v1')
    ids=list(dict.fromkeys(watch+[p['tokenAddress'] for p in profiles if p.get('chainId')=='solana' and valid(p.get('tokenAddress'))]))[:60]
    rows={}
    for k in range(0,len(ids),30):
        for p in get(DEX+'tokens/v1/solana/'+','.join(ids[k:k+30])):
            a=p.get('baseToken',{}).get('address')
            if a not in ids or a==USD or p.get('chainId')!='solana' or not valid(p.get('pairAddress')) or not float(p.get('priceUsd') or 0)>0:continue
            L=(p.get('liquidity') or {}).get('usd') or 0
            if a in rows and L<=rows[a]['L']:continue
            t=(p.get('txns') or {}).get('m5') or {}
            rows[a]=dict(mint=a,pool=p['pairAddress'],L=L,h=(now()-(p.get('pairCreatedAt') or 0))/3600000,buys=t.get('buys',0),sells=t.get('sells',0),V=(p.get('volume') or {}).get('h1') or 0,c=(p.get('priceChange') or {}).get('m5'))
    return rows
def calculate(rows):
    closed=[t['net'] for t in rows if t.get('exit')]
    opened=[t for t in rows if not t.get('exit')]
    net=round(sum(closed),6)
    eq=None if any(t.get('mark') is None or now()-t['markTime']>180000 for t in opened) else round(1000+net+sum(t['mark']-10 for t in opened),6)
    return dict(active=len(opened),closed=len(closed),equity=eq,net=net,median=statistics.median(closed) if closed else None,withoutBest=round(net-max(closed),6) if len(closed)>1 else None,unsellable=sum(t.get('reason')=='გაუყიდავი' for t in rows),wins=sum(v>0 for v in closed))
def mark(t,q,L):
    fail=q.get('error') or ('IMPACT_GT_15' if abs(q['impact'])>15 else '')
    usd=0 if fail else int(q['out'])/1e6
    why='გაუყიდავი' if fail else 'TP' if usd>=12 else 'SL' if usd<=9 else 'timeout' if q['received']-t['buyOutTime']>=180000 else ''
    t.update(mark=usd,markTime=q['received'],sellImpact=q.get('impact'),exitRequest=iso(q['at']))
    if why:t.update(exit=iso(q['received']),reason=why,net=round(usd-10,6),returnedUSDC=usd,exitLiquidity=L,error=fail)
    return fail
def export(path,keys,items):
    tmp=path.with_suffix('.tmp')
    with tmp.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(keys)
        for t in items:
            row=[t.get(k) for k in keys]
            w.writerow(["'"+v if isinstance(v,str) and v.startswith(('=','+','-','@')) else v for v in row])
    tmp.replace(path)
class Radar:
    def __init__(self,folder):
        self.folder=Path(folder);self.folder.mkdir(parents=True,exist_ok=True)
        self.lock=(self.folder/'radar.lock').open('a+b')
        if os.name=='nt':
            import msvcrt
            self.lock.seek(0)
            msvcrt.locking(self.lock.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl
            fcntl.flock(self.lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        self.db=sqlite3.connect(self.folder/'paper.sqlite')
        self.db.executescript("""PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS trades(id INTEGER PRIMARY KEY,payload TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS errors(time TEXT,mint TEXT,message TEXT);
        CREATE TABLE IF NOT EXISTS samples(time TEXT,plan TEXT,equity REAL,drawdown REAL);
        CREATE TABLE IF NOT EXISTS quotes(time TEXT,mint TEXT,side TEXT,amount TEXT,result TEXT);""")
        self.trades=[dict(json.loads(blob),id=i) for i,blob in self.db.execute('SELECT id,payload FROM trades')]
        self.peak={};self.dd={}
        for p in PLANS:
            peak,dd=self.db.execute('SELECT max(equity),max(drawdown) FROM samples WHERE plan=?',(p,)).fetchone()
            self.peak[p]=max(1000,peak or 0);self.dd[p]=dd or 0
    def error(self,a,e):
        self.db.execute('INSERT INTO errors VALUES(?,?,?)',(iso(now()),a,str(e)));self.db.commit()
        print(iso(now()),a,e,flush=True)
    def save(self,t):
        blob=json.dumps(t,ensure_ascii=False)
        if 'id' in t:self.db.execute('UPDATE trades SET payload=? WHERE id=?',(blob,t['id']))
        else:
            t['id']=self.db.execute('INSERT INTO trades(payload) VALUES(?)',(blob,)).lastrowid
            self.trades.append(t)
    def by(self,i):return [t for t in self.trades if t['strategy']==PLANS[i]]
    def can(self,i,r):
        b=self.by(i);v=calculate(b)
        return v['active']<5 and v['equity'] is not None and v['equity']>=10*(v['active']+1) and self.dd[PLANS[i]]<.05 and not any(t['mint']==r['mint'] and (not t.get('exit') or now()-t['buyOutTime']<86400000) for t in b)
    def log(self,a,side,n,q):self.db.execute('INSERT INTO quotes VALUES(?,?,?,?,?)',(iso(q['at']),a,side,n,json.dumps(q)))
    def buy(self,r,ids,m):
        a=r['mint'];signal=now();time.sleep(6)
        q=quote(USD,a,'10000000',signal)
        self.log(a,'BUY','10000000',q)
        if q.get('error'):self.error(a,q['error']);return
        opened=[]
        for i in ids:
            self.save(dict(mint=a,strategy=PLANS[i],signal=iso(signal),requested=iso(q['at']),entry=iso(q['received']),entryReason=REASONS[i],liquidity=r['L'],pool=r['pool'],buyImpact=q['impact'],units=q['out'],spentUSDC=10,delayMs=q['at']-signal,buyOutTime=q['received'],**m))
            opened.append(self.trades[-1])
        self.db.commit()
        check=quote(a,USD,q['out'])
        self.log(a,'SELL',q['out'],check)
        for t in opened:
            fail=mark(t,check,r['L'])
            self.save(t)
        if fail:self.error(a,fail)
        self.db.commit()
    def report(self):
        rows=[];names=defaultdict(set)
        for t in self.trades:names[t['mint']].add(t['strategy'])
        for i,p in enumerate(PLANS):
            v=calculate(self.by(i));eq=v['equity']
            if i==0:ref=eq
            if eq is not None:
                self.peak[p]=max(self.peak[p],eq);self.dd[p]=max(self.dd[p],1-eq/self.peak[p])
            self.db.execute('INSERT INTO samples VALUES(?,?,?,?)',(iso(now()),p,eq,self.dd[p]))
            rows.append(dict(strategy=p,**v,aboveControl=round(eq-ref,6) if eq is not None and ref is not None else None,drawdown=self.dd[p]))
        self.db.commit()
        common=[dict(mint=a,count=len(ps),strategies=' / '.join(sorted(ps))) for a,ps in names.items() if len(ps)>1]
        for name,keys,items in [('trades',FIELDS,self.trades),('summary',list(rows[0]),rows),('overlap',['mint','count','strategies'],common)]:
            try:export(self.folder/(name+'.csv'),keys,items)
            except OSError as e:self.error('csv',e)
        print(iso(now()),'overlap',len(common),'equity',[(r['strategy'],r['equity']) for r in rows],flush=True)
    def tick(self):
        groups=defaultdict(list)
        for t in self.trades:
            if not t.get('exit'):groups[t['mint'],t['units']].append(t)
        try:rows=market(list(dict.fromkeys(a for a,n in groups)))
        except Exception as e:self.error('market',err(e));rows={}
        start=now()
        for (a,n),group in groups.items():
            q=quote(a,USD,n);self.log(a,'SELL',n,q)
            for t in group:
                r=rows.get(a,{})
                fail=mark(t,q,r.get('L') if r.get('pool')==t['pool'] else None)
                self.save(t)
            if fail:self.error(a,fail)
            self.db.commit()
        self.report()
        pool=sorted([r for r in rows.values() if eligible(r)],key=lambda r:(-r['L'],r['mint']))
        if not pool:return
        info={}
        try:
            slot()
            for j in get(JUP+'tokens/v2/search?query='+','.join(r['mint'] for r in pool)):info[j['id']]=j
        except Exception as e:self.error('metadata',err(e))
        batch=0
        for r in pool:
            if batch>=5 or now()-start>90000:break
            ids=[i for i in range(5) if self.can(i,r) and match(i,r)]
            if not ids and not (self.can(5,r) and r['L']>=20000):continue
            a=r['mint']
            try:
                x=get('https://api.rugcheck.xyz/v1/tokens/'+a+'/report')
                m=meta(r,x if x.get('mint')==a else {},info.get(a,{}))
            except Exception as e:self.error(a,err(e));m=meta(r,{},info.get(a,{}))
            if self.can(5,r) and safe(r,m):ids.append(5)
            if ids and now()-start<=90000:self.buy(r,ids,m);batch+=1
        self.report()
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--once',action='store_true');parser.add_argument('--folder',default=str(Path(__file__).parent/'records'))
    args=parser.parse_args();bot=Radar(args.folder)
    try:
        while True:
            start=time.monotonic()
            try:bot.tick()
            except (OSError,ValueError,TypeError,KeyError) as e:bot.error('tick',err(e))
            if args.once:break
            time.sleep(max(1,30-(time.monotonic()-start)%30))
    except KeyboardInterrupt:print('Stopped')
    finally:bot.db.close();bot.lock.close()
if __name__=='__main__':main()

