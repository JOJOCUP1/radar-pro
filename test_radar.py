import csv, tempfile, unittest, time
from unittest.mock import patch
from pathlib import Path
import radar as r
class Test(unittest.TestCase):
 def test_quotes(self):
    for impact,expected in [(15,'timeout'),(-15.1,'გაუყიდავი'),(0,'timeout')]:
        t={'buyOutTime':0}
        r.mark(t,dict(at=180000,received=180001,impact=impact,out='10000000'),None)
        self.assertEqual(t['reason'],expected)
    t={};r.mark(t,dict(at=0,received=0,error='HTTP 429'),None);self.assertEqual(t['net'],-10)
    for n,reason in [('12000000','TP'),('9000000','SL')]:
        t={};r.mark(t,dict(at=1,received=2,impact=0,out=n),None);self.assertEqual(t['reason'],reason)
 def test_timing(self):
    response=dict(inputMint=r.USD,outputMint='x',inAmount='10000000',outAmount='209182729203900234',priceImpactPct='0.16',routePlan=[1])
    with patch.object(r,'get',return_value=response) as g,patch.object(r,'slot'),patch.object(r,'now',return_value=20000):
        for d in [4000,10001]:self.assertEqual(r.quote(r.USD,'x','10000000',20000-d)['error'],'STALE_SIGNAL')
        g.assert_not_called()
        for d in [5000,10000]:
            q=r.quote(r.USD,'x','10000000',20000-d)
            self.assertEqual(q['impact'],16);self.assertEqual(q['out'],response['outAmount'])
        self.assertEqual(r.quote(r.USD,'x','1')['error'],'NO_ROUTE')
 def test_filter(self):
    m=dict(mintOff=True,freezeOff=True,lockPct=100,top10=29.99)
    self.assertTrue(r.safe(dict(L=20000),m))
    self.assertFalse(r.safe(dict(L=19999),m))
    for k,v in [('top10',30),('top10',None),('lockPct',99),('mintOff',False),('freezeOff',False)]:
        self.assertFalse(r.safe(dict(L=20000),dict(m,**{k:v})))
 def test_db(self):
    with tempfile.TemporaryDirectory() as d:
        b=r.Radar(d);a='X'*40;row=dict(mint=a,L=30000,pool='Y'*40,h=1,c=8,V=80000,buys=50,sells=15)
        with patch.object(r,'market',return_value={a:row}),patch.object(r,'slot'),patch.object(r,'get',side_effect=[[],{}]),patch.object(r.time,'sleep'),patch.object(r,'quote',side_effect=[dict(at=6000,received=6200,impact=1,out='12345678901234567'),dict(at=7000,received=7100,impact=1,out='9910000')]):
            b.tick()
        self.assertEqual(len(b.trades),4);b.db.close();b.lock.close()
        b=r.Radar(d)
        with patch.object(r,'market',return_value={}),patch.object(r,'quote',return_value=dict(at=9000,received=9200,error='NO_ROUTE')) as q:
            b.tick();q.assert_called_once_with(a,r.USD,'12345678901234567')
        self.assertTrue(all(t['net']==-10 for t in b.trades))
        self.assertEqual(len((Path(d)/'overlap.csv').read_text().splitlines()),2)
        b.db.close();b.lock.close()
 def test_stats(self):
    s=r.calculate([{'exit':'yes','net':n} for n in [-1,2,8]])
    self.assertEqual((s['median'],s['withoutBest'],s['equity']),(2,1,1009))
if __name__=='__main__':unittest.main()
