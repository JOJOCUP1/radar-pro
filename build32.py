from pathlib import Path
p=Path("RadarPro31.html")
s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
rep('PRO 3.1','PRO 3.2')
rep('მაგრამ ბალანსზე −100% აისახება','ფასის მიღებამდე შეფასება შეჩერებულია')
rep('გაყიდვის პასუხის არქონა, მათ შორის API-ს ხარვეზი, ან აბსოლუტური გავლენა 15%-ზე მეტი სრულ დანაკარგად ითვლება.', 'გაყიდვისას ვცდით სულ 3-ჯერ, 5–10 წმ შუალედით. −100% მხოლოდ სამი დადასტურებული უმარშრუტო პასუხის ან 15%-ზე მეტი აბსოლუტური გავლენისას. API შეცდომისას პოზიცია ღია რჩება და შემდეგ ციკლში მოწმდება.')
rep('<section><h3>საწყისი','''<section><h3>გაყიდვის შემოწმება</h3><div class="grid" id="health"></div>
<small>−100% ითვლება პოზიციების მიხედვით. API შემთხვევა ითვლება ერთხელ საერთო მოთხოვნაზე, ცდების რაოდენობის მიუხედავად. უცნობი ფასი ნაჩვენებია ტირეთი.</small>
<details><summary>ჟურნალი და 3.1-ის გადამოწმება</summary><pre id="audit32"></pre></details></section>
<section><h3>საწყისი''')
rep("throw Error('NO_ROUTE')","throw Error('INVALID_QUOTE')")
rep('!o.routePlan?.length','!Array.isArray(o.routePlan)||!o.routePlan.length')
rep('async function quote(','''function noRoute(o){
 const pattern=/^(?:NO_ROUTES?_FOUND|NO_ROUTE|COULD_NOT_FIND_ANY_ROUTE|no routes? found(?: for (?:this|the) (?:swap|pair))?|could not find any route|no routes? available)[.!]?$/i;
 return !o?.outAmount && [o?.errorCode,o?.code,o?.error,o?.message,o?.errorMessage,o?.error?.code].some(v=>typeof v==='string'&&pattern.test(v.trim()))
}
async function quote(''')
rep("const r=await json(JUP+'swap","const res=await fetch(JUP+'swap")
rep("100}),{cache:'no-store'});","""100}),{cache:'no-store',credentials:'omit',signal:AbortSignal.timeout(11000)});
 if(!res.ok&&![400,422].includes(res.status))throw Error('HTTP '+res.status);
 const r=await res.json();
 if(noRoute(r))return {error:'NO_ROUTE',at,received:Date.now()};
 if(!res.ok)throw Error('HTTP '+res.status);""")
rep("const fail=q.error||", """if(q.error&&!(q.error==='NO_ROUTE'&&q.confirmed))return {api:true,usd:null};
 const fail=q.error||""")
rep("const dbkey='RadarJup.v31'","const dbkey='RadarJup.v32'")
rep("localStorage.getItem(dbkey))","localStorage.getItem(dbkey)||localStorage.getItem('RadarJup.v31'))")
rep('function save(){',"""function migrate(){
 if(lab.v32)return;
 lab.v32=true;lab.history=lab.errors.map(e=>({...e}));lab.incidents=0;lab.recovered=0;lab.unresolved=0;
 for(const b of lab.books)for(const t of b.trades){
 if(t.reason!=='გაუყიდავი'||Math.abs(t.sellImpact)>15)continue;
 t.legacyError=t.error||'UNKNOWN';t.legacyExit=t.exit;
 for(const k of ['exit','reason','net','returnedUSDC','exitLiquidity','markTime'])delete t[k];
 t.mark=null;t.pending=true;t.error='API შეცდომა • 3.1 / '+t.legacyError;
 const k=modes.findIndex(m=>m.id===t.variant);b.drops[k]=0;b.peaks[k]=1000;
 }
}
migrate();
function save(){""")
rep("metadataAt,source'","metadataAt,source,pending,legacyError,legacyExit,attempts,lastApi,apiCount'")
rep('failed:closed','api:book.trades.filter(t=>t.pending).length,failed:closed')
rep('<th>გაუყიდავი</th>','<th>−100%</th><th>API შეცდომა</th>')
rep('v.failed,v.n?', 'v.failed,v.api,v.n?')
rep("t.reason||'ღია'","t.pending?'API შეცდომა':t.reason||'ღია'")
rep("function draw(){","""function health(){
 const ts=all(),loss=ts.filter(t=>t.reason==='გაუყიდავი'),restored=ts.filter(t=>t.legacyExit);
 const cards=[['დადასტურებული −100%',loss.length],['გავლენა >15%',loss.filter(t=>Math.abs(t.sellImpact)>15).length],['მარშრუტის გარეშე',loss.filter(t=>t.error==='NO_ROUTE').length],['API შეცდომა · ღია პოზიციები',ts.filter(t=>t.pending).length],['API შემთხვევა · 3.2 გაყიდვა',lab.incidents],['ცდებით აღდგენილი',lab.recovered],['3 ცდის შემდეგ დარჩენილი შემთხვევები',lab.unresolved],['3.1 · გაუქმებული −100%',restored.length]];
 $('health').replaceChildren(...cards.map(([name,value])=>{const a=el('article',name);a.append(el('b',value));return a}));
 $('audit32').textContent=['3.1 • '+lab.history.length,...lab.history.map((e,i)=>(i+1)+' '+e.time+' '+e.mint+' '+e.error+' • '+ts.filter(t=>t.mint===e.mint&&(t.legacyError||t.error)===e.error&&Math.abs(Date.parse(t.legacyExit||t.exit)-Date.parse(e.time))<2000).length+' პოზიცია'),'3.2 • ბოლო ჩანაწერები',...lab.errors.slice(lab.errors.length>=500?0:lab.history.length).slice(-30).map(e=>[e.time,e.mint,e.error].join(' '))].join('\\n')
}
function draw(){
 health();""")
rep('ბოლო ხარვეზები','ჟურნალის ჩანაწერები')
rep(" const [q,ref]=await Promise.all([quote(t.mint,USD,t.units),dexRef(t.mint,t.pool)]),{fail,usd}=liquidation(q);", """ let q,ref;
 const errors=[];
 for(let attempt=1;attempt<=3;attempt++){
 if(attempt>1){$('phase').textContent='გაყიდვა • ცდა '+attempt+'/3 • '+t.mint.slice(0,8);await sleep(5000+Math.floor(Math.random()*5001))}
 const dexTask=dexRef(t.mint,t.pool);
 q=await quote(t.mint,USD,t.units);
 q.attempts=attempt;
 if(!q.error){ref=await dexTask;break}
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
 ref??={};""")
rep("if(fail)error(t.mint,fail);","if(fail)error(t.mint,fail);")
Path("RadarPro32.html").write_text(s,encoding="utf8")
