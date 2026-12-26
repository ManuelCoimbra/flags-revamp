// Renders every added flag twice (font glyph, source SVG) to PNGs for compare.py. With "towns" after the folder: the towns' font.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const ASC=2189;
const root=path.resolve(__dirname,'..'),out=process.argv[2],set=process.argv[3]||'flags';
const flags=JSON.parse(fs.readFileSync(`${root}/${set}.json`));
const seq=c=>c=='XL-LEV'?'\u{10f000}':String.fromCodePoint(...(c.includes('-')?[0x1F3F4,...[...c.replace('-','').toLowerCase()].map(x=>0xE0000+x.charCodeAt()),0xE007F]:[...c].map(x=>0x1F1E6+x.charCodeAt()-65)));
const font='data:font/ttf;base64,'+fs.readFileSync(root+'/dist/FlagsRevamp'+(set=='towns'?'Towns':'')+'.ttf').toString('base64');
(async()=>{
  const b=await chromium.launch(),codes=Object.keys(flags),drawn=codes.filter(c=>!flags[c].same_as);
  const css=`@font-face{font-family:F;src:url(${font})}body{margin:0;background:#d8d4c8}`;
  const p=await b.newPage({viewport:{width:1540,height:1200}});
  const per=60; // 6 columns; cell 256x120, flag 90px high (em 102.4px)
  for(const mode of ['font','svg'])for(let n=0;n*per<drawn.length;n++){
    const cells=drawn.slice(n*per,n*per+per).map((c,i)=>{
      const x=(i%6)*256,y=Math.floor(i/6)*120;
      const w=mode=='svg'&&`<img src="data:image/svg+xml;base64,${fs.readFileSync(`${root}/${set}/${c}.svg`).toString('base64')}" style="position:absolute;left:${x+5}px;top:${y+5}px;height:90px;width:WIDTH_${c}px">`;
      return mode=='svg'?w:`<span class=g data-c=${c} style="position:absolute;left:${x}px;top:${y+5+90-5-ASC/2048*102.4}px;font:102.4px/1 F;line-height:${2789/2048*102.4}px;white-space:nowrap">${seq(c)}</span>`}).join('');
    let html=`<meta charset=utf8><style>${css}</style>${cells}`;
    if(mode=='svg')html=html.replace(/WIDTH_([A-Z-]+)px/g,(_,c)=>widths[c]-10+'px');
    await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
    if(mode=='font'){globalThis.widths=globalThis.widths||{};Object.assign(widths,Object.fromEntries(await p.$$eval('.g',e=>e.map(x=>[x.dataset.c,x.getBoundingClientRect().width]))))}
    await p.screenshot({path:`${out}/${mode}${n}.png`,clip:{x:0,y:0,width:1536,height:1200}});
  }
  fs.writeFileSync(out+'/drawn.json',JSON.stringify([drawn,widths]));await b.close()})()
