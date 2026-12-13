from pathlib import Path
p=Path("radar31.py")
s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
rep('def quote(','''def no_route(o):
    if not isinstance(o,dict) or o.get('outAmount'):return False
    pattern=r'NO_ROUTES?_FOUND|NO_ROUTE|COULD_NOT_FIND_ANY_ROUTE|no routes? found(?: for (?:this|the) (?:swap|pair))?|could not find any route|no routes? available'
    return any(re.fullmatch('(?:'+pattern+')[.!]?',str(o.get(k)).strip(),re.I) for k in ('errorCode','code','error','message','errorMessage')) or (isinstance(o.get('error'),dict) and no_route(o['error']))
def quote(''')
rep("        o=get(f'{JUP}swap/v2/order?inputMint={a}&outputMint={b}&amount={n}&slippageBps=100')","""        try:o=get(f'{JUP}swap/v2/order?inputMint={a}&outputMint={b}&amount={n}&slippageBps=100')
        except urllib.error.HTTPError as e:
            if e.code not in (400,422):raise
            o=json.load(e)
            if not no_route(o):raise
        if no_route(o):return dict(at=at,received=now(),error='NO_ROUTE')""")
rep("or not o.get('routePlan')","or not isinstance(o.get('routePlan'),list) or not o['routePlan']")
rep("raise ValueError('NO_ROUTE')","raise ValueError('INVALID_QUOTE')")
rep("metadataAt source'", "metadataAt source pending attempts lastApi apiCount legacyExit legacyError'")
rep('return dict(active=len(opened)',"""return dict(apiPending=sum(bool(t.get('pending')) for t in opened),impactLoss=sum(t.get('error')=='IMPACT_GT_15' for t in rows),routeLoss=sum(t.get('error')=='NO_ROUTE' and bool(t.get('exit')) for t in rows),active=len(opened)""")
rep("    fail=q.get('error')", """    t.update(attempts=q.get('attempts',1),pending=False,error='')
    if q.get('apiLog'):
        t.update(apiCount=t.get('apiCount',0)+1,lastApi=q['apiLog'])
    if q.get('error') and not (q['error']=='NO_ROUTE' and q.get('confirmed')):
        t.update(mark=None,markTime=None,sellImpact=None,sellPx=None,sellGap=None,pending=True,exitRequest=iso(q['at']),error='API შეცდომა • '+q.get('apiLog',q['error']))
        return ''
    fail=q.get('error')""")
rep('        self.peak={};self.dd={}',"""        self.db.execute('CREATE TABLE IF NOT EXISTS sell_api(time TEXT,mint TEXT,recovered INTEGER,details TEXT)')
        for t in self.trades:
            if t.get('reason')!='გაუყიდავი' or abs(t.get('sellImpact') or 0)>15 or t.get('confirmedRoute'):continue
            t.update(legacyExit=t['exit'],legacyError=t.get('error'),mark=None,pending=True,error='API შეცდომა • 3.1')
            for k in ('exit','reason','net','returnedUSDC','exitLiquidity','markTime'):t.pop(k,None)
            self.save(t)
        self.db.commit()
        self.peak={};self.dd={}""")
rep('    def buy(self,r,ids,m):',"""    def sell(self,a,n,pool):
        failures=[]
        for attempt in range(1,4):
            if attempt>1:time.sleep(6)
            q=dict(pairquote(a,USD,n,pool),attempts=attempt)
            self.log(a,'SELL',n,q)
            if not q.get('error'):break
            failures.append(q['error'])
            label='NO_ROUTE' if q['error']=='NO_ROUTE' else 'API შეცდომა'
            self.error(a,f'{label} SELL {attempt}/3 {q["error"]}')
        q['confirmed']=failures==['NO_ROUTE']*3
        if any(e!='NO_ROUTE' for e in failures):
            q['apiLog']=' / '.join(failures)
            self.db.execute('INSERT INTO sell_api VALUES(?,?,?,?)',(iso(now()),a,int(not q.get('error')),q['apiLog']))
        return q
    def buy(self,r,ids,m):""")
rep("        check=pairquote(a,USD,q['out'],r['pool'])\n        self.log(a,'SELL',q['out'],check)","        check=self.sell(a,q['out'],r['pool'])")
rep("q=pairquote(a,USD,n,group[0]['pool']);self.log(a,'SELL',n,q)","q=self.sell(a,n,group[0]['pool'])")
rep("    usd=0 if fail", "    if fail=='NO_ROUTE':t['confirmedRoute']=True\n    usd=0 if fail")
rep("        for name,keys,items in [('costs'", """        events,recovered=self.db.execute('SELECT count(*),coalesce(sum(recovered),0) FROM sell_api').fetchone()
        health=dict(lossPositions=sum(r['unsellable'] for r in rows),impact=sum(r['impactLoss'] for r in rows),noRoute=sum(r['routeLoss'] for r in rows),apiPending=sum(r['apiPending'] for r in rows),apiEvents=events,recovered=recovered,exhausted=events-recovered)
        print(health,flush=True)
        for name,keys,items in [('health',list(health),[health]),('costs'""")
Path('radar32.py').write_text(s,encoding='utf8')
t=Path('test_radar31.py').read_text(encoding='utf8').replace('import radar31','import radar32').replace("self.assertEqual(x['net'],-10);self.assertIsNone(x['entryCost']);self.assertIsNone(x['slOver'])","self.assertTrue(x['pending']);self.assertNotIn('net',x);self.assertIsNone(x['mark'])")
Path('test_radar32.py').write_text(t,encoding='utf8')
