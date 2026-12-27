const {chromium}=require('playwright'),fs=require('fs');// Used by audit_emoji.py: draws the emojis in sheets, from the pictures (a) and with the font (b).
const A=process.argv[2]+'/',R=__dirname+'/../';
(async()=>{const j=JSON.parse(fs.readFileSync(A+'emojis.json'));const b=await chromium.launch();
const font=fs.readFileSync(R+'dist/FlagsRevamp.woff2').toString('base64'),W=j.columns*j.cell,H=j.page/j.columns*j.cell;
await Promise.all(['a','b'].map(async k=>{const p=await b.newPage({viewport:{width:W,height:H}});
await p.setContent(`<style>${k=='b'?`@font-face{font-family:F;src:url(data:font/x;base64,${font})}`:''}body{margin:0;background:#888}canvas{display:block}</style><canvas width=${W} height=${H}></canvas>`);
if(k=='b')await p.evaluate(()=>document.fonts.load('100px F','😀'));
for(let i=0;i<j.list.length;i+=j.page){
const what=k=='b'?j.list.slice(i,i+j.page):j.pictures.slice(i,i+j.page).map(f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64'));
await p.evaluate(async([l,k,n,c,size,left,top])=>{const x=document.querySelector('canvas').getContext('2d'),e=c*.76;x.fillStyle='#888';x.fillRect(0,0,1e4,1e4);
x.font=e+'px F';x.textBaseline='alphabetic';x.fillStyle='#000';x.imageSmoothingQuality='high';
await Promise.all(l.map(async(t,m)=>{const X=m%n*c+c*.025,Y=Math.floor(m/n)*c+c*.755;if(k=='b')return x.fillText(t,X,Y);
const g=new Image();g.src=t;await g.decode();x.drawImage(g,X+left*e,Y-top*e,size*e,size*e)}))},[what,k,j.columns,j.cell,j.size,j.left,j.top]);
await p.screenshot({path:A+k+i/j.page+'.png'})}}));await b.close()})()
