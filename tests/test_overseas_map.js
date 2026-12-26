// node tests/test_overseas_map.js DIR: opens every town of dist/map-overseas.html by list and by click, tries each language and pictures them in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
const names = JSON.parse(fs.readFileSync(path.join(__dirname, '../overseas.json')));
const flag = code => '\u{1f3f4}' + [...code.replace('-', '').toLowerCase()].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join('') + '\u{e007f}';
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
  }).listen(0);
  const browser = await chromium.launch(), errors = [];
  const open = async (name, options) => {
    const page = await (await browser.newContext({ permissions: ['clipboard-read', 'clipboard-write'], ...options })).newPage();
    page.on('pageerror', e => errors.push(`${name} ${e.message}`)); page.on('console', m => m.type() === 'error' && errors.push(`${name} ${m.text()}`));
    await page.goto(`http://localhost:${server.address().port}/${name}`); await page.waitForTimeout(400);
    return page;
  };
  const page = await open('map-overseas.html', { viewport: { width: 1200, height: 900 }, reducedMotion: 'reduce' });
  const towns = await page.evaluate(() => MAP.towns.map(t => [t[0], t[1], t[7] || t[1], MAP.countries[t[2]]]));
  assert.deepEqual(towns.map(t => t[0]).sort(), Object.keys(names).sort());
  const box = await page.locator('#canvas').boundingBox();
  for (const [n, [code, name, today, country]] of towns.entries()) {
    assert.deepEqual([name, today, country], [names[code].name, names[code].today, code.slice(0, 2)]);
    await page.evaluate(n => document.querySelector(`#list [data-n="${n}"]`).click(), n);
    assert.equal(await page.textContent('#town h2'), name);
    assert.equal(new URL(page.url()).hash, `#${code}`);
    assert.equal(await page.getAttribute('#views [aria-pressed=true]', 'data-c'), country);
    assert((await page.textContent('#town p')).includes(today === name ? '' : `Today: ${today}`), code);
    // the town is in view now; its own middle has to answer to a click
    const [x, y] = await page.evaluate(n => { const m = spotOf(n); return [m[0], m[1]]; }, n);
    assert(x > 0 && y > 0 && x < box.width && y < box.height, `${name} is out of view: ${x} ${y}`);
    await page.click('#close');
    await page.mouse.click(box.x + x, box.y + y);
    assert.equal(await page.textContent('#town h2'), name);
  }
  await page.evaluate(() => document.fonts.ready);
  const missing = await page.evaluate(list => {
    const c = document.createElement('canvas').getContext('2d');
    return list.filter(([text, id]) => { c.font = `100px "Towns ${id}"`; const w = c.measureText(text).width; return Math.abs(w - c.measureText('\u{1f3f4}').width) < 1 || w > 200 || w < 60; });
  }, towns.map(([code]) => [flag(code), code.slice(0, 2)]));
  assert.deepEqual(missing, []);
  for (const [word, name] of [['huambo', 'Nova Lisboa'], ['lourenco', 'Lourenço Marques'], ['maputo', 'Lourenço Marques'], ['dili', 'Díli']]) {
    await page.fill('#search', word); await page.press('#search', 'Enter');
    assert.equal(await page.textContent('#town h2'), name);
  }
  await page.click('#copy');
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), flag('TL-DILI'));
  for (const lang of ['', '-pt', '-pt-br', '-es', '-ca', '-eu']) {
    const phone = await open(`map-overseas${lang}.html`, { viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true });
    assert(await phone.evaluate(() => document.documentElement.scrollWidth === 360 && innerWidth === 360), lang);
    assert.equal(await phone.locator('#views button').count(), 8);
    assert(await phone.evaluate(() => { const b = document.getElementById('views').getBoundingClientRect(); return b.right <= 360 && b.height < 60; }), lang);
    if (lang) assert(!/Choose a|Zoom in|Copy flag|Today:|colonies|East Timor|Map of/.test(await phone.content().then(t => t.replace(/<!--[\s\S]*?-->/g, ''))), lang);
    for (const link of await phone.locator('#maps a').evaluateAll(l => l.map(a => a.getAttribute('href')))) assert.equal(link, `map${lang}.html`);
    await phone.tap('[data-c=MZ]'); await phone.waitForTimeout(100); await phone.screenshot({ path: `${out}/overseas${lang}.png` });
    await phone.context().close();
  }
  assert.deepEqual(errors, []);
  console.log(`${towns.length} towns opened and clicked, six languages: all checks passed`);
  await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1); });
