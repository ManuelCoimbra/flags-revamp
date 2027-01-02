// node tests/test_map.js DIR [N/M]: opens every place of dist/map.html, clicks each one on the map, tries each language and pictures them in DIR.
// With N/M only the Nth of M parts of the places, so that parts can run beside each other; the other checks are in part 1.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2], [part, parts] = (process.argv[3] || '1/1').split('/').map(Number);
assert(part >= 1 && part <= parts, 'part');
const read = f => JSON.parse(fs.readFileSync(path.join(__dirname, '..', f)));
const flag = code => code.length === 2 ? [...code].map(c => String.fromCodePoint(0x1F1A5 + c.charCodeAt())).join('') : '\u{1f3f4}' + [...code.replace('-', '').toLowerCase()].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join('') + '\u{e007f}';
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
  }).listen(0);
  const browser = await chromium.launch(), errors = [];
  const open = async (name, { globe, ...options }) => {
    const context = await browser.newContext({ permissions: ['clipboard-read', 'clipboard-write'], ...options }), page = await context.newPage();
    if (!globe) await context.addInitScript(() => localStorage.setItem('flat map', 'yes'));
    page.on('pageerror', e => errors.push(`${name} ${e.message}`)); page.on('console', m => m.type() === 'error' && errors.push(`${name} ${m.text()}`));
    await page.goto(`http://localhost:${server.address().port}/${name}`); await page.waitForFunction(() => MAPS.state().shown.length);
    return page;
  };
  const wide = { viewport: { width: 1200, height: 900 }, reducedMotion: 'reduce' };
  const page = await open('map.html', wide);
  const all = await page.evaluate(() => [...MAPS.places.values()].map(p => [p.code, p.name, p.kids.length]));
  const towns = { ...Object.fromEntries(Object.entries(read('towns.json')).filter(([c]) => c.length === 7)), ...Object.fromEntries(Object.entries(read('overseas.json')).filter(([, t]) => t.kind !== 'territory')) };
  assert.deepEqual(all.map(p => p[0]).filter(c => c.length > 6 && c[2] === '-').sort(), Object.keys(towns).sort());
  for (const [code, name] of all) if (towns[code] && !code.startsWith('PT')) assert.equal(name, towns[code].name);

  // Every place, a few pages at a time: choose it, then a click on its middle has to find it, unless something smaller lies there
  const share = async codes => {
    const p = await open('map.html', wide);
    const wrong = await p.evaluate(async codes => {
      const { places, choose, spot, state, hit } = MAPS, wrong = [], box = document.getElementById('canvas').getBoundingClientRect(), frame = () => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
      await new Promise(done => { const s = document.createElement('script'); s.src = 'atlas/parishes.js'; s.onload = done; document.head.append(s) });
      for (const code of codes) {
        const place = places.get(code);
        await choose(place); await frame(); await frame();
        const s = state(), title = document.querySelector('#town h2').textContent;
        if (!title.includes(place.name)) wrong.push([code, 'title', title]);
        if (location.hash !== `#${code}`) wrong.push([code, 'address', location.hash]);
        if (place.kids.length) { if (s.open !== code) wrong.push([code, 'not open', s.open]); if (!place.kids.every(k => s.shown.includes(k.code) || places.get(code).code === 'US' || place.kids.length > 5)) wrong.push([code, 'parts out of view']); continue }
        const [x, y] = spot(place);
        if (!(x > 0 && y > 0 && x < box.width && y < box.height)) { wrong.push([code, 'out of view', x, y]); continue }
        const found = hit(x, y);
        if (found !== place) wrong.push([code, 'click finds', found?.code]);
      }
      return wrong;
    }, codes);
    await p.context().close();
    return wrong;
  };
  // Of the parishes of Portugal one in four, in turn; their names come with a file of their own
  const parishes = await page.evaluate(async () => { await new Promise(done => { const s = document.createElement('script'); s.src = 'atlas/parishes.js'; s.onload = done; document.head.append(s) }); return [...MAPS.places.keys()].filter(c => /^PT-\d{4}\w\w$/.test(c)) });
  assert.equal(parishes.length, 3259); for (const c of Object.keys(read('parishes.json'))) assert(parishes.includes(c), c);
  // And of the municipalities of the Catalan and Basque lands
  const near = await page.evaluate(() => [...MAPS.places.keys()].filter(c => /^X[LB]\.\d{5}$/.test(c)));
  assert.equal(near.length, 2534);
  const codes = [...all.map(p => p[0]), ...[...parishes, ...near].filter((c, i) => i % 4 === 1)].filter((c, i) => i % parts === part - 1), pages = parts > 1 ? 2 : 4;
  const every = Promise.all(Array.from({ length: pages }, (_, n) => share(codes.filter((c, i) => i % pages === n)))).then(wrong => wrong.flat(), error => [String(error)]);  // goes on during the other checks
  const done = async what => {
    assert.deepEqual(await every, []);
    assert.deepEqual(errors, []);
    console.log(`${codes.length} of ${all.length} places opened and found by click${what}: all checks passed`);
    await browser.close(); server.close();
  };
  if (part === Math.min(2, parts)) {  // the globe: every country is where it says, a finger turns it, a tap opens
    const ball = await open('map.html', { ...wide, viewport: { width: 412, height: 860 }, hasTouch: true, globe: true });
    await ball.waitForFunction(() => MAPS.state().still && MAPS.state().globe);
    assert.deepEqual(await ball.evaluate(async () => {
      const frame = () => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done))), wrong = [];
      for (const p of MAPS.views['001'].kids) { if (!p.world) { wrong.push(p.code); continue } MAPS.roll(p.world.mid, 3); await frame(); const [x, y] = MAPS.spot(p), found = MAPS.hit(x, y); if (found !== p && !(found && Math.hypot(...MAPS.spot(found).slice(0, 2).map((v, i) => v - [x, y][i])) < 12)) wrong.push([p.code, found?.code]) }
      MAPS.roll([8, 24], 1); await frame(); return wrong;
    }), []);
    const lon = () => ball.evaluate(() => MAPS.state().globe[0]), was = await lon();
    await ball.mouse.move(150, 450); await ball.mouse.down(); await ball.mouse.move(250, 450, { steps: 5 }); await ball.mouse.up(); await ball.waitForFunction(() => MAPS.state().still);
    assert((await lon()) < was - 20, 'the globe turns');
    await ball.evaluate(() => MAPS.roll(MAPS.places.get('BR').world.mid, 1)); await ball.waitForTimeout(100);
    const [x, y] = await ball.evaluate(() => MAPS.spot(MAPS.places.get('BR'))), b = await ball.locator('#canvas').boundingBox();
    await ball.touchscreen.tap(b.x + x, b.y + y); await ball.waitForFunction(() => MAPS.state().open === 'BR');
    await ball.click('#path [data-open="001"]'); await ball.waitForFunction(() => MAPS.state().globe);
    // everything on the globe: it stays a globe, and the states are in their places
    await ball.click('#all'); await ball.evaluate(() => MAPS.roll([-42, -12], 3));
    await ball.waitForFunction(() => { const [x, y] = MAPS.spot({ world: { mid: [-42, -12] } }); return MAPS.state().still && MAPS.hit(x, y)?.code === 'BR-BA' }, null, { timeout: 60000, polling: 300 });
    assert(await ball.evaluate(() => MAPS.state().all && !!MAPS.state().globe), 'everything on the globe');
    await ball.click('#all');
    await ball.click('#form [data-z=flat]'); assert.equal(await ball.evaluate(() => MAPS.state().globe), false);
    await ball.reload(); await ball.waitForFunction(() => globalThis.MAPS?.state().shown.length); assert.equal(await ball.evaluate(() => MAPS.state().globe), false);
    // where one is, on a phone: no words over each other
    await ball.evaluate(() => MAPS.choose(MAPS.places.get('MZ~'))); await ball.waitForTimeout(300);
    assert(await ball.evaluate(() => [...document.querySelectorAll('#path > *')].every((e, i, all) => !i || e.getBoundingClientRect().left >= all[i - 1].getBoundingClientRect().right - 1)), 'path');
    await ball.context().close();
  }
  if (part > 1) return done('');

  // The map is drawn while the file of the chosen town is still on the way
  const slow = await open('map.html', wide);
  await slow.route('**/atlas/AO-past.js', async r => { await new Promise(done => setTimeout(done, 700)); await r.continue() });
  await slow.evaluate(async () => { const c = MAPS.choose(MAPS.places.get('AO-NLIS')); document.getElementById('canvas').dispatchEvent(new WheelEvent('wheel', { deltaY: -100, clientX: 300, clientY: 300, bubbles: true, cancelable: true })); await c });
  assert.equal(await slow.evaluate(() => MAPS.state().chosen), 'AO-NLIS');
  await slow.context().close();

  // Old and new are never mixed: a former colony of today has no colonial town, and the colonial map no flag of today
  const { now, old, mixed } = await page.evaluate(() => {
    const all = [...MAPS.places.values()], past = MAPS.views.past.kids.filter(p => p.now);  // Portugal and Brazil are there for the timeline alone
    return { now: past.map(p => [p.now.code, p.now.kids.filter(q => q.part?.cloth || p.kids.includes(q) || q.up !== p.now.code).length]), old: past.map(p => p.kids.length).reduce((a, b) => a + b), mixed: all.filter(p => p.up.endsWith('~') && !(p.code.length > 6)).map(p => p.code).concat(MAPS.views['001'].kids.filter(p => p.now).map(p => p.code)) };
  });
  assert.deepEqual(now, ['AO', 'CV', 'GW', 'IN', 'MO', 'MZ', 'ST', 'TL'].map(c => [c, 0]).sort()); assert.equal(old, 144); assert.deepEqual(mixed, []);
  await page.evaluate(() => MAPS.choose(MAPS.places.get('AO'))); assert.equal(await page.locator('.more').count(), 0);
  await page.click('#town [data-open="AO~"]'); await page.waitForTimeout(200); assert.equal(await page.evaluate(() => MAPS.state().open), 'AO~');
  await page.evaluate(() => MAPS.choose(MAPS.places.get('AO~'))); await page.click('#town [data-open="AO"]'); await page.waitForTimeout(200); assert.notEqual(await page.evaluate(() => MAPS.state().open), 'AO~');

  // Everything of Portugal at once: each municipality is there with its arms
  await page.evaluate(() => MAPS.choose(MAPS.places.get('PT')));
  await page.click('#all'); await page.waitForTimeout(300);
  assert.equal(await page.evaluate(() => MAPS.state().shown.filter(c => /^PT-\d{4}$/.test(c)).length), 308);
  await page.screenshot({ path: `${out}/portugal.png` });
  await page.click('#all');
  // Real clicks: from the world into a country, a region, a town, and back
  await page.click('#path [data-open="001"]'); await page.waitForTimeout(200);
  const canvas = await page.locator('#canvas').boundingBox();
  const click = async code => { const [x, y] = await page.evaluate(c => MAPS.spot(MAPS.places.get(c)), code); await page.mouse.click(canvas.x + x, canvas.y + y); await page.waitForTimeout(400); };
  await click('BR'); assert.equal(await page.evaluate(() => MAPS.state().open), 'BR');
  await click('BR-BA'); assert.equal(await page.textContent('#town h2'), 'Bahia');
  await page.click('[data-copy="BR-BA"]'); assert.equal(await page.evaluate(() => navigator.clipboard.readText()), flag('BR-BA'));
  // On a phone, from the whole world with everything shown: a tap goes straight to a part
  const hand = await open('map.html', { viewport: { width: 412, height: 860 }, hasTouch: true, isMobile: true, reducedMotion: 'reduce' });
  await hand.tap('#all'); await hand.waitForFunction(() => MAPS.state().shown.includes('US-TX') && MAPS.state().shown.includes('DE-BY') && MAPS.state().shown.includes('ES-AN'));
  await hand.waitForTimeout(500);
  for (const code of ['US-TX', 'BR-BA', 'DE-BY', 'CA-QC', 'ES-AN', 'IT-88']) {
    const place = await hand.locator('#canvas').boundingBox(), before = await hand.evaluate(() => MAPS.state().at.k), [x, y] = await hand.evaluate(c => MAPS.spot(MAPS.places.get(c)), code);
    await hand.touchscreen.tap(place.x + x, place.y + y); await hand.waitForTimeout(300);
    const s = await hand.evaluate(() => MAPS.state());
    assert.equal(s.chosen, code); assert(s.at.k > 5 * before, code);
    await hand.tap('#zoom [data-z="all"]'); await hand.waitForTimeout(200); await hand.tap('#close'); await hand.waitForTimeout(200);
    await hand.tap('#zoom [data-z="all"]'); await hand.waitForTimeout(200);
  }
  await hand.context().close();

  await page.click('#path [data-open="001"]'); await page.waitForTimeout(200);
  await page.click('#views [data-menu="continents"]'); await page.click('#menu [data-open="150"]'); await page.waitForTimeout(200);
  await click('DE'); assert.deepEqual(await page.locator('#path button').allTextContents(), ['World', 'Europe']);
  for (const [word, name] of [['nova lisboa', 'Nova Lisboa'], ['huambo', 'Huambo'], ['angola', 'Angola'], ['lourenco', 'Lourenço Marques'], ['dili', 'Dili'], ['setubal', 'District of Setúbal'], ['bavaria', 'Bavaria'], ['texas', 'Texas'], ['france', 'France'], ['yorkshire', 'Yorkshire']]) {
    await page.fill('#search', word); await page.press('#search', 'Enter'); await page.waitForTimeout(250);
    assert.equal(await page.textContent('#town h2'), name);
  }
  // Each flag is in its font: of the towns, and of the eight territories
  await page.evaluate(() => MAPS.choose(MAPS.places.get('MO~'))); await page.click('.more summary');
  assert.equal(await page.locator('.more figure').count(), 3);
  const missing = await page.evaluate(async list => {
    const c = document.createElement('canvas').getContext('2d'), bad = [];
    for (const id of new Set(list.map(l => l[1]))) { const f = new FontFace(`Test ${id}`, `url(towns/${id}.woff2)`); document.fonts.add(f); await f.load() }
    for (const [text, id] of list) { c.font = `100px "Test ${id}"`; const w = c.measureText(text).width; if (Math.abs(w - c.measureText('\u{1f3f4}').width) < 1 || w > 200 || w < 60) bad.push(text) }
    return bad;
  }, [...Object.keys(towns), ...Object.keys(read('overseas.json')).filter(c => !towns[c])].map(c => [flag(c), c.startsWith('PT') ? c.slice(0, 5) : c.slice(0, 2)]));
  assert.deepEqual(missing, []);

  await Promise.all(['', '-pt', '-pt-br', '-es', '-ca', '-eu'].map(async lang => {
    const phone = await open(`map${lang}.html`, { viewport: { width: 360, height: 740 }, hasTouch: true, isMobile: true, reducedMotion: 'reduce' });
    const fits = () => phone.evaluate(() => document.documentElement.scrollWidth === 360 && innerWidth === 360 && [...document.querySelectorAll('.bar:not([hidden])')].every(b => { const r = b.getBoundingClientRect(); return r.left >= 0 && r.right <= 360 && r.height > 0 }));
    assert(await fits(), lang);
    await phone.screenshot({ path: `${out}/world${lang}.png` });
    await phone.tap('#views [data-menu="continents"]'); await phone.tap('#menu [data-open="150"]'); await phone.waitForTimeout(150); await phone.screenshot({ path: `${out}/europe${lang}.png` });
    await phone.evaluate(() => MAPS.choose(MAPS.places.get('AO-NLIS'))); await phone.waitForTimeout(400);
    assert(await fits(), lang); await phone.screenshot({ path: `${out}/town${lang}.png` });
    if (lang) assert(!/Tap a place|Zoom in|Copy flag|Today:|Show all|Borders,|Disputed|colonies have/.test(await phone.content().then(t => t.replace(/<!--[\s\S]*?-->/g, ''))), lang);
    await phone.context().close();
  }));
  await done(', six languages');
})().catch(e => { console.error(e); process.exit(1); });
