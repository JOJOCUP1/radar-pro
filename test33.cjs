const fs=require('fs'),assert=require('node:assert/strict');
const src=fs.readFileSync('RadarPro33.html','utf8').split('<script>')[1].split('const freshLab=')[0];
const document={getElementById:()=>({})},localStorage={getItem:()=>null,setItem(){}};
eval(src+`
const histories={empty:[],unknown:[{}],expired:[{time:1}],fresh:[{time:1199999}]};
pruneSamples(histories,1200000);
assert.deepEqual(Object.keys(histories),['fresh']);
assert.equal(compare().length,28);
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
const sample=[{mint:'x',net:3},{mint:'x',net:2},{mint:'y',net:-1}].map(t=>({...t,variant:'D',strategy:plans[2],exit:true}));
const stress=stressRows(sample).find(v=>v.strategy===plans[2]&&v.variant==='D');
assert(Math.abs(stress.withoutBestMint05+1.05)<1e-8);
assert.equal(stress.mints,2);
assert.equal(stress.vsControl05,null);
const dSL={variant:'D',buyOutTime:0};pairSL(dSL,{received:5000},'',9);pairSL(dSL,{received:10000},'',12);assert.equal(dSL.altNet,-1);
lab.books[0].trades=[{mint:'xx',units:'100',markTime:1,buyOutTime:1,sec:180},{mint:'xx',units:'100',markTime:1,buyOutTime:1,sec:600}];
assert.equal(dueGroups(9000).length,0);assert.equal(dueGroups(9001)[0][1].length,2);
inFlight.add('xx|100');assert.equal(dueGroups(11000).length,0);inFlight.clear();lab.books[0].trades=[];
assert.equal(match(6,row,{...meta1,riskFlag:true}),false);
console.log('Cost, paired SL, scheduling and liquidity tests OK');
draw=()=>{};slot=async()=>{};dexRef=async()=>({});
(async()=>{
for(const [seq,result] of [
 [[429,500,503],'pending'],[['timeout',429,15],'ok'],[[-15.1],'loss'],[[400,400,400],'loss'],[[429,400,400],'pending'],[[400,400,1],'ok'],[['bad','bad','bad'],'pending']]){
 const p={mint:'x',units:'1',tp:20,sl:10,sec:180,buyOutTime:Date.now()};
 let waits=[],calls=0;
 const prior=global.setTimeout;
 global.setTimeout=(fn,ms)=>{if(ms!==350)waits.push(ms);fn()};
 global.fetch=async()=>{
 const v=seq[calls++];
 if(v==='timeout')throw Error('timeout');
 return {status:v,ok:!(v>=400),json:async()=>v==='bad'?{}:v>=400?{errorCode:'NO_ROUTES_FOUND'}:{inputMint:'x',outputMint:USD,inAmount:'1',outAmount:'9900000',routePlan:[{}],priceImpact:v}}
 };
 await sellGroup([p]);global.setTimeout=prior;
 assert.equal(calls,seq.length);assert.equal(waits.length,calls-1);assert(waits.every(x=>x>=5000&&x<=10000));
 assert.equal(p.pending?'pending':p.net===-10?'loss':'ok',result);
 if(p.pending){assert.equal(p.exit,undefined);assert.equal(stats({trades:[p]}).eq,null)}
}
console.log('7 JS scenarios passed')
})()`);

