const {chromium}=require('playwright'),fs=require('fs');// Used by audit_emoji.py: draws the emojis in sheets with both fonts.
const A=process.argv[2]+'/',R=__dirname+'/../';
(async()=>{const j=JSON.parse(fs.readFileSync(A+'emojis.json'));const b=await chromium.launch();const todo=[];
const fonts={a:'source/emoji/NotoColorEmoji-Yellow.ttf',b:'dist/FlagsRevamp.woff2'};
for(const k in fonts)for(let i=0;i<j.list.length;i+=j.page)todo.push([k,i]);
for(const k in fonts)fonts[k]=fs.readFileSync(R+fonts[k]).toString('base64');
await Promise.all(['a','b'].map(async k=>{const p=await b.newPage({viewport:{width:j.columns*j.cell,height:j.page/j.columns*j.cell}});
await p.setContent(`<style>@font-face{font-family:F;src:url(data:font/x;base64,${fonts[k]})}body{margin:0;background:#888}canvas{display:block}</style><canvas width=${j.columns*j.cell} height=${j.page/j.columns*j.cell}></canvas>`);
await p.evaluate(()=>document.fonts.load('100px F','😀'));
for(const [kk,i] of todo.filter(t=>t[0]==k)){await p.evaluate(([l,n,c])=>{const x=document.querySelector('canvas').getContext('2d');x.fillStyle='#888';x.fillRect(0,0,1e4,1e4);
x.font=c*.76+'px F';x.textBaseline='alphabetic';x.fillStyle='#000';l.forEach((e,m)=>x.fillText(e,m%n*c+c*.025,Math.floor(m/n)*c+c*.755))},[j.list.slice(i,i+j.page),j.columns,j.cell]);
await p.screenshot({path:A+k+i/j.page+'.png'})}}));await b.close()})()
