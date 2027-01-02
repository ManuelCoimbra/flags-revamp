// node tests/test_timeline.js DIR: moves the timeline of dist/map.html through the years, opens lands of the past, and pictures them in DIR.
const { chromium, devices } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const dist = path.join(__dirname, '../dist'), out = process.argv[2], types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
  }).listen(0);
  const browser = await chromium.launch(), errors = [];
  const visit = async (name, options, flat) => {
    const context = await browser.newContext({ reducedMotion: 'reduce', ...options }), page = await context.newPage(), asked = [];
    if (flat) await context.addInitScript(() => localStorage.setItem('flat map', 'yes'));
    page.on('pageerror', e => errors.push(`${name} ${e.message}`)); page.on('request', q => asked.push(q.url()));
    await page.goto(`http://localhost:${server.address().port}/map.html#past`);
    await page.waitForFunction(() => MAPS.views.past.kids.some(p => p.state), null, { timeout: 30000 });
    // The slider as a hand moves it, to the first stop from that year on
    const go = async year => {
      const shown = year < 0 ? `${-year} BC` : `${year}`;
      await page.evaluate(shown => { const w = document.getElementById('when'), y = document.getElementById('year');
        for (let lo = 0, hi = +w.max; lo <= hi;) { const mid = lo + hi >> 1; w.value = mid; w.dispatchEvent(new Event('input')); const at = s => /BC/.test(s) ? -parseInt(s) : +s, now = at(w.getAttribute('aria-valuetext')); if (now === at(shown)) return; now < at(shown) ? lo = mid + 1 : hi = mid - 1 }
        throw Error(`no stop at ${shown}`) }, shown);
      await page.waitForFunction(shown => document.getElementById('year').textContent === shown, shown, { timeout: 30000 });
      return page.evaluate(() => Object.fromEntries(MAPS.views.past.kids.filter(p => p.state).map(p => [p.name, p.code])));
    };
    const card = async code => { await page.evaluate(c => MAPS.choose(MAPS.places.get(c)), code); return page.evaluate(() => ({ text: document.getElementById('town').innerText, flag: !!document.getElementById('flag'), copy: document.querySelectorAll('#town [data-copy]').length })) };
    const picture = async what => { await page.waitForFunction(() => MAPS.state().still, null, { timeout: 30000 }); await page.screenshot({ path: path.join(out, `${name}-${what}.png`) }) };
    return { page, go, card, picture, asked };
  };

  await Promise.all([(async () => {
    const { page, go, card, picture, asked } = await visit('wide', { viewport: { width: 1200, height: 900 } }, true);
    assert(!asked.some(u => u.includes('history-old')), 'the years before 1640 came before they were asked for');
    let lands = await go(1900);
    const sudan = Object.keys(lands).find(n => /Sudan/.test(n)); assert(sudan, 'Sudan');
    let seen = await card(lands[sudan]); assert(seen.flag && !seen.copy && /Egyptian flag/.test(seen.text), JSON.stringify(seen)); await picture('sudan');
    assert(Object.keys(lands).some(n => /Khedivate/.test(n)), 'the Khedivate');
    lands = await go(1937); seen = await card(lands[Object.keys(lands).find(n => /^German/.test(n))]); assert(seen.flag && !seen.copy, `Germany 1937 ${JSON.stringify(seen)}`);
    lands = await go(1950); assert(!Object.keys(lands).some(n => /Khedivate/.test(n)));
    for (const [year, land] of [[1300, 'Kingdom of Portugal'], [1300, 'Crown of Castile'], [1400, 'Kingdom of France']]) { lands = await go(year); assert(lands[land], `${land} in ${year}`); assert((await card(lands[land])).flag, `the flag of ${land} in ${year}`) }
    await picture('1400');
    assert(!Object.keys(lands).some(n => /\d{3,4}\s*[-–]/.test(n)), `years in names: ${Object.keys(lands).filter(n => /\d{3,4}\s*[-–]/.test(n))}`);
    lands = await go(-500); assert(Object.keys(lands).length > 3); await picture('500bc');
    await go(-3000); await go(2026); await page.context().close();
  })(), (async () => {
    const { page, go, card, picture } = await visit('phone', devices['Galaxy S9+']);
    let lands = await go(1900); await picture('1900'); await card(lands[Object.keys(lands).find(n => /Sudan/.test(n))]); await picture('sudan');
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'wider than the phone');
    await go(1640); await picture('1640'); await page.context().close();
  })()]);
  assert.deepEqual(errors, []); await browser.close(); server.close(); console.log('the timeline works');
})().catch(e => { console.error(e); process.exit(1) });
