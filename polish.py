from pathlib import Path
p=Path('RadarPro32.html')
s=p.read_text(encoding='utf8')
s=s.replace("const cards=[", """const feeds=['Gecko','DEX','dex','metadata','Jupiter discovery'];
 lab.feedErrors??=lab.errors.filter(e=>feeds.includes(e.mint)).length;
 const cards=[['წყაროების API შეცდომა',lab.feedErrors],['−100% · უნიკალური შეფასება',new Set(loss.map(t=>t.mint+'|'+t.exit+'|'+t.units)).size],""")
s=s.replace("function error(a,what){","function error(a,what){if(['Gecko','DEX','dex','metadata','Jupiter discovery'].includes(a))lab.feedErrors=(lab.feedErrors||0)+1;")
s=s.replace("['3.1 • '+lab.history.length", """['დადასტურებული −100%',...loss.map(t=>[t.exit,t.variant,t.strategy,t.mint,t.error,pct(t.sellImpact)].join(' ')),'3.1 • '+lab.history.length""")
s=s.replace("lab.errors.slice(lab.errors.length>=500?0:lab.history.length)","lab.errors.filter(e=>!lab.history.some(h=>h.time===e.time&&h.mint===e.mint))")
s=s.replace("if(!o.", "if(!o.")
s=s.replace("if(o.inputMint!==a","if(o.error||o.errorCode||o.inputMint!==a")
s=s.replace("return !o?.outAmount &&", "return (o?.outAmount==null||String(o.outAmount)==='0') &&")
s=s.replace("if(noRoute(r))","if(noRoute(r)&&(!r.inputMint||r.inputMint===a)&&(!r.outputMint||r.outputMint===b)&&(r.inAmount==null||String(r.inAmount)===n))")
s=s.replace("p.apiCount=(p.apiCount||0)+1;", "p.apiCount=(p.apiCount||0)+1;")
p.write_text(s,encoding='utf8')
p=Path('radar32.py')
s=p.read_text(encoding='utf8').replace("or o.get('outAmount'):return False","or str(o.get('outAmount')) not in ('None','0'):return False")
s=s.replace("if no_route(o):return dict", "if no_route(o) and o.get('inputMint',a)==a and o.get('outputMint',b)==b and str(o.get('inAmount',n))==str(n):return dict")
s=s.replace("if o.get('inputMint')!=a","if o.get('error') or o.get('errorCode') or o.get('inputMint')!=a")
s=s.replace("    with ThreadPoolExecutor(1) as executor:\n        f=executor.submit(dexref,mint,pool)\n        q=quote(a,b,n,signal)\n        q['dex'],q['dexTime']=f.result()\n        return q","""    executor=ThreadPoolExecutor(1)
    try:
        f=executor.submit(dexref,mint,pool)
        q=quote(a,b,n,signal)
        if not q.get('error'):q['dex'],q['dexTime']=f.result()
        return q
    finally:executor.shutdown(wait=False,cancel_futures=True)""")
p.write_text(s,encoding='utf8')
