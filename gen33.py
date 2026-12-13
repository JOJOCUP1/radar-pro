from pathlib import Path
s=Path('RadarPro32Lab.html').read_text(encoding='utf8')
def rep(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
def cut(a,b,c):
 global s
 i=s.index(a);s=s[:i]+c+s[s.index(b,i):]
rep('PRO 3.2','PRO 3.3')
rep('<h1>მემკოინების <i>სკანერი</i></h1>',"""<h1>სტრატეგიების <i>შედარება</i></h1>
<section><div class="row"><h3 id="mode33">მიმდინარე ტესტის ანალიზი</h3><button id="activate">3.3 • ახალი სიმულაცია</button></div>
<p id="note33"></p><div class="grid" id="cards33"></div>
<p id="quality"></p><button id="report33">ანალიზი CSV</button>
<p>დახურული გარიგებები • დამატებითი ხარჯის სამი სცენარი თითო $10-ზე. საუკეთესო ტოკენის გამოკლება მოიცავს იმავე ტოკენის ყველა გარიგებას. შედეგი დოლარშია.</p>
<table><thead><tr><th>სტრატეგია</th><th>რეჟიმი</th><th>დახურული</th><th>ტოკენი</th><th>საშუალო $</th><th>−$0.02</th><th>−$0.05</th><th>−$0.10</th><th>საუკეთესო ტოკენის გარეშე¹</th><th>კონტროლთან Δ / გარიგება¹</th><th>დაგვიანება²</th></tr></thead><tbody id="stress"></tbody></table>
<small>¹ $0.05 დამატებითი ხარჯით. ² timeout-ის საშუალო გადაცილება წამებში. სცენარები ვარაუდებია. კონტროლთან სხვაობა სხვადასხვა ტოკენებსაც ადარებს.</small>
<details open><summary>D • იგივე შესვლა, TP 15%, 5 წუთი, SL −10%-ით და მის გარეშე</summary><p id="paired"></p></details>
<details><summary>ხარისხი და გამოტოვებული სიგნალები</summary><pre id="rejected"></pre></details></section>""")
rep('</style>',"""#stress td:first-child,#stress td:nth-child(2){text-align:left}#stress td:first-child{position:sticky;left:0;background:#101b2a}#stress tr:hover{background:#192d3d}#activate{background:#123d38;color:#8effd7}#cards33 article{padding:10px}#cards33 b{font-size:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere}button:disabled{display:none}</style>""")
rep("dbkey='RadarJup.lab32.24h'","dbkey='RadarJup.lab33.24h'")
rep("let storage;", """let storage,observe=true,ready=false,legacyStore,observedEnd=0;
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
function showStress(){
 const ts=all().filter(t=>t.strategy!=='Manual'),rows=stressRows(ts),unique=uniqueRows(ts);
 const open=ts.filter(t=>!t.exit),stale=open.filter(t=>!t.markTime||Date.now()-t.markTime>180000);
 const robust=rows.filter(r=>r.closed>=30&&r.mints>=20&&r.net10>0&&r.withoutBestMint05>0&&r.vsControl05>0);
 const cards=[['უნიკალური შესვლა',unique.length],['ტოკენი',new Set(ts.map(t=>t.mint)).size],['დახურული პოზიცია',ts.length-open.length],['უცნობი შეფასება',stale.length],['შემოწმება გაიარა',robust.length+' / 24']];
 $('cards33').replaceChildren(...cards.map(([k,v])=>{const a=el('article',k);a.append(el('b',v));return a}));
 $('mode33').textContent=observe?'3.2 • მხოლოდ დაკვირვება':'3.3 • ვირტუალური ტესტი';
 $('quality').textContent='წინასწარი კრიტერიუმები • ≥30 დახურული, ≥20 ტოკენი, დადებითი შედეგი $0.10 ხარჯით, საუკეთესო ტოკენის გარეშეც მოგება და კონტროლზე უკეთესი საშუალო. '+(robust.map(r=>r.strategy+' '+r.variant).join(', ')||'ჯერ არცერთი.')+' ეს მოგებას არ ადასტურებს.';
 $('stress').replaceChildren();
 for(const r of rows){
 const tr=$('stress').insertRow();
 Object.values(r).forEach((v,i)=>{const td=tr.insertCell();td.textContent=v==null?'—':i<4?v:i===10?v.toFixed(1)+' წმ':fmt(v);if(i>=4&&i<10&&v!=null)td.className=v>0?'up':v<0?'down':''})
 }
 $('paired').textContent=observe?'3.2 შუალედურ ფასებს არ ინახავდა. წყვილები 3.3-ში შეგროვდება.':plans.slice(0,7).map(name=>{
 const a=ts.filter(t=>t.strategy===name&&t.variant==='D'&&t.exit&&Number.isFinite(t.altNet));
 return name+' ('+a.length+') Δ SL − ჩვეულებრივი D '+(a.length?fmt(a.reduce((z,t)=>z+t.altNet-t.net,0)):'—')
 }).join('   •   ');
 $('rejected').textContent=JSON.stringify(lab.rejections||{},null,2)+'\\n'+(lab.errors||[]).slice(-5).map(e=>[e.time,e.mint,e.error].join(' ')).join('\\n');
 $('activate').disabled=!observe||Date.now()<observedEnd||open.length>0;
 $('note33').textContent=observe?'3.2-ის შენახული შედეგები • 15 წამში ერთხელ • დამატებითი საბაზრო მოთხოვნების გარეშე. ახალი ტესტი ხელმისაწვდომია ძველი პოზიციების დახურვის შემდეგ.':'გასვლები ცალკე მოწმდება. ყველაზე ხანგრძლივი ბოლო შუალედი '+(lab.maxGap||0).toFixed(1)+' წმ. 3.3-ის დამატებითი ფილტრი გამორიცხავს ცნობილ კრიტიკულ რისკებს და ლიკვიდობის 30%-ზე მეტ ვარდნას Control-ის გარდა.'
}
""")
rep('function save(){','function save(){if(observe||!ready)return;')
rep(' draw();render();refresh()\n  }' if False else ' draw();render();refresh()\n}',""" ready=true;draw();render();monitor();refresh()
}""")
rep('function draw(){','function draw(){if(!ready)return;showStress();')
rep('async function refresh(){','async function refresh(){if(observe||!ready)return;')
rep('async function manual(r){','async function manual(r){if(observe||!ready)return;')
rep("async function cycle(){","async function cycle(){if(observe||!ready)return;")
rep("if(!q.error){ref=await dexTask;break}","if(!q.error){ref=await Promise.race([dexTask,sleep(350).then(()=>({}))]);break}")
rep("const [q,ref]=await Promise.all([delayed(r.a,signal),sleep(5800).then(()=>dexRef(r.a,r.pair))]);","const dx=sleep(5800).then(()=>dexRef(r.a,r.pair));const q=await delayed(r.a,signal),ref=await Promise.race([dx,sleep(350).then(()=>({}))]);")
rep('const why=exitRule(p,q,fail,usd,manual)',"""if(!manual)pairSL(p,q,fail,usd);
 const gapMs=q.received-(p.markTime||p.buyOutTime);
 p.longestGapMs=Math.max(p.longestGapMs||0,gapMs);lab.maxGap=Math.max(lab.maxGap||0,gapMs/1000);
 p.quoteLatencyMs=q.received-q.at;
 const why=exitRule(p,q,fail,usd,manual)""")
rep("excludedAccounts'.split","excludedAccounts,altReason,altNet,altTime,longestGapMs,quoteLatencyMs,riskFlag'.split")
cut(' const groups=new Map();',' if(!last||Date.now()-last>90000)',"")
cut('async function slot()', 'function parseQuote',"""const waiting=[];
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
 for(const t of all())if(!t.exit&&t.strategy!=='Manual'){
 const k=t.mint+'|'+t.units;
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push(t)
 }
 const urgency=g=>Math.min(...g.map(p=>Math.max(p.retryAt||0,Math.min((p.markTime||p.buyOutTime)+9000,p.buyOutTime+p.sec*1000))));
 return [...groups].filter(([key,g])=>!inFlight.has(key)&&urgency(g)<=now).sort((a,b)=>urgency(a[1])-urgency(b[1]))
}
function monitor(){
 if(observe||!ready||lab.paused)return;
 for(const [key,g] of dueGroups(Date.now())){
 if(inFlight.size>=2)break;
 inFlight.add(key);
 sellGroup(g).then(()=>{for(const t of g)t.retryAt=t.pending?Date.now()+15000:0}).catch(e=>error('monitor',e.message)).finally(()=>inFlight.delete(key))
 }
}
""")
rep(' await slot();const at=Date.now();',' await slot(signal?3:2);const at=Date.now();')
rep('if(!res.ok&&![400,422]',"throttle(res);if(!res.ok&&![400,422]")
rep('...opts});if(!r.ok)',"...opts});if(url.startsWith(JUP))throttle(r);if(!r.ok)")
rep("if(y.mint===r.a)x=y}catch{}\n return meta(r,x,j)","""if(y.mint===r.a)x=y}catch(e){countSkip('RugCheck API')}
 const riskFlag=(x.risks||[]).some(z=>/danger|critical/i.test(z.level))||r.flags?.includes('ლიკვიდობა დაეცა >30%')||x.rugged===true;
 return {...meta(r,x,j),riskFlag}""")
rep('if(!validQuote(r)||!(m.top10','if(m.riskFlag||!validQuote(r)||!(m.top10')
rep('const ids=[0,1,2,3,4,5,6]',"""if(m.riskFlag)countSkip('რისკი');
 else if(!(m.top10>0))countSkip('უცნობი top-10');
 else if(m.top10>50)countSkip('top-10 >50%');
 const ids=[0,1,2,3,4,5,6]""")
rep("lab.skips++;continue","lab.skips++;countSkip(opened[0].entryCost==null?'უცნობი ფასი':'ხარჯი >3%');continue")
rep('const active=candidates.filter','const active=candidates.filter')
rep(' const info=new Map();',""" if(active.length){const offset=(lab.offset||0)%active.length;active.push(...active.splice(0,offset));lab.offset=offset+5}
 const info=new Map();""")
rep("for(let n=0;n<active.length;n+=4){", "for(let n=0;n<active.length;n+=4){")
rep("const p=lab.books[7].trades.find", "const p=lab.books[7].trades.find")
rep("t.strategy!=='Manual'){\n const k=t.mint","true){\n const k=t.mint")
rep('if(working||busy)return;', 'if(working||busy||inFlight.size)return;')
rep('if(observe||!ready||lab.paused)return;', 'if(observe||!ready||lab.paused||manualBusy)return;')
rep('async function manual(r){','let manualBusy=false;async function manual(r){')
rep("try{if(p)await sellGroup","manualBusy=true;try{if(p)await sellGroup")
rep("finally{working=false;$('phase').textContent='მზადაა'","finally{working=false;manualBusy=false;$('phase').textContent='მზადაა'")
rep("if(!t.exit&&true)","if(!t.exit)")
rep("სიგნალების სრული შემოწმება შესწორების შემდეგ","სიგნალების ციკლები")
rep('3.2 • ბოლო ჩანაწერები','ბოლო ჩანაწერები')
cut("setInterval(()=>",'</script>',"""const freshLab=structuredClone(lab);
function lockControls(lock){for(const id of ['pause','go','add','auto'])$(id).disabled=lock}
function readSnap(db,key){return new Promise((ok,no)=>{const req=db.transaction('snap').objectStore('snap').get(key);req.onsuccess=()=>ok(req.result);req.onerror=no})}
async function preview(){
 if(!observe)return;
 try{
 if(!legacyStore)legacyStore=await new Promise((ok,no)=>{const req=indexedDB.open(legacyKey);req.onupgradeneeded=()=>req.transaction.abort();req.onerror=no;req.onsuccess=()=>ok(req.result)});
 const old=await readSnap(legacyStore,legacyKey);
 if(!old)throw Error('empty');
 if(!observe)return;
 lab=old;end=observedEnd=Date.parse(old.started)+86400000;ready=true;draw();
 $('phase').textContent='დაკვირვება • '+new Date().toLocaleTimeString();
 $('coverage').textContent='საბაზრო სკანერი მუშაობს 3.2-ის ჩანართში'
 }catch(e){$('note33').textContent='3.2-ის ჩანაწერები ამ მისამართზე ვერ მოიძებნა. შეგიძლიათ დაიწყოთ ცალკე სიმულაცია.'}
}
async function activate(){
 if(!observe||Date.now()<observedEnd||watch().length)return;
 const run=async lock=>{
 if(!lock){$('note33').textContent='3.3 უკვე გაშვებულია სხვა ჩანართში';return}
 observe=false;ready=false;lab=structuredClone(freshLab);lab.started=iso(Date.now());end=Date.now()+86400000;
 lockControls(false);$('activate').disabled=true;await startLab();
 setInterval(()=>{if($('auto').checked&&Date.now()<end)refresh()},30000);
 setInterval(monitor,1000);setInterval(draw,10000);
 await new Promise(()=>{})
 };
 if(navigator.locks)navigator.locks.request(dbkey,{ifAvailable:true},run);else run(true)
}
$('report33').onclick=()=>{const rows=stressRows(all());download(Object.keys(rows[0]),rows,'analysis33')};
$('activate').onclick=activate;lockControls(true);preview();setInterval(preview,15000);
""")
Path('RadarPro33.html').write_text(s,encoding='utf8')

