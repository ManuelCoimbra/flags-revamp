// Saving a flag as a picture: every SVG looks like the flag in the font, and the buttons of the map and the picker give files.
// node tests/test_pictures.js      (needs playwright; about half a minute)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const dist = path.join(__dirname, '../dist'), types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };
(async () => {
  const server = http.createServer((q, r) => { const f = path.join(dist, decodeURI(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.writeHead(404).end(); r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f)) }).listen(0);
  const at = `http://localhost:${server.address().port}`, browser = await chromium.launch(), errors = [];
  const open = async (page, options = {}) => { const p = await (await browser.newContext({ acceptDownloads: true, ...options })).newPage(); p.on('pageerror', e => errors.push(e.message)); await p.goto(`${at}/${page}`); return p };
  const names = fs.readdirSync(path.join(dist, 'pictures')).map(f => f.replace('.json', '')).sort(), share = 4;
  const compare = async n => {
    const page = await open('map.html'), bad = [];
    for (const name of names.filter((_, i) => i % share === n)) bad.push(...await page.evaluate(async name => {
      const pack = JSON.parse(await new Response(new Blob([Uint8Array.from(atob((await (await fetch(`pictures/${name}.json`)).json()).gzip), c => c.charCodeAt())]).stream().pipeThrough(new DecompressionStream('gzip'))).text()), out = [];
      const face = async (family, url) => { const f = new FontFace(family, `url(${url})`); document.fonts.add(await f.load()) };
      await face('Main', 'FlagsRevampOnly.ttf').catch(() => {}); await document.fonts.load('20px "Flags Revamp"', '\u{1f1f5}\u{1f1f9}');
      await face(`T ${name}`, `towns/${name}.woff2`).catch(() => {});
      const tag = c => '\u{1f3f4}' + [...c.replace('-', '').toLowerCase()].map(x => String.fromCodePoint(0xE0000 + x.charCodeAt())).join('') + '\u{e007f}';
      const draw = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); f(x); return x.getImageData(0, 0, w, h).data };
      const differ = async (code, [x, y, w, h], W) => {
        const H = Math.round(W * h / w), size = W / w * 2048, text = !code.includes('-') && code.length > 2 ? String.fromCodePoint(...code.split('_').map(v => parseInt(v, 16))) : code.length === 2 ? [...code].map(c => String.fromCodePoint(0x1F1A5 + c.charCodeAt())).join('') : tag(code);
        const blob = await PICTURE.make(code, code, 'png', W), image = await createImageBitmap(blob), one = draw(W, H, c => c.drawImage(image, 0, 0, W, H));
        await document.fonts.load(`20px "Flags Revamp"`, text); const family = TREE.apart.includes(code) || (code.length > 6 && code.includes('-')) ? `"T ${name}"` : '"Flags Revamp"', two = draw(W, H, c => { c.font = `${size}px ${family}`; c.fillStyle = '#000'; c.fillText(text, -x * W / w, -y * W / w) });
        // in squares of 8 by 8 points: thin lines may be a little softer in one of them
        const mean = d => { const s = new Float32Array(Math.ceil(W / 8) * Math.ceil(H / 8) * 4); for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) for (let c = 0; c < 3; c++) s[((j >> 3) * Math.ceil(W / 8) + (i >> 3)) * 4 + c] += d[(j * W + i) * 4 + c] / 64; return s }, a = mean(one), b = mean(two);
        let sum = 0; for (let i = 0; i < a.length; i++) sum += Math.abs(a[i] - b[i]);
        return sum / a.length;
      };
      for (const [code, [box]] of Object.entries(pack.flags)) {
        let much = await differ(code, box, 320);
        if (much > 4) much = await differ(code, box, 1280);  // a flag full of fine figures is all soft edges when small
        if (much > 4) out.push(`${code} ${much.toFixed(1)}`);
      }
      return out;
    }, name));
    await page.context().close();
    return bad;
  };
  const buttons = async () => {
    const page = await open('map.html#PT-1106', { viewport: { width: 412, height: 860 } });
    await page.click('#town [data-save]');
    for (const [kind, start] of [['svg', '<svg'], ['png', '\x89PNG'], ['jpg', '\xff\xd8'], ['webp', 'RIFF']]) {
      await page.selectOption('.picture select', '512');
      const [file] = await Promise.all([page.waitForEvent('download'), page.click(`.picture [data-kind=${kind}]`)]);
      assert(file.suggestedFilename().endsWith(`.${kind}`)); const data = fs.readFileSync(await file.path());
      assert.equal(data.subarray(0, start.length).toString('latin1'), start);
      if (kind === 'png') assert.equal(data.readUInt32BE(16), 512);
    }
    await page.context().close();
    const picker = await open('picker-pt.html', { permissions: ['clipboard-read', 'clipboard-write'] });
    await picker.fill('#search', 'Portugal'); await picker.locator('#list [data-n]').first().click(); await picker.click('#said .keep');
    const [file] = await Promise.all([picker.waitForEvent('download'), picker.click('.picture [data-kind=svg]')]);
    assert.equal(file.suggestedFilename(), 'Portugal.svg');
    await picker.context().close();
  };
  const results = await Promise.all([...Array(share).keys()].map(compare).concat(buttons()));
  const bad = results.flat().filter(Boolean);
  await browser.close(); server.close();
  assert.deepEqual(errors, []);
  assert.deepEqual(bad, []);
  console.log('pictures: all checks passed');
})().catch(e => { console.error(e); process.exit(1) });
