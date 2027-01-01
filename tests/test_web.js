const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');// Used by test_web.py: pages with the whole fonts and with dist/web/.
const OUT=process.argv[2]+'/',D=path.join(__dirname,'../dist/');
(async()=>{const j=JSON.parse(fs.readFileSync(OUT+'pages.json'));
const server=http.createServer((q,r)=>{const p=q.url.split('?')[0];if(p=='/')return r.writeHead(200,{'content-type':'text/html'}).end('<!DOCTYPE html>');const f=path.join(D,p);fs.existsSync(f)?r.end(fs.readFileSync(f)):r.writeHead(404).end()}).listen(0);
const base='http://127.0.0.1:'+server.address().port;const b=await chromium.launch();
// For pictures: without this, machines round letters apart, and differently for a part of a font
const even=await chromium.launch({args:['--font-render-hinting=none']});
const files={Regular:['',400,'normal'],Bold:['-Bold',700,'normal'],Italic:['-Italic',400,'italic'],BoldItalic:['-BoldItalic',700,'italic']};
const whole='<style>'+Object.values(files).map(([f,w,s])=>`@font-face{font-family:"Flags Revamp";font-weight:${w};font-style:${s};src:url(${base}/FlagsRevamp${f}.woff2)}`).join('')+'</style>';
const web=`<link rel="stylesheet" href="${base}/web/flags-revamp.css">`;const got={};
const draw=async(page,css,shot)=>{const c=await (shot?even:b).newContext({viewport:{width:1200,height:900}});const p=await c.newPage();const used=[];
p.on('response',async r=>{if(r.url().includes('.woff2'))used.push([path.basename(r.url()),+(fs.statSync(path.join(D,new URL(r.url()).pathname)).size)])});
await p.goto(base+'/');await p.setContent(`<!DOCTYPE html><meta charset="utf-8">${css}<style>body{margin:8px;background:#fff;font-family:"Flags Revamp"}</style>${page.html}`);
for(let n=-1;n!=used.length;){n=used.length;await p.evaluate(async()=>{await document.fonts.ready;document.body.offsetHeight;await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,250)));await document.fonts.ready})}
if(shot)await p.screenshot({path:OUT+shot,fullPage:true});await c.close();return used};
const todo=Object.entries(j);await Promise.all([0,1,2].map(async()=>{let t;while(t=todo.shift()){const [n,page]=t;
got[n]=await draw(page,web,page.compare&&n+'.web.png');if(page.compare)await draw(page,whole,n+'.whole.png')}}));
fs.writeFileSync(OUT+'got.json',JSON.stringify(got));await b.close();await even.close();server.close()})()
