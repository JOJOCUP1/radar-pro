import unittest,tempfile,csv
from unittest.mock import patch
from pathlib import Path
import radar31 as r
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
  self.assertEqual(x['net'],-10);self.assertIsNone(x['entryCost']);self.assertIsNone(x['slOver'])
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
if __name__=='__main__':unittest.main()
