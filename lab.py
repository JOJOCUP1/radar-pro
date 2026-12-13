from pathlib import Path
s=Path('RadarPro32.html').read_text(encoding='utf8')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def cut(a,b,c):
 global s
 i=s.index(a);s=s[:i]+c+s[s.index(b,i):]
rep('Solana Radar Pro','Radar PRO 3.2 • 24h')
rep('</h1>','</h1><i id="clock"></i><p id="diag"></p>')
rep('30 წთ</p>','30 წთ　 D • +15% / SL და trailing გარეშე / 5 წთ</p>')
rep('სამ დამოუკიდებელ','ოთხ დამოუკიდებელ')
rep('სამი ვარიანტი','ოთხი ვარიანტი')
rep('სამივეს','ოთხივეს')
cut(' Momentum •','</p></details>',""" სხვა სტრატეგიებზე ხარჯი ≤3%, top-10 ≤50% (გამორიცხულია იდენტიფიცირებული პულები და ბირჟები), პაუზა 30 წთ. Momentum+ • 5წ +5…25%, 1სთ დადებითი, ყიდვა ≥1.3×. Dip+ • 2–24სთ, 1სთ −40…−15%, 5წ ±3%, ≥$20k. ორივეზე ლიკვიდობა არ მცირდება. Buy Pressure+ • ≥30 ოპერაცია, ≥2×, +3…30%, ≥15 უნიკალური მყიდველი თუ ხელმისაწვდომია († გამოტოვებული). Graduation • pump.fun 10–60წ, ≥$15k, უფლებები გამორთული. Holder Growth • 15წ, ≥50 საწყისი, +20%, top-10 მცირდება. Safe Filter+ • უფლებები გამორთული, LP 100%, top-10 &lt;30%, ≥$20k, 1სთ დადებითი, ≥100 მფლობელი. Momentum+, Buy Pressure+, Holder Growth • A/B/C-ზე +10%-დან 15% ვარდნა პიკიდან.""")
rep('<th>დახურული</th>','<th>დახურული</th><th>TP / SL / trailing / timeout / −100%</th>')
rep('v.strategy,v.active,v.n,','v.strategy+(v.skippedBuyers?" †":""),v.active,v.n,[v.TP,v.SL,v.trailing,v.timeout,v.failed].join(" / "),')
rep('...v,...c,ddPct',"""...v,...c,...Object.fromEntries(['TP','SL','trailing','timeout'].map(k=>[k,part.trades.filter(t=>t.reason===k).length])),skippedBuyers:i===3&&(!lab.uniqueSeen||part.trades.some(t=>t.uniqueBuyers==null)),ddPct""")
rep('sec:1800}',"sec:1800},{id:'D',tp:15,sl:null,sec:300}")
rep('1000,1000,1000],drops:[0,0,0]', '1000,1000,1000,1000],drops:[0,0,0,0]')
rep("dbkey='RadarJup.v32'","dbkey='RadarJup.lab32.24h'")
rep("||localStorage.getItem('RadarJup.v31')","")
cut('function migrate()', 'function save()',"""const end=Date.parse(lab.started)+86400000;
lab.samples??={};lab.incidents??=0;lab.recovered??=0;lab.unresolved??=0;lab.skips??=0;lab.history=[];
""")
rep('ჟურნალი და 3.1-ის გადამოწმება','გაყიდვების ჟურნალი')
rep(",['3.1 · გაუქმებული −100%',restored.length]","")
rep("'3.1 • '+lab.history.length,","")
rep('function draw(){',"""function draw(){
 $('clock').textContent='24 სთ • '+new Date(lab.started).toLocaleString('ka-GE',{timeZone:'Asia/Tbilisi'})+' → '+new Date(end).toLocaleString('ka-GE',{timeZone:'Asia/Tbilisi'})+' თბილისი • '+(Date.now()<end?'დარჩა '+Math.ceil((end-Date.now())/60000)+' წთ':'შესვლები დასრულდა')+' • ხარჯით/უცნობი ფასით გამოტოვებული სიგნალები '+lab.skips;
""")
rep('lab.books[6]','lab.books[7]')
rep('i===6','i===7')
rep('includes(6)','includes(7)')
rep('can(6,r)','can(7,r)')
rep('buy(r,[6]','buy(r,[7]')
rep('>=86400000)', '>=(i===0?86400000:1800000))')
rep("apiCount'.split", "apiCount,peakUSD,uniqueBuyers,hourChange,prevL,holders15,top15,graduatedAt,tokenCreated,excludedAccounts'.split")
rep('return {origin:',"""return {hourChange:p.priceChange?.h1,prevL:previous[a]?.pair===p.pairAddress?previous[a].L:null,uniqueBuyers:p.txns?.m5?.uniqueBuyers??null,origin:""")
rep('const totals=new Map;',r"""const totals=new Map,excluded=new Set([r.pair]);
 for(const m of x.markets||[])for(const k of ['pubkey','baseVault','quoteVault','marketAuthority','authority','poolAuthority','liquidityVault','tokenVaultA','tokenVaultB'])if(m[k])excluded.add(m[k]);
 const exchange=/\b(pool|amm|lp|vault|exchange|cex|raydium|meteora|orca|pumpswap|binance|coinbase|okx|bybit|kraken|kucoin|bitget|gate\.io|mexc|htx|bitfinex)\b/i;
 for(const [a,v] of Object.entries(x.knownAccounts||{}))if(exchange.test([v?.name,v?.type,v?.label].join(' ')))excluded.add(a);
 for(const t of top)if(excluded.has(t.address)||exchange.test([t.name,t.label,t.type].join(' ')))excluded.add(t.owner);
""")
rep('if(t.owner&&Number','if(t.owner&&!excluded.has(t.owner)&&Number')
rep('return {decimals:j.', 'return {excludedAccounts:top.filter(t=>excluded.has(t.owner)).length,decimals:j.')
rep("mintOff:x.token?.mintAuthority===null,freezeOff:x.token?.freezeAuthority===null","mintOff:x.token?x.token.mintAuthority===null:j.audit?.mintAuthorityDisabled===true,freezeOff:x.token?x.token.freezeAuthority===null:j.audit?.freezeAuthorityDisabled===true")
cut('const plans=', 'function validQuote',"""const plans=['Control','Momentum+','Dip+','Buy Pressure+','Graduation','Holder Growth','Safe Filter+','Manual'];
const reasons=['Base filters','5m +5..25%, 1h positive, 1.3x buys, stable liquidity','2..24h, 1h -40..-15%, 5m ±3%, stable liquidity','5m 30 swaps, 2x buys, +3..30%','pump.fun graduation 10..60m','15m +20% holders, lower top10','LP 100%, top10 <30%, 100 holders, 1h positive','Manual'];
""")
cut('function match(', 'const origins=',r"""function match(i,r,m){
 if(!i)return eligible(r);
 if(!validQuote(r)||!(m.top10>0&&m.top10<=50))return false;
 const steady=r.prevL>0&&r.L>=r.prevL,c=r.c,h=r.hourChange,g=(Date.now()-Date.parse(m.graduatedAt))/60000;
 return [false, c>=5&&c<=25&&h>0&&r.buys>=1.3*r.sells&&steady,
 r.h>=2&&r.h<=24&&h>=-40&&h<=-15&&Number.isFinite(c)&&Math.abs(c)<=3&&r.L>=20000&&steady,
 r.buys+r.sells>=30&&r.buys>=2*r.sells&&(m.uniqueBuyers==null||m.uniqueBuyers>=15)&&c>=3&&c<=30,
 m.launchpad==='pump.fun'&&g>=10&&g<=60&&r.L>=15000&&m.mintOff&&m.freezeOff,
 m.holders15>=50&&m.holders*100>=120*m.holders15&&m.top10<m.top15,
 safe(r,m)&&h>0&&m.holders>=100][i]
}
function candidate(j){
 if(!j?.symbol||!j.name)return false;
 const age=Date.now()-Date.parse(j.createdAt),sym=j.symbol.trim(),desc=[sym,j.name,...(j.tags||[])].join(' ');
 if(!(age>=0&&age<=2592000000)||/x$|^cb|usd|^eur|^(dai|frax|usdt|pyusd|spy|qqq|aapl|nvda|tsla|msft|meta|googl|amzn|voo|vti|coin|mstr)(on)?$|^(w|so|ren|t|jup)?(btc|eth|sol|ltc|doge|bnb|xrp|avax|sui|ada)$/i.test(sym)||/wrapped|bridged|stablecoin|xstock|tokenized|equity|stock|etf|ondo finance|treasury|dollar|\brwa\b/i.test(desc))return false;
 return /pump|bonk|moonshot|bags|believe|boop|letsbonk|launchlab|meteora|meme|moonit/i.test([j.launchpad,...(j.tags||[])].join(' '))||/pump$|bonk$/i.test(j.id)
}
""")
rep('if(Date.now()-refreshed<180000&&origins.size>=120)','if(Date.now()-refreshed<180000&&origins.size)')
rep('for(let p=1;p<=8;p++){',"""if(Date.now()<(lab.geckoNext||0))return;
 lab.geckoNext=Date.now()+180000;
 for(let p=1;p<=4;p++){""")
rep("error('Gecko',e.message)","lab.geckoNext=Date.now()+600000;error('Gecko','p'+p+' '+e.message)")
rep('await sleep(500)','await sleep(1500)')
rep("['toptraded/1h','toptrending/1h','toptraded/24h']","['toptraded/1h','toptrending/1h','toptraded/24h','recent']")
rep("const ids=[...new Set([...watch(),","const poolIds=[...new Set([...watch(),")
rep(' const pairs=[];',""" const missing=poolIds.filter(a=>!catalog.has(a)&&!(lab.missing?.[a]>Date.now()));
 lab.missing=Object.fromEntries(Object.entries(lab.missing||{}).filter(([a,t])=>t>Date.now()));
 for(let i=0;i<missing.length;i+=50){
 const chunk=missing.slice(i,i+50);
 try{await slot();const tokens=await json(JUP+'tokens/v2/search?query='+chunk.join(','));
 for(const j of tokens)catalog.set(j.id,j);
 for(const a of chunk)if(!catalog.has(a))lab.missing[a]=Date.now()+120000
 }catch(e){error('metadata',e.message)}}
 const ids=poolIds.filter(a=>candidate(catalog.get(a)));
 $('diag').textContent=poolIds.length+' მისამართი • ფასამდე გამოირიცხა '+(poolIds.length-ids.length)+' • Gecko '+[...origins.values()].filter(z=>z.has('Gecko')).length+' მისამართი';
 const pairs=[];""")
cut(" return fail?'გაუყიდავი'",'const dbkey=',""" if(fail)return 'გაუყიდავი';
 if(manual)return 'Manual';
 p.peakUSD=Math.max(p.peakUSD||10,usd);
 if(usd>=10+p.tp/10)return 'TP';
 if(p.sl!=null&&usd<=10-p.sl/10)return 'SL';
 if(p.variant!=='D'&&[plans[1],plans[3],plans[5]].includes(p.strategy)&&p.peakUSD>=11&&usd*100<=p.peakUSD*85+1e-9)return 'trailing';
 return q.received-p.buyOutTime>=p.sec*1000?'timeout':''
}
""")
rep("const opened=[];for(const i of ids)","""if(Date.now()>=end)return;
 const opened=[];for(const i of ids)""")
rep('b.trades.push({variant:', 'opened.push({variant:')
rep('...m});opened.push(b.trades.at(-1))','...m})')
rep(' draw();await sellGroup(opened,false,true)',""" await sellGroup(opened,false,true);
 const reject=opened[0].entryCost==null||opened[0].entryCost>3;
 for(const i of ids){
 const b=lab.books[i];
 if(i!==0&&i!==7&&reject){delete b.seen[r.a];lab.skips++;continue}
 b.trades.push(...opened.filter(t=>t.strategy===plans[i]))
 }
 draw()""")
rep('b.seen[r.a]=q.received;','')
rep('delete b.seen[r.a];','')
rep('b.trades.push(...opened','b.seen[r.a]=q.received;b.trades.push(...opened')
cut(' const candidates=data.filter',' }catch(e){error(\'cycle\'',""" if(Date.now()>=end)return;
 const candidates=data.filter(r=>validQuote(r)&&candidate(catalog.get(r.a)));
 const active=candidates.filter(r=>r.L>=5000||r.buys+r.sells>=30||catalog.get(r.a)?.holderCount>=50);
 const info=new Map();
 for(let i=0;i<active.length;i+=50){
 try{await slot();for(const t of await json(JUP+'tokens/v2/search?query='+active.slice(i,i+50).map(r=>r.a).join(',')))info.set(t.id,t)}
 catch(e){error('metadata',e.message)}}
 for(const a of Object.keys(lab.samples))if(Date.now()-lab.samples[a].at(-1).time>1100000)delete lab.samples[a];
 let batch=0;
 for(let n=0;n<active.length;n+=4){
 if(lab.paused||Date.now()-last>90000||Date.now()>=end)break;
 const part=active.slice(n,n+4);
 const details=await Promise.all(part.map(r=>inspect(r,info.get(r.a)||catalog.get(r.a))));
 for(const [k,r] of part.entries()){
 const m=details[k],j={...catalog.get(r.a),...info.get(r.a)},now=Date.now();
 if(!candidate(j))continue;
 const hist=lab.samples[r.a]??=[];
 while(hist.length&&now-hist[0].time>990000)hist.shift();
 const prev=hist.findLast(v=>now-v.time>=900000);
 Object.assign(m,{prevL:r.prevL,hourChange:r.hourChange,uniqueBuyers:r.uniqueBuyers??j.stats5m?.numUniqueBuyers??null,tokenCreated:j.createdAt,graduatedAt:j.graduatedAt,launchpad:j.launchpad,holders15:prev?.holders,top15:prev?.top10});
 if(m.uniqueBuyers!=null)lab.uniqueSeen=true;
 if(m.top10>0&&m.holders>0)hist.push({time:now,holders:m.holders,top10:m.top10});
 const ids=[0,1,2,3,4,5,6].filter(i=>match(i,r,m)&&can(i,r));
 if(ids.length&&batch<5&&!lab.paused&&now-last<=90000&&now<end){await buy(r,ids,m);batch++}
 }
 await sleep(600)
 }
""")
rep('if(working||lab.paused)return;', 'if(working||lab.paused||Date.now()>=end&&!watch().length)return;')
rep('if($(\'auto\').checked)refresh()', "if($('auto').checked&&(Date.now()<end||watch().length))refresh()")
Path('RadarPro32Lab.html').write_text(s,encoding='utf8')

