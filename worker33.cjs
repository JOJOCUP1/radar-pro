'use strict';
const fs=require('node:fs'),path=require('node:path');
const dir=path.resolve(process.env.RADAR_DIR||'records33');
const file=name=>path.join(dir,name);
function atomic(name,data){
 fs.writeFileSync(file(name+'.tmp'),data);
 fs.renameSync(file(name+'.tmp'),file(name))
}
let manualBusy=false;

'use strict';
const fields={},$=id=>fields[id]??={},dex='https://api.dexscreener.com/',valid=x=>/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(x),key='vaski.sol.pins.3';
const fmt=x=>Number.isFinite(x)?'$'+x.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2}):'—',price=x=>x>0?'$'+Number(x).toPrecision(5):'—';
let s={cash:1000,held:{},trades:[],pins:[],profit:0},data=[],last=0,busy=false,check=0,previous={};
async function json(url,opts={}){const r=await fetch(url,{credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(11000),...opts});if(url.startsWith(JUP))throttle(r);if(!r.ok)throw Error('HTTP '+r.status);return r.json()}
function normalize(p){
const a=p.baseToken.address,L=p.liquidity?.usd,V=p.volume?.h1,c=p.priceChange?.m5,t=p.txns?.m5,h=p.pairCreatedAt?(Date.now()-p.pairCreatedAt)/36e5:null,flags=[];
if(!L||L<20000)flags.push('დაბალი ან უცნობი ლიკვიდობა');if(h!=null&&h<1)flags.push('ახალი პული');if(Math.abs(c)>=20)flags.push('მკვეთრი მოძრაობა');if(t?.buys>0&&t?.sells===0)flags.push('გაყიდვები არ ჩანს');if(L&&V/L>5)flags.push('მაღალი ბრუნვა');
if(previous[a]?.pair===p.pairAddress&&L>0&&L<previous[a].L*.7)flags.push('ლიკვიდობა დაეცა >30%');
return {hourChange:p.priceChange?.h1,prevL:previous[a]?.pair===p.pairAddress?previous[a].L:null,uniqueBuyers:p.txns?.m5?.uniqueBuyers??null,origin:[...(origins.get(a)||[])].join(" / "),a,pair:p.pairAddress,name:String(p.baseToken.symbol||'?').slice(0,20),dex:p.dexId,px:Number(p.priceUsd),L,V,c,h,buys:t?.buys,sells:t?.sells,flags,social:p.info?.socials?.length||0}}
async function refresh(){if(observe||!ready)return;
 if(busy||working)return;busy=true;$('go').disabled=$('add').disabled=true;$('status').textContent='ფასების განახლება…';$('err').textContent='';
 try{
 let profiles=[];try{profiles=await json(dex+'token-profiles/latest/v1')}catch(e){$('err').textContent='პროფილები მიუწვდომელია '+e.message}
 await discover();
 const d=profiles.filter(p=>p.chainId==='solana'&&valid(p.tokenAddress)).map(p=>p.tokenAddress);
 const poolIds=[...new Set([...watch(),...s.pins,...d,...origins.keys()].filter(a=>valid(a)&&a!==USD))].slice(0,420);
 const missing=poolIds.filter(a=>!catalog.has(a)&&!(lab.missing?.[a]>Date.now()));
 lab.missing=Object.fromEntries(Object.entries(lab.missing||{}).filter(([a,t])=>t>Date.now()));
 for(let i=0;i<missing.length;i+=50){
 const chunk=missing.slice(i,i+50);
 try{await slot();const tokens=await json(JUP+'tokens/v2/search?query='+chunk.join(','));
 for(const j of tokens)catalog.set(j.id,j);
 for(const a of chunk)if(!catalog.has(a))lab.missing[a]=Date.now()+120000
 }catch(e){error('metadata',e.message)}}
 const ids=poolIds.filter(a=>candidate(catalog.get(a)));
 $('diag').textContent=poolIds.length+' მისამართი • ფასამდე გამოირიცხა '+(poolIds.length-ids.length)+' • Gecko '+[...origins.values()].filter(z=>z.has('Gecko')).length+' მისამართი';
 const pairs=[];
 for(let i=0;i<ids.length;i+=30){try{pairs.push(...await json(dex+'tokens/v1/solana/'+ids.slice(i,i+30).join(',')))}catch(e){error('DEX',e.message)}await sleep(220)}


 const map=new Map();
 for(const p of pairs){if(p.chainId!=='solana'||!ids.includes(p.baseToken?.address)||!valid(p.pairAddress)||!(Number(p.priceUsd)>0))continue;
 const r=normalize(p);if(d.includes(r.a))r.origin="DEX "+r.origin;if(!map.has(r.a)||(map.get(r.a).L||0)<(r.L||0))map.set(r.a,r)}
 if(!map.size)throw Error('ფასები მიუწვდომელია');
 data=[...map.values()].sort((a,b)=>(b.L||0)-(a.L||0));last=Date.now();previous=Object.fromEntries(data.map(x=>[x.a,x]));
 $('status').textContent=new Date().toLocaleTimeString()+' • მიღებულია '+data.length+' / '+ids.length+' ფასი. '+(s.pins[0]&&!map.has(s.pins[0])?'დამატებული ტოკენის ფასი ვერ მოიძებნა.':'');
 const count=tag=>data.filter(r=>r.origin.includes(tag)).length;
 $('coverage').textContent=ids.length+' მოთხოვნილი • '+data.length+' ფასით შემოწმებული • '+data.filter(eligible).length+' ფილტრგავლილი'+(data.length<100?' • 100-ზე ნაკლები':'');
 $('feeds').textContent=['DEX','Gecko','Pump.fun','Jupiter'].map(tag=>tag+' '+count(tag)).join('  ·  ');
 }catch(e){error("dex",e.message);last=0;$('coverage').textContent='ფასების სინჯი მიუწვდომელია';$('feeds').textContent='';$('status').textContent='განახლება ვერ მოხერხდა • '+e.message+' • ძველი ფასებით ვაჭრობა შეჩერებულია'}
 finally{busy=false;$('go').disabled=$('add').disabled=false;render();cycle()}
}
function render(){}
const USD='EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v',JUP='https://api.jup.ag/',SIZE='10000000';
let nextCall=0;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const waiting=[];
let timer=null,blockedUntil=0,serial=0;
function pump(){
 clearTimeout(timer);
 if(!waiting.length)return;
 const now=Date.now(),due=Math.max(nextCall,blockedUntil);
 if(now<due){timer=setTimeout(pump,due-now);return}
 const score=v=>v.rank+Math.floor((now-v.time)/12000);
 waiting.sort((a,b)=>score(b)-score(a)||a.serial-b.serial);
 nextCall=now+2200;waiting.shift().resolve();
 if(waiting.length)timer=setTimeout(pump,2200)
}
function slot(rank=0){return new Promise(resolve=>{waiting.push({rank,time:Date.now(),serial:serial++,resolve});pump()})}
function throttle(r){
 if(r.status!==429)return;
 const retry=Number(r.headers?.get?.('Retry-After'));
 blockedUntil=Math.max(blockedUntil,Date.now()+(retry>0?retry:8)*1000)
}
const inFlight=new Set();
function dueGroups(now){
 const groups=new Map();
 for(const t of all())if(!t.exit){
 const k=t.mint+'|'+t.units;
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push(t)
 }
 const urgency=g=>Math.min(...g.map(p=>Math.max(p.retryAt||0,Math.min((p.markTime||p.buyOutTime)+9000,p.buyOutTime+p.sec*1000))));
 return [...groups].filter(([key,g])=>!inFlight.has(key)&&urgency(g)<=now).sort((a,b)=>urgency(a[1])-urgency(b[1]))
}
function monitor(){
 if(observe||!ready||lab.paused||manualBusy)return;
 for(const [key,g] of dueGroups(Date.now())){
 if(inFlight.size>=2)break;
 inFlight.add(key);
 sellGroup(g).then(()=>{for(const t of g)t.retryAt=t.pending?Date.now()+15000:0}).catch(e=>error('monitor',e.message)).finally(()=>inFlight.delete(key))
 }
}
function parseQuote(o,a,b,n){
 if(o.error||o.errorCode||o.inputMint!==a||o.outputMint!==b||String(o.inAmount)!==n||!/^\d+$/.test(o.outAmount)||BigInt(o.outAmount)<=0n||!Array.isArray(o.routePlan)||!o.routePlan.length)throw Error('INVALID_QUOTE');
 const impact=typeof o.priceImpact==='number'?o.priceImpact:o.priceImpactPct!=null&&String(o.priceImpactPct).trim()?100*Number(o.priceImpactPct):NaN;
 if(!Number.isFinite(impact))throw Error('NO_IMPACT');
 return {out:String(o.outAmount),impact}
}
function timing(ms){return ms>=5000&&ms<=10000}
async function delayed(mint,signal){
 await sleep(Math.max(0,signal+6000-Date.now()));
 return quote(USD,mint,SIZE,signal)
}
function noRoute(o){
 const pattern=/^(?:NO_ROUTES?_FOUND|NO_ROUTE|COULD_NOT_FIND_ANY_ROUTE|no routes? found(?: for (?:this|the) (?:swap|pair))?|could not find any route|no routes? available)[.!]?$/i;
 return (o?.outAmount==null||String(o.outAmount)==='0') && [o?.errorCode,o?.code,o?.error,o?.message,o?.errorMessage,o?.error?.code].some(v=>typeof v==='string'&&pattern.test(v.trim()))
}
async function quote(a,b,n,signal=0){
 await slot(signal?3:2);const at=Date.now();if(signal&&!timing(at-signal))return {error:"STALE_SIGNAL",at,received:at};
 try{
 const res=await fetch(JUP+'swap/v2/order?'+new URLSearchParams({inputMint:a,outputMint:b,amount:n,slippageBps:100}),{cache:'no-store',credentials:'omit',signal:AbortSignal.timeout(11000)});
 throttle(res);if(!res.ok&&![400,422].includes(res.status))throw Error('HTTP '+res.status);
 const r=await res.json();
 if(noRoute(r)&&(!r.inputMint||r.inputMint===a)&&(!r.outputMint||r.outputMint===b)&&(r.inAmount==null||String(r.inAmount)===n))return {error:'NO_ROUTE',at,received:Date.now()};
 if(!res.ok)throw Error('HTTP '+res.status);
 return {...parseQuote(r,a,b,n),at,received:Date.now()}
 }catch(e){return {at,received:Date.now(),error:e.message}}
}
function liquidation(q){
 if(q.error&&!(q.error==='NO_ROUTE'&&q.confirmed))return {api:true,usd:null};
 const fail=q.error|| (Math.abs(q.impact)>15?'IMPACT_GT_15':'');
 return {fail,usd:fail?0:Number(q.out)/1e6}
}
function stats(book,ref){
 const closed=book.trades.filter(x=>x.exit),a=closed.map(t=>t.net).sort((a,b)=>a-b),n=a.length;
 const net=a.reduce((s,v)=>s+v,0),open=book.trades.filter(t=>!t.exit);
 const eq=open.some(t=>t.mark==null||Date.now()-t.markTime>180000)?null:1000+net+open.reduce((s,t)=>s+t.mark-10,0);
 return {n,net,eq,active:open.length,delta:eq==null||ref==null?null:eq-ref,med:n?(a[n>>1]+a[(n-1)>>1])/2:null,ex:n>=2?net-a[n-1]:null,api:book.trades.filter(t=>t.pending).length,failed:closed.filter(t=>t.reason==='გაუყიდავი').length,wins:a.filter(v=>v>0).length}
}
const columns='variant,tp,sl,sec,fillID,origin,decimals,dexBuy,dexBuyTime,buyPx,buyGap,dexSell,dexSellTime,sellPx,sellGap,firstReverse,firstImpact,firstDelayMs,entryCost,slOver,mint,strategy,signal,requested,entry,exit,entryReason,reason,liquidity,exitLiquidity,holders,top10,buyImpact,sellImpact,units,spentUSDC,returnedUSDC,net,pool,mintOff,freezeOff,lockPct,delayMs,error,mark,markTime,exitRequest,buyOutTime,metadataAt,source,pending,legacyError,legacyExit,attempts,lastApi,apiCount,peakUSD,uniqueBuyers,hourChange,prevL,holders15,top15,graduatedAt,tokenCreated,excludedAccounts,altReason,altNet,altTime,longestGapMs,quoteLatencyMs,riskFlag'.split(',');
function overlaps(trades){const m=new Map;for(const t of trades){if(t.strategy==='Manual')continue;if(!m.has(t.mint))m.set(t.mint,new Set);m.get(t.mint).add(t.strategy)}
return [...m].filter(x=>x[1].size>1).map(([a,b])=>[a,b.size,[...b].join(' / ')])}
const iso=t=>new Date(t).toISOString();
function cell(v){if(v==null)return '';let s=String(v);if(typeof v==='string'&&/^[=+@-]/.test(s))s="'"+s;return '"'+s.replaceAll('"','""')+'"'}
function pack(keys,rows){return '\ufeff'+[keys.join(','),...rows.map(r=>keys.map(k=>cell(r[k])).join(','))].join('\r\n')}
function meta(r,x={},j={}){
 const lp=x.markets?.find(m=>m.pubkey===r.pair)?.lp,top=x.topHolders||[];
 const totals=new Map,excluded=new Set([r.pair]);
 for(const m of x.markets||[])for(const k of ['pubkey','baseVault','quoteVault','marketAuthority','authority','poolAuthority','liquidityVault','tokenVaultA','tokenVaultB'])if(m[k])excluded.add(m[k]);
 const exchange=/\b(pool|amm|lp|vault|exchange|cex|raydium|meteora|orca|pumpswap|binance|coinbase|okx|bybit|kraken|kucoin|bitget|gate\.io|mexc|htx|bitfinex)\b/i;
 for(const [a,v] of Object.entries(x.knownAccounts||{}))if(exchange.test([v?.name,v?.type,v?.label].join(' ')))excluded.add(a);
 for(const t of top)if(excluded.has(t.address)||exchange.test([t.name,t.label,t.type].join(' ')))excluded.add(t.owner);

 for(const t of top)if(t.owner&&!excluded.has(t.owner)&&Number.isFinite(t.pct)&&t.pct>=0)totals.set(t.owner,(totals.get(t.owner)||0)+t.pct);
 const share=totals.size>=10?[...totals.values()].sort((a,b)=>b-a).slice(0,10).reduce((a,b)=>a+b,0):null;
 return {excludedAccounts:top.filter(t=>excluded.has(t.owner)).length,decimals:j.decimals??x.token?.decimals??null,mintOff:x.token?x.token.mintAuthority===null:j.audit?.mintAuthorityDisabled===true,freezeOff:x.token?x.token.freezeAuthority===null:j.audit?.freezeAuthorityDisabled===true,lockPct:Number.isFinite(lp?.lpLockedPct)?lp.lpLockedPct:null,top10:share,holders:j.holderCount??x.totalHolders??null,metadataAt:iso(Date.now()),source:x.token?'RugCheck + Jupiter if available':'Jupiter only / missing'}
}
function safe(r,m){return r.L>=20000&&m.mintOff&&m.freezeOff&&m.lockPct===100&&m.top10>0&&m.top10<30}
async function inspect(r,j){
 let x={};try{const y=await json('https://api.rugcheck.xyz/v1/tokens/'+r.a+'/report');if(y.mint===r.a)x=y}catch(e){countSkip('RugCheck API')}
 const riskFlag=(x.risks||[]).some(z=>/danger|critical/i.test(z.level))||r.flags?.includes('ლიკვიდობა დაეცა >30%')||x.rugged===true;
 return {...meta(r,x,j),riskFlag}
}
const plans=['Control','Momentum+','Dip+','Buy Pressure+','Graduation','Holder Growth','Safe Filter+','Manual'];
const reasons=['Base filters','5m +5..25%, 1h positive, 1.3x buys, stable liquidity','2..24h, 1h -40..-15%, 5m ±3%, stable liquidity','5m 30 swaps, 2x buys, +3..30%','pump.fun graduation 10..60m','15m +20% holders, lower top10','LP 100%, top10 <30%, 100 holders, 1h positive','Manual'];
function validQuote(r){return !!r&&r.L>0&&Number.isFinite(r.px)&&r.px>0}
function eligible(r){return validQuote(r)&&r.L>=5000&&r.h>=1/12&&r.h<=72&&r.buys>=3&&r.sells>=3&&Number.isFinite(r.c)&&Math.abs(r.c)<80&&r.V>0}
function match(i,r,m){
 if(!i)return eligible(r);
 if(m.riskFlag||!validQuote(r)||!(m.top10>0&&m.top10<=50))return false;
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
 if(!(age>=0&&age<=2592000000)||/x$/i.test(sym)||/^[A-Z]{1,6}on$/.test(sym)||/^cb|usd|^eur|^(dai|frax|usdt|pyusd|spy|qqq|aapl|nvda|tsla|msft|meta|googl|amzn|voo|vti|coin|mstr)(on)?$|^(w|so|ren|t|jup)?(btc|eth|sol|ltc|doge|bnb|xrp|avax|sui|ada)$/i.test(sym)||/wrapped|bridged|stablecoin|xstock|tokenized|equity|stock|etf|ondo finance|treasury|dollar|\brwa\b/i.test(desc))return false;
 return /pump|bonk|moonshot|bags|believe|boop|letsbonk|launchlab|meteora|meme|moonit/i.test([j.launchpad,...(j.tags||[])].join(' '))||/pump$|bonk$/i.test(j.id)
}
const origins=new Map(),catalog=new Map();let refreshed=0;
function addSource(a,tag){if(valid(a)&&a!==USD){if(!origins.has(a))origins.set(a,new Set);origins.get(a).add(tag)}}
async function discover(){
 if(Date.now()-refreshed<180000&&origins.size)return;
 const prior=[...origins];origins.clear();catalog.clear();
 async function gecko(){
 if(Date.now()<(lab.geckoNext||0))return;
 lab.geckoNext=Date.now()+180000;
 for(let p=1;p<=4;p++){
 try{const x=await json('https://api.geckoterminal.com/api/v2/networks/solana/new_pools?page='+p);for(const pool of x.data)addSource(pool.relationships.base_token.data.id.replace(/^solana_/,''),'Gecko')}
 catch(e){lab.geckoNext=Date.now()+600000;error('Gecko','p'+p+' '+e.message);break}
 await sleep(1500)
 }}
 async function graduates(){
 for(const route of ['toptraded/1h','toptrending/1h','toptraded/24h','recent']){
 try{await slot();const list=await json(JUP+'tokens/v2/'+route+'?limit=100');for(const t of list){catalog.set(t.id,t);if(t.launchpad==='pump.fun'&&Date.parse(t.graduatedAt)>0)addSource(t.id,'Pump.fun ✓')}}catch(e){error('Jupiter discovery',e.message)}
 }}
 await Promise.all([graduates(),gecko()]);
 for(const a of catalog.keys())addSource(a,'Jupiter');
 for(const [a] of prior)if(origins.size<180&&!origins.has(a))addSource(a,'Previous');
 refreshed=Date.now()
}
async function dexRef(a,pair){
 try{const rows=await json(dex+'tokens/v1/solana/'+a,{cache:'no-store'});const x=rows.find(p=>p.baseToken?.address===a&&p.pairAddress===pair);if(Number(x?.priceUsd)>0)return {px:Number(x.priceUsd),at:iso(Date.now()),L:x.liquidity?.usd}}catch{}
 return {}
}
function rate(units,d,usd){return Number.isInteger(d)&&d>=0&&d<=30&&Number(units)>0?usd*10**d/Number(units):null}
const diff=(p,ref)=>p>0&&ref>0?(p/ref-1)*100:null;
const modes=[{id:'A',tp:20,sl:10,sec:180},{id:'B',tp:30,sl:15,sec:600},{id:'C',tp:50,sl:25,sec:1800},{id:'D',tp:15,sl:null,sec:300}];
const sliceBook=(b,m)=>({trades:b.trades.filter(x=>x.variant===m.id)});
const avg=a=>a.length?a.reduce((s,v)=>s+v,0)/a.length:null;
const pct=v=>Number.isFinite(v)?v.toFixed(3)+'%':'—';
const uniqueRows=a=>[...new Map(a.map(t=>[t.fillID,t])).values()];
function costs(a){
 const entries=uniqueRows(a),sl=a.filter(t=>t.reason==='SL'),real=entries.filter(t=>Number.isFinite(t.entryCost));
 return {entries:entries.length,valid:real.length,cost:avg(real.map(t=>t.entryCost)),negative:real.filter(t=>t.entryCost>0).length,loss:avg(real.filter(t=>t.entryCost>0).map(t=>t.entryCost)),stops:sl.length,over:avg(sl.map(t=>t.slOver))}
}
function compare(){
 const rows=[];
 modes.forEach((m,k)=>{
 const ref=stats(sliceBook(lab.books[0],m)).eq;
 lab.books.forEach((b,i)=>{
 if(i===7&&!b.trades.length)return;
 const part=sliceBook(b,m),v=stats(part,ref),c=costs(part.trades);
 if(v.eq!=null){b.peaks[k]=Math.max(b.peaks[k],v.eq);b.drops[k]=Math.max(b.drops[k],1-v.eq/b.peaks[k])}
 rows.push({variant:m.id,strategy:plans[i],...v,...c,...Object.fromEntries(['TP','SL','trailing','timeout'].map(k=>[k,part.trades.filter(t=>t.reason===k).length])),skippedBuyers:i===3&&(!lab.uniqueSeen||part.trades.some(t=>t.uniqueBuyers==null)),ddPct:b.drops[k]*100})
 })});return rows
}
function exitRule(p,q,fail,usd,manual){
 if(fail)return 'გაუყიდავი';
 if(manual)return 'Manual';
 p.peakUSD=Math.max(p.peakUSD||10,usd);
 if(usd>=10+p.tp/10)return 'TP';
 if(p.sl!=null&&usd<=10-p.sl/10)return 'SL';
 if(p.variant!=='D'&&[plans[1],plans[3],plans[5]].includes(p.strategy)&&p.peakUSD>=11&&usd*100<=p.peakUSD*85+1e-9)return 'trailing';
 return q.received-p.buyOutTime>=p.sec*1000?'timeout':''
}
const dbkey='RadarJup.lab33.24h',books=()=>plans.map(()=>({trades:[],seen:{},peaks:[1000,1000,1000,1000],drops:[0,0,0,0]}));
let lab={books:books(),errors:[],started:iso(Date.now()),paused:false,ticks:0},working=false;
let end=Date.parse(lab.started)+86400000;
lab.samples??={};lab.incidents??=0;lab.recovered??=0;lab.unresolved??=0;lab.skips??=0;lab.history=[];
let storage,observe=true,ready=false,legacyStore,observedEnd=0;
const legacyKey='RadarJup.lab32.24h';
function countSkip(k,n=1){lab.rejections??={};lab.rejections[k]=(lab.rejections[k]||0)+n}
function stressRows(ts){
 const rows=[];
 for(const m of modes){
 let ref=null;
 for(const name of plans.slice(0,7)){
 const closed=ts.filter(t=>t.variant===m.id&&t.strategy===name&&t.exit&&Number.isFinite(t.net));
 const n=closed.length,byMint=new Map(),late=[];
 for(const t of closed){
 byMint.set(t.mint,(byMint.get(t.mint)||0)+t.net-.05);
 if(t.reason==='timeout')late.push(Math.max(0,(Date.parse(t.exit)-t.buyOutTime)/1000-t.sec))
 }
 const gross=closed.reduce((v,t)=>v+t.net,0),net=c=>n?gross-n*c:null;
 const mean=n?net(.05)/n:null;
 if(name===plans[0])ref=mean;
 rows.push({strategy:name,variant:m.id,closed:n,mints:byMint.size,avgUSD:n?gross/n:null,net02:net(.02),net05:net(.05),net10:net(.1),withoutBestMint05:byMint.size>1?net(.05)-Math.max(...byMint.values()):null,vsControl05:mean!=null&&ref!=null?mean-ref:null,lateSec:avg(late)})
 }}
 return rows
}
function pairSL(p,q,fail,usd){
 if(p.variant!=='D'||p.altReason)return;
 const why=fail?'გაუყიდავი':usd>=11.5?'TP':usd<=9?'SL':q.received-p.buyOutTime>=300000?'timeout':'';
 if(why)Object.assign(p,{altReason:why,altNet:usd-10,altTime:iso(q.received)})
}
function save(){atomic('state.json',JSON.stringify(lab))}
function all(){return lab.books.flatMap(b=>b.trades)}
function watch(){return all().filter(t=>!t.exit).map(t=>t.mint)}
function error(a,what){if(['Gecko','DEX','dex','metadata','Jupiter discovery'].includes(a))lab.feedErrors=(lab.feedErrors||0)+1;lab.errors.push({time:iso(Date.now()),mint:a,error:what});lab.errors=lab.errors.slice(-500);save()}
function draw(){compare();save()}
function can(i,r){let b=lab.books[i];return modes.every((m,k)=>{let v=stats(sliceBook(b,m));return v.active<5&&v.eq!=null&&v.eq>=10*(v.active+1)&&b.drops[k]<.05})&&!b.trades.some(t=>!t.exit&&t.mint===r.a)&&(i===7||Date.now()-(b.seen[r.a]||0)>=(i===0?86400000:1800000))}
function acceptCost(c){return Number.isFinite(c)&&c<=3}
async function buy(r,ids,m){
 const signal=Date.now();$('phase').textContent='სიგნალი • '+r.name+' • '+ids.map(i=>plans[i]).join(', ')+' • 6 წმ';
 const dx=sleep(5800).then(()=>dexRef(r.a,r.pair));const q=await delayed(r.a,signal),ref=await Promise.race([dx,sleep(350).then(()=>({}))]);const px=rate(q.out,m.decimals,10);
 if((lab.paused&&!ids.includes(7))||q.error){error(r.a,q.error||'PAUSED');return}
 if(Date.now()>=end)return;
 const opened=[];for(const i of ids){const b=lab.books[i];for(const mode of modes){
 opened.push({variant:mode.id,tp:mode.tp,sl:mode.sl,sec:mode.sec,origin:r.origin,fillID:r.a+"_"+signal,dexBuy:ref.px,dexBuyTime:ref.at,buyPx:px,buyGap:diff(px,ref.px),mint:r.a,strategy:plans[i],signal:iso(signal),requested:iso(q.at),entry:iso(q.received),entryReason:reasons[i],liquidity:r.L,pool:r.pair,buyImpact:q.impact,units:q.out,spentUSDC:10,delayMs:q.at-signal,buyOutTime:q.received,...m})}}
 await sellGroup(opened,false,true);
 const reject=!acceptCost(opened[0].entryCost);
 for(const i of ids){
 const b=lab.books[i];
 if(i!==0&&i!==7&&reject){lab.skips++;countSkip(opened[0].entryCost==null?'უცნობი ფასი':'ხარჯი >3%');continue}
 b.seen[r.a]=q.received;b.trades.push(...opened.filter(t=>t.strategy===plans[i]))
 }
 draw()
}
async function sellGroup(group,manual=false,initial=false){
 const t=group[0];$('phase').textContent='გაყიდვის შეფასება • '+t.mint.slice(0,8);
 let q,ref;
 const errors=[];
 for(let attempt=1;attempt<=3;attempt++){
 if(attempt>1){$('phase').textContent='გაყიდვა • ცდა '+attempt+'/3 • '+t.mint.slice(0,8);await sleep(5000+Math.floor(Math.random()*5001))}
 const dexTask=dexRef(t.mint,t.pool);
 q=await quote(t.mint,USD,t.units);
 q.attempts=attempt;
 if(!q.error){ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break}
 errors.push(q.error);
 error(t.mint,(q.error==='NO_ROUTE'?'მარშრუტი არ არის':'API შეცდომა')+' • SELL '+attempt+'/3 • '+q.error);
 }
 q.confirmed=errors.length===3&&errors.every(e=>e==='NO_ROUTE');
 const {fail,usd,api}=liquidation(q);
 if(errors.some(e=>e!=='NO_ROUTE')){
 lab.incidents++;if(api)lab.unresolved++;else lab.recovered++;
 }
 for(const p of group){
 p.attempts=q.attempts;
 if(errors.some(e=>e!=='NO_ROUTE')){p.apiCount=(p.apiCount||0)+1;p.lastApi=errors.join(' / ')}
 p.pending=!!api;p.error=api?'API შეცდომა • '+errors.join(' / '):'';
 if(api)Object.assign(p,{mark:null,markTime:null,sellImpact:null,sellPx:null,sellGap:null,exitRequest:iso(q.at)})
 }
 if(api){draw();return}
 ref??={};
 if(fail)error(t.mint,fail);
 for(const p of group){
 if(!manual)pairSL(p,q,fail,usd);
 (p.path??=[]).push([q.received-p.buyOutTime,Math.round(usd*1e6),fail||'']);
 const gapMs=q.received-(p.markTime||p.buyOutTime);
 p.longestGapMs=Math.max(p.longestGapMs||0,gapMs);lab.maxGap=Math.max(lab.maxGap||0,gapMs/1000);
 p.quoteLatencyMs=q.received-q.at;
 const why=exitRule(p,q,fail,usd,manual),px=q.error?null:rate(p.units,p.decimals,Number(q.out)/1e6);
 if(initial)Object.assign(p,{firstReverse:q.error?null:Number(q.out)/1e6,firstImpact:q.impact,firstDelayMs:q.at-p.buyOutTime,entryCost:q.error?null:100-Number(q.out)/1e5});
 Object.assign(p,{dexSell:ref.px,dexSellTime:ref.at,sellPx:px,sellGap:diff(px,ref.px),slOver:why==='SL'?Math.max(0,100-usd*10-p.sl):null});
 Object.assign(p,{mark:usd,markTime:q.received,sellImpact:q.impact,exitRequest:iso(q.at)});
 if(why)Object.assign(p,{exit:iso(q.received),reason:why,net:usd-10,returnedUSDC:usd,exitLiquidity:ref.L??data.find(r=>r.pair===p.pool)?.L,error:fail})
 }
 draw()
}
function pruneSamples(samples,now){
 for(const [a,history] of Object.entries(samples)){
 const time=history?.at(-1)?.time;
 if(!Number.isFinite(time)||now-time>1100000)delete samples[a]
 }
}
async function cycle(){if(observe||!ready)return;
 if(working||lab.paused||Date.now()>=end&&!watch().length)return;working=true;lab.ticks++;draw();
 try{
 if(!last||Date.now()-last>90000)return;
 if(Date.now()>=end)return;
 const candidates=data.filter(r=>validQuote(r)&&candidate(catalog.get(r.a)));
 const active=candidates.filter(r=>eligible(r)||r.L>=15000||r.buys+r.sells>=30||catalog.get(r.a)?.holderCount>=50||r.c>=5&&r.c<=25&&r.hourChange>0||lab.samples[r.a]?.length);
 if(active.length){const offset=(lab.offset||0)%active.length;active.push(...active.splice(0,offset));lab.offset=offset+5}
 const info=new Map();
 for(let i=0;i<active.length;i+=50){
 try{await slot();for(const t of await json(JUP+'tokens/v2/search?query='+active.slice(i,i+50).map(r=>r.a).join(',')))info.set(t.id,t)}
 catch(e){error('metadata',e.message)}}
 pruneSamples(lab.samples,Date.now());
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
 if(m.riskFlag)countSkip('რისკი');
 else if(!(m.top10>0))countSkip('უცნობი top-10');
 else if(m.top10>50)countSkip('top-10 >50%');
 const ids=[0,1,2,3,4,5,6].filter(i=>match(i,r,m)&&can(i,r));
 if(ids.length&&batch<5&&!lab.paused&&now-last<=90000&&now<end){await buy(r,ids,m);batch++}
 }
 await sleep(600)
 }
 lab.completed=(lab.completed||0)+1;
 }catch(e){error('cycle',e.message)}finally{working=false;$('phase').textContent=lab.paused?'შეჩერებულია':'შემდეგი ციკლის მოლოდინი • '+new Date().toLocaleTimeString();draw();render()}
}

function replay(ts){
 const result=[];
 for(const t of ts){
 if(t.variant!=='D'||!t.exit||!t.path?.length)continue;
 for(const sl of [null,10,15,25]){
 const p={variant:'D',sl,tp:15,sec:300,buyOutTime:0,strategy:t.strategy};
 for(const [elapsed,amount,fail] of t.path){
 const why=exitRule(p,{received:elapsed},fail,amount/1e6,false);
 if(why){result.push({strategy:t.strategy,mint:t.mint,fillID:t.fillID,sl:sl??'off',elapsed,reason:why,net:amount/1e6-10});break}
 }
 }
 }
 return result
}
function report(){
 const ts=all();
 for(const [name,rows,keys] of [['trades',ts,columns],['summary',compare()],['analysis',stressRows(ts)],['replay',replay(ts)],['issues',lab.errors]]){
 try{atomic(name+'.csv',pack(keys||Object.keys(rows[0]||{}),rows))}catch(e){console.error(name,e.message)}
 }
 console.log(iso(Date.now()),lab.ticks,fields.coverage?.textContent,'open',watch().length,'closed',ts.filter(t=>t.exit).length,lab.errors.at(-1)?.error||'OK')
}
if(process.argv[2]==='--replay'){
 const input=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
 const rows=replay(input.books.flatMap(b=>b.trades));
 if(!rows.length)throw Error('No completed D quote paths. Requires 3.3 data.');
 console.log(pack(Object.keys(rows[0]),rows))
}else if(process.argv[2]==='--test'){
 const assert=require('node:assert/strict');
 const path1=[[1000,9000000,''],[50000,11500000,'']];
 assert.deepEqual(replay([{variant:'D',exit:true,path:path1}]).map(t=>t.net),[1.5,-1,1.5,1.5]);
 assert.deepEqual(replay([{variant:'D',exit:true,path:[[10,0,'IMPACT_GT_15']]}]).map(t=>t.net),[-10,-10,-10,-10]);
 console.log('Replay OK')
}else{
 fs.mkdirSync(dir,{recursive:true});
 const lock=file('worker.pid');
 if(fs.existsSync(lock)){
 const pid=Number(fs.readFileSync(lock,'utf8'));
 try{process.kill(pid,0);throw Error('Worker already running')}catch(e){if(e.code!=='ESRCH')throw e}
 fs.unlinkSync(lock)
 }
 fs.writeFileSync(lock,String(process.pid),{flag:'wx'});
 process.on('exit',()=>{if(fs.existsSync(lock))fs.unlinkSync(lock)});
 if(fs.existsSync(file('state.json')))lab=JSON.parse(fs.readFileSync(file('state.json'),'utf8'));
 end=Date.parse(lab.started)+86400000;
 observe=false;ready=true;
 function tick(){
 if(Date.now()>=end){if(!watch().length&&!working&&!busy){report();process.exit(0)}return}
 refresh().catch(e=>error('refresh',e.message))
 }
 for(const sig of ['SIGINT','SIGTERM'])process.on(sig,()=>{save();report();process.exit(0)});
 save();tick();monitor();setInterval(monitor,1000);setInterval(tick,30000);setInterval(report,15000)
}
