from pathlib import Path
p=Path("RadarPro32Lab.html")
s=p.read_text(encoding="utf8")
s=s.replace("const active=candidates.filter(r=>r.L>=5000||r.buys+r.sells>=30||catalog.get(r.a)?.holderCount>=50);","const active=candidates.filter(r=>eligible(r)||r.L>=15000||r.buys+r.sells>=30||catalog.get(r.a)?.holderCount>=50||r.c>=5&&r.c<=25&&r.hourChange>0||lab.samples[r.a]?.length);")
s=s.replace("const part=active.slice(n,n+4);","const part=active.slice(n,n+4);")
s=s.replace('||/x$|^cb|usd','||/x$|^[A-Z]{1,6}on$/.test(sym)||/^cb|usd')
s=s.replace("||/x$|^[A-Z]{1,6}on$/.test(sym)","||/x$/i.test(sym)||/^[A-Z]{1,6}on$/.test(sym)")
s=s.replace("function save(){try{localStorage.setItem(dbkey,JSON.stringify(lab))}catch{$('warning').textContent='შენახვის შეცდომა • ჩამოტვირთე CSV'}}","""let storage;
function save(){
 try{
 if(!storage){localStorage.setItem(dbkey,JSON.stringify(lab));return}
 const tx=storage.transaction('snap','readwrite');
 tx.objectStore('snap').put(lab,dbkey);
 tx.onabort=()=>{$('warning').textContent='შენახვის შეცდომა • ჩამოტვირთე CSV'}
 }catch{$('warning').textContent='შენახვის შეცდომა • ჩამოტვირთე CSV'}
}
async function startLab(){
 try{storage=await new Promise((ok,no)=>{const a=indexedDB.open(dbkey,1);a.onupgradeneeded=()=>a.result.createObjectStore('snap');a.onsuccess=()=>ok(a.result);a.onerror=no});
 const state=await new Promise((ok,no)=>{const a=storage.transaction('snap').objectStore('snap').get(dbkey);a.onsuccess=()=>ok(a.result);a.onerror=no});
 if(state){lab=state;end=Date.parse(lab.started)+86400000}
 }catch{$('warning').textContent='შეზღუდული მეხსიერება • შეინახე CSV'}
 draw();render();refresh()
}""").replace("const end=Date.parse(lab.started)","let end=Date.parse(lab.started)").replace("setInterval(draw,10000);draw();render();refresh();","setInterval(draw,10000);startLab();")
s=s.replace("if(!i)return eligible(r);","if(!i)return eligible(r);")
s=s.replace("const reject=opened[0].entryCost==null||opened[0].entryCost>3;", "const reject=!acceptCost(opened[0].entryCost);").replace("async function buy(r,ids,m){","function acceptCost(c){return Number.isFinite(c)&&c<=3}\nasync function buy(r,ids,m){")
p.write_text(s,encoding="utf8")
p=Path("labtest.cjs")
s=p.read_text(encoding="utf-8-sig").replace("draw=()=>{}", """assert.equal(compare().length,28);
const row={px:1,L:20000,prevL:20000,c:5,h:3,hourChange:2,buys:20,sells:10,V:100};
const meta1={holders:120,holders15:100,top10:20,top15:21,launchpad:'pump.fun',graduatedAt:iso(Date.now()-1200000),mintOff:true,freezeOff:true,lockPct:100};
for(const i of [0,1,3,4,5,6])assert(match(i,row,meta1),'plan '+i);
assert(match(2,{...row,c:0,hourChange:-30},meta1));
assert(!match(3,row,{...meta1,uniqueBuyers:14}));
assert(!match(5,row,{...meta1,top15:19}));
assert(!match(1,{...row,prevL:21000},meta1));
assert(!match(6,row,{...meta1,top10:30}));
assert(acceptCost(3)&&!acceptCost(3.01)&&!acceptCost(null));
for(const symbol of ['cbBTC','cbLTC','USDC','SPYx','NVDAon','ETH'])assert(!candidate({symbol,name:'test',launchpad:'pump.fun',createdAt:iso(Date.now())}));
assert(!candidate({symbol:'dog',name:'test',launchpad:'pump.fun',createdAt:iso(Date.now()-31*86400000)}));
for(const strategy of plans.slice(0,7)){
 const a={variant:'A',strategy,tp:20,sl:10,buyOutTime:0,sec:180},d={...a,variant:'D',sl:null,sec:300,tp:15};
 const test=(p,x,time=1)=>exitRule(p,{received:time},'',x,false);
 assert.equal(test(a,11),'');assert.equal(test(a,9.35),[1,3,5].includes(plans.indexOf(strategy))?'trailing':'');
 assert.equal(test(d,11),'');assert.equal(test(d,2),'');assert.equal(test(d,11.5),'TP');assert.equal(test(d,2,300000),'timeout')
}
console.log('28 rows, strategy and filter tests passed');
draw=()=>{}""")
p.write_text(s,encoding="utf8")
