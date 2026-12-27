const {chromium}=require('playwright'),fs=require('fs');// Used by audit.py: draws each flag's source and its converted shapes.
const A=process.argv[2]+'/',F=__dirname+'/../flags/';
(async()=>{const w=JSON.parse(fs.readFileSync(A+'w.json'));const todo=Object.keys(w).filter(c=>w[c]);const b=await chromium.launch();
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage();let c;while(c=todo.pop()){const W=Math.round(w[c]*.6),H=1080;await p.setViewportSize({width:W,height:H});
for(const [k,f] of [['a',F+c+'.svg'],['b',A+c+'.svg']]){await p.setContent(`<body style="margin:0;background:#888"><canvas width=${W} height=${H} style="display:block"></canvas>`);
let s=fs.readFileSync(f).toString('base64');
await p.evaluate(async([s,W,H])=>{const i=new Image();i.src='data:image/svg+xml;base64,'+s;await i.decode();document.querySelector('canvas').getContext('2d').drawImage(i,0,0,W,H)},[s,W,H]);
await p.screenshot({path:A+c+'.'+k+'.png'})}}}));await b.close()})()
