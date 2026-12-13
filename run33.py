from pathlib import Path
p=Path('RadarPro33.html')
s=p.read_text(encoding="utf8")
s=s.replace("if(!q.error){ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break}","if(!q.error){ref=await dexTask;break}").replace('const dexTask=dexRef(t.mint,t.pool);','const dexTask=Promise.race([dexRef(t.mint,t.pool),sleep(350).then(()=>({}))]);')
s=s.replace('ref=await dexTask;break','ref=await dexTask;break')
s=s.replace('const dexTask=Promise.race([dexRef(t.mint,t.pool),sleep(350).then(()=>({}))]);','const dexTask=dexRef(t.mint,t.pool);').replace('ref=await dexTask;break','ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break')
s=s.replace('if(!manual)pairSL(p,q,fail,usd);',"""if(!manual)pairSL(p,q,fail,usd);
 (p.path??=[]).push([q.received-p.buyOutTime,Math.round(usd*1e6),fail||'']);""")
s=s.replace("const freshLab=structuredClone(lab);","""const freshLab=structuredClone(lab);
$('backup33').onclick=()=>{
 const link=el('a','');link.href=URL.createObjectURL(new Blob([JSON.stringify(lab)],{type:'application/json'}));link.download='radar-'+Date.now()+'.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),4000)
};""").replace('ანალიზი CSV</button>', 'ანალიზი CSV</button> <button id="backup33">ისტორია JSON</button>')
s=s.replace("const freshLab=structuredClone(lab);","const freshLab=structuredClone(lab);")
s=s.replace("lockControls(true);preview();","lockControls(true);$('activate').disabled=true;preview();")
s=s.replace("}catch(e){$('note33').textContent='3.2-ის", "}catch(e){if(!observedEnd)$('activate').disabled=false;$('note33').textContent='3.2-ის")
s=s.replace("if(!q.error){ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break}","if(!q.error){ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break}")
p.write_text(s,encoding="utf8")
s=s.split('<script>')[1].split('let manualBusy=false;')[0]
def cut(a,b,c):
 global s
 i=s.index(a);s=s[:i]+c+s[s.index(b,i):]
cut("const $=id=>","dex='", "const fields={},$=id=>fields[id]??={},")
cut("try{const old=JSON","async function json","")
cut("function el(tag,", "const USD=", "function render(){}\n")
cut("try{lab=JSON.parse","let end=", "")
cut("function showStress(", "function all()", """function save(){atomic('state.json',JSON.stringify(lab))}\n""")
cut("function health()", "function can(", """function draw(){compare();save()}\n""")
s="""'use strict';
const fs=require('node:fs'),path=require('node:path');
const dir=path.resolve(process.env.RADAR_DIR||'records33');
const file=name=>path.join(dir,name);
function atomic(name,data){
 fs.writeFileSync(file(name+'.tmp'),data);
 fs.renameSync(file(name+'.tmp'),file(name))
}
let manualBusy=false;
"""+s+"""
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
"""
Path("worker33.cjs").write_text(s,encoding="utf8")
t=Path('labtest.cjs').read_text(encoding='utf-8-sig').replace('RadarPro32Lab','RadarPro33').replace("split('setInterval(')","split('const freshLab=')").replace('waits.push(ms);fn()','if(ms!==350)waits.push(ms);fn()')
t=t.replace('draw=()=>{};',"""const sample=[{mint:'x',net:3},{mint:'x',net:2},{mint:'y',net:-1}].map(t=>({...t,variant:'D',strategy:plans[2],exit:true}));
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
draw=()=>{};""")
Path('test33.cjs').write_text(t,encoding='utf8')

