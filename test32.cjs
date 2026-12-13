const fs=require('fs'),assert=require('node:assert/strict');
const src=fs.readFileSync('RadarPro32.html','utf8').split('<script>')[1].split('setInterval(')[0];
const document={getElementById:()=>({})},localStorage={getItem:()=>null,setItem(){}};
eval(src+`
draw=()=>{};slot=async()=>{};dexRef=async()=>({});
(async()=>{
for(const [seq,result] of [
 [[429,500,503],'pending'],[['timeout',429,15],'ok'],[[-15.1],'loss'],[[400,400,400],'loss'],[[429,400,400],'pending'],[[400,400,1],'ok'],[['bad','bad','bad'],'pending']]){
 const p={mint:'x',units:'1',tp:20,sl:10,sec:180,buyOutTime:Date.now()};
 let waits=[],calls=0;
 const prior=global.setTimeout;
 global.setTimeout=(fn,ms)=>{waits.push(ms);fn()};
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
