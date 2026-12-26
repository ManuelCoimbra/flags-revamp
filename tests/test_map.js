// node tests/test_map.js DIR: clicks every municipality in dist/map.html, tries each language and pictures them in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' }, files = new Set();
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    files.add(path.relative(dist, f));
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }).end(fs.readFileSync(f));
  }).listen(0);
  const browser = await chromium.launch(), errors = [];
  const open = async (name, options) => {
    const page = await (await browser.newContext({ permissions: ['clipboard-read', 'clipboard-write'], ...options })).newPage();
    page.on('pageerror', e => errors.push(`${name} ${e.message}`)); page.on('console', m => m.type() === 'error' && errors.push(`${name} ${m.text()}`));
    await page.goto(`http://localhost:${server.address().port}/${name}`); await page.waitForTimeout(500);
    return page;
  };
  const page = await open('map.html', { viewport: { width: 1200, height: 900 }, reducedMotion: 'reduce' });
  const towns = await page.evaluate(() => MAP.towns.map(t => [t[0], t[1]]));
  assert.equal(towns.length, 308);
  // From the list the map moves so that the town is in the middle; then its own middle has to answer to a click there
  const wrong = await page.evaluate(async () => {
    const wrong = [], canvas = document.getElementById('canvas'), box = canvas.getBoundingClientRect();
    const wait = () => new Promise(r => requestAnimationFrame(() => r()));
    for (const [n, [code, name]] of MAP.towns.entries()) {
      document.querySelector(`#list [data-n="${n}"]`).click();
      const shown = document.querySelector('#town h2').textContent;
      if (shown !== name) wrong.push(`${name}: list shows ${shown}`);
      if (location.hash !== `#${code}`) wrong.push(`${name}: address ${location.hash}`);
    }
    await wait();
    document.querySelector('[data-z=all]').click(); await wait();
    return wrong;
  });
  assert.deepEqual(wrong, []);
  await page.evaluate(() => document.fonts.ready);
  const missing = await page.evaluate(() => {
    const c = document.createElement('canvas').getContext('2d'), bad = [];
    for (const [code, name] of MAP.towns) {
      const text = '\u{1f3f4}' + [...`pt${code}`].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join('') + '\u{e007f}';
      c.font = `100px "Towns PT-${code.slice(0, 2)}"`;
      const w = c.measureText(text).width, flag = c.measureText('\u{1f3f4}').width;
      if (Math.abs(w - flag) < 1 || w > 200 || w < 60) bad.push([name, w]);
    }
    return bad;
  });
  assert.deepEqual(missing, []);
  // Clicks on the whole map, at the middle of each town that is wide enough there
  await page.click('#close');
  const spots = await page.evaluate(() => {
    const boxes = [1e9, 1e9, -1e9, -1e9], see = (x, y) => { boxes[0] = Math.min(boxes[0], x); boxes[1] = Math.min(boxes[1], y); boxes[2] = Math.max(boxes[2], x); boxes[3] = Math.max(boxes[3], y); };
    for (const a of MAP.arcs) { let x = 0, y = 0; for (let i = 0; i < a.length; i += 2) see(x += a[i], y += a[i + 1]); }
    for (const [x, y, , h] of Object.values(MAP.frames).slice(1)) { see(x, boxes[1]); see(boxes[0], y + h); }
    const r = document.getElementById('canvas').getBoundingClientRect(), k = Math.min((r.width - 28) / (boxes[2] - boxes[0]), (r.height - 28) / (boxes[3] - boxes[1]));
    const x0 = r.left + r.width / 2 - k * (boxes[0] + boxes[2]) / 2, y0 = r.top + r.height / 2 - k * (boxes[1] + boxes[3]) / 2;
    return MAP.towns.filter(t => t[4][2] * k > 2).map(t => [t[1], x0 + t[4][0] * k, y0 + t[4][1] * k]);
  });
  assert(spots.length > 250, spots.length);
  for (const [name, x, y] of spots) {
    await page.mouse.click(x, y);
    assert.equal(await page.textContent('#town h2'), name);
  }
  await page.fill('#search', 'setubal'); await page.press('#search', 'Enter');
  assert.equal(await page.textContent('#town h2'), 'Setúbal');
  await page.click('#copy');
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), '\u{1f3f4}' + [...'pt1512'].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join('') + '\u{e007f}');
  await page.fill('#search', '<b>"'); assert(await page.isVisible('#none'));
  await page.screenshot({ path: `${out}/desk.png` });
  for (const lang of ['', '-pt', '-pt-br', '-es', '-ca', '-eu']) {
    const phone = await open(`map${lang}.html#0603`, { viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true });
    assert.equal(await phone.textContent('#town h2'), 'Coimbra');
    assert(await phone.evaluate(() => document.documentElement.scrollWidth === 360 && innerWidth === 360), lang);
    assert(await phone.evaluate(() => document.getElementById('map').clientHeight > 250), lang);
    if (lang) assert(!/Choose a|Zoom in|Copy flag|District of/.test(await phone.content().then(t => t.replace(/<script[\s\S]*?<\/script>/g, ''))), lang);
    await phone.waitForTimeout(500); await phone.screenshot({ path: `${out}/phone${lang}.png` });
    await phone.context().close();
  }
  assert.deepEqual(errors, []);
  console.log(`${towns.length} municipalities, ${spots.length} clicked on the whole map, ${files.size} files: all checks passed`);
  await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1); });
