import unittest,tempfile,csv
from unittest.mock import patch
from pathlib import Path
import radar32 as r
def t(k):
 return dict(variant=k,units='100000000',decimals=6,buyOutTime=0,fillID='test')
def tick(x,usd,ms=3000,impact=-1,initial=False):
 r.mark(x,dict(out=str(round(usd*1e6)),impact=impact,at=ms-100,received=ms,dex=0.1),10000,initial)
 return x.get('reason')
class Checks(unittest.TestCase):
 def test_tp(self):
  for i,k in enumerate(r.MODES):
   self.assertEqual(tick(t(k),[12,13,15][i]),'TP')
   self.assertIsNone(tick(t(k),[11.999,12.999,14.999][i]))
 def test_sl(self):
  for i,k in enumerate(r.MODES):
   p=t(k);self.assertEqual(tick(p,[8.6,8.1,7.1][i]),'SL');self.assertAlmostEqual(p['slOver'],4)
 def test_time(self):
  for k,(_,_,sec) in r.MODES.items():
   self.assertIsNone(tick(t(k),10,sec*1000-1));self.assertEqual(tick(t(k),10,sec*1000),'timeout')
 def test_unavailable(self):
  x=t('A');r.mark(x,dict(error='HTTP 429',at=100,received=200),None,True)
  self.assertTrue(x['pending']);self.assertNotIn('net',x);self.assertIsNone(x['mark'])
  self.assertEqual(tick(t('B'),9,impact=15.1),'გაუყიდავი')
 def test_measure(self):
  x=t('A');tick(x,9.75,initial=True)
  self.assertAlmostEqual(x['entryCost'],2.5);self.assertAlmostEqual(x['sellGap'],-2.5)
  self.assertEqual(r.costs([x]*3)['entries'],1);self.assertEqual(x['sellImpact'],-1)
 def test_storage(self):
  with tempfile.TemporaryDirectory() as d:
   bot=r.Radar(d);a='A'*44
   row=dict(mint=a,L=30000,pool='Y'*40,h=1,c=8,buys=50,sells=15,V=90000)
   def fake(a,b,n,pool,signal=None):
    if signal:return dict(at=signal+6000,received=signal+6100,impact=-.5,dex=.1,dexTime='t',out='100000000')
    return dict(at=r.now(),received=r.now(),impact=-1,dex=.1,dexTime='t',out='9750000')
   with patch.object(r,'market',return_value={a:row}),patch.object(r,'slot'),patch.object(r,'get',side_effect=[[dict(id=a,decimals=6)],{}]),patch.object(r.time,'sleep'),patch.object(r,'pairquote',side_effect=fake):
    bot.tick()
   self.assertEqual(len(bot.trades),12);self.assertEqual(len(set(x['fillID'] for x in bot.trades)),1)
   self.assertEqual(len((Path(d)/'summary.csv').read_text().splitlines()),19)
   bot.db.close();bot.lock.close()
   bot=r.Radar(d);self.assertEqual(len(bot.trades),12)
   with patch.object(r,'market',return_value={}),patch.object(r,'pairquote',return_value=dict(at=r.now(),received=r.now(),impact=-2,out='8765000')) as q:bot.tick()
   self.assertEqual(q.call_count,1);self.assertEqual(sum(bool(x.get('exit')) for x in bot.trades),4)
   bot.db.close();bot.lock.close()

import io,urllib.error
class RetryTests(unittest.TestCase):
 def test_codes(self):
  with patch.object(r,'slot'):
   for status in (400,422,429,500,503,408):
    err=urllib.error.HTTPError('url',status,'failure',{},io.BytesIO(b'{"errorCode":"NO_ROUTES_FOUND"}'))
    with patch.object(r,'get',side_effect=err):
     self.assertEqual(r.quote('x','y','1')['error'],'NO_ROUTE' if status in (400,422) else 'HTTP '+str(status))
   for payload in ({},{'routePlan':[]},{'inputMint':'z','errorCode':'NO_ROUTE'}):
    with patch.object(r,'get',return_value=payload):
     self.assertEqual(r.quote('x','y','1')['error'],'INVALID_QUOTE')
 def test_scenarios(self):
  with tempfile.TemporaryDirectory() as d:
   bot=r.Radar(d)
   for sequence,status in [(['HTTP 429','timeout','HTTP 503'],'pending'),(['NO_ROUTE']*3,'loss'),(['HTTP 500','NO_ROUTE','NO_ROUTE'],'pending'),(['timeout',15],'ok'),([-15.01],'loss'),(['NO_ROUTE','NO_ROUTE',0],'ok')]:
    qs=[dict(at=1,received=2,**(dict(error=e) if isinstance(e,str) else dict(impact=e,out='9900000'))) for e in sequence]
    with patch.object(r,'pairquote',side_effect=qs),patch.object(r.time,'sleep') as pause:
     q=bot.sell('x','1','pool')
     self.assertEqual(pause.call_count,len(qs)-1)
     self.assertTrue(all(5<=v.args[0]<=10 for v in pause.call_args_list))
     p=t('A');r.mark(p,q,None)
     self.assertEqual('pending' if p['pending'] else 'loss' if p.get('net')==-10 else 'ok',status)
     if p['pending']:
      self.assertIsNone(r.calculate([p])['equity']);self.assertNotIn('exit',p)
      tick(p,9.9);self.assertFalse(p['pending']);self.assertEqual(p['mark'],9.9)
   bot.db.close();bot.lock.close()

if __name__=='__main__':unittest.main()
