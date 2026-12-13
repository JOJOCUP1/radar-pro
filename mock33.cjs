const mint='A'.repeat(39)+'pump',pool='B'.repeat(44);
let clock=Date.now(),sells=0;
Date.now=()=>clock;
const later=global.setTimeout;
global.setTimeout=(fn,ms,...a)=>{const due=clock+ms;return later(()=>{clock=Math.max(clock,due);fn(...a)},1)};
global.setInterval=(fn,ms)=>{if(ms===1000)return later(()=>{clock+=12000;fn()},230);if(ms===15000)return later(fn,425)};
global.fetch=async input=>{
 const u=new URL(input),p=u.pathname;
 const j={id:mint,createdAt:new Date(clock-500000).toISOString(),symbol:'TEST',name:'Sample',launchpad:'pump.fun',holderCount:200,decimals:6};
 let data=[];
 if(p.includes('tokens/v2/'))data=[j];
 if(p.includes('new_pools'))data={data:[]};
 if(p.includes('tokens/v1/solana/'))data=[{baseToken:{address:mint,symbol:'TEST'},pairAddress:pool,chainId:'solana',priceUsd:'0.1',liquidity:{usd:20000},volume:{h1:5000},priceChange:{m5:1,h1:2},txns:{m5:{buys:10,sells:10}},pairCreatedAt:clock-500000}];
 if(p.includes('report'))data={mint,markets:[],topHolders:[],token:{}};
 if(p.includes('swap/v2/order')){
 const inputMint=u.searchParams.get('inputMint'),outputMint=u.searchParams.get('outputMint');
 data={inputMint,outputMint,inAmount:u.searchParams.get('amount'),outAmount:inputMint===mint?(++sells===1?'9900000':'16000000'):'100000000',routePlan:[{}],priceImpact:-.25}
 }
 return {status:200,ok:true,json:async()=>data}
};

