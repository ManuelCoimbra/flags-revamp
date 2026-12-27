// The fonts of towns, and Flags Revamp behind it, must draw each flag as its own font does.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),read=f=>'data:font/ttf;base64,'+fs.readFileSync(`${root}/dist/${f}.ttf`).toString('base64');
const tag=c=>String.fromCodePoint(0x1F3F4,...[...c.replace('-','').toLowerCase()].map(x=>0xE0000+x.charCodeAt()),0xE007F);
const list=f=>Object.keys(JSON.parse(fs.readFileSync(`${root}/${f}.json`))).map(tag),towns=list('towns'),overseas=list('overseas');
const others=['GB-ENG','GB-SCT','US-TX','PT-20','PT-30','ES-CT','CH-GE'].map(tag).concat(['\u{1F1F5}\u{1F1F9}','\u{1F3F4}\u200D\u2620\uFE0F']);
const check=async([towns,overseas,others])=>{
  const c=document.createElement('canvas');c.width=300;c.height=130;const x=c.getContext('2d',{willReadFrequently:true});
  const draw=(t,f)=>{x.fillStyle='#fff';x.fillRect(0,0,300,130);x.fillStyle='#000';x.font=`80px ${f}`;x.fillText(t,5,90);return [x.measureText(t).width,x.getImageData(0,0,300,130).data]};
  await Promise.all(['Towns','Overseas','Flags'].map(f=>document.fonts.load('80px '+f)));
  const bad=[];
  for(const [list,own] of [[towns,'Towns'],[overseas,'Overseas'],[others,'Flags']])for(const t of list){const both='Towns,Overseas,Flags';
    const [w,a]=draw(t,own),[v,b]=draw(t,both);let n=0,ink=0;
    for(let i=0;i<a.length;i++){if(Math.abs(a[i]-b[i])>40)n++;if(a[i]<200)ink++}
    if(n||Math.abs(w-v)>.1||ink<500)bad.push([[...t].map(c=>c.codePointAt().toString(16)).join(' '),both,w,v,n]);
  }
  return bad};
(async()=>{const b=await chromium.launch(),p=await b.newPage();
  await p.setContent(`<style>@font-face{font-family:Towns;src:url(${read('FlagsRevampTowns')})}@font-face{font-family:Overseas;src:url(${read('FlagsRevampOverseasTowns')})}@font-face{font-family:Flags;src:url(${read('FlagsRevampOnly')})}</style>`);
  const bad=await p.evaluate(check,[towns,overseas,others]);console.log(await b.version(),bad.length?bad:`${towns.length} + ${overseas.length} towns and ${others.length} other flags: all as in their own font`);await b.close();process.exit(bad.length?1:0)})()
