// node tests/test_speed.js [REPORT.json]: opens every page as an older phone on 4G does (a processor six times slower, 9 Mbit/s, files packed as GitHub Pages sends them),
// turns the globe, opens Portugal and plays. It stops when a page needs more than its budget. Run it alone: other work on the computer makes it slower.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib'), assert = require('assert');
const dist = path.join(__dirname, '../dist');
// KB fetched, ms until the largest thing is drawn, ms the page does not answer while it opens, MB of memory. Files are always the same size, so that budget is tight; times are loose, since computers differ.
const BUDGET = {
  index: [700, 3000, 800, 30], map: [1900, 3000, 3500, 40], play: [450, 3000, 600, 30], picker: [1800, 3000, 800, 30], test: [9000, 3000, 1500, 30],  // the test page shows every kind of sign, so it needs most of the font
  'whole globe painted, ms': 25000, 'globe turned, ms a frame': 200, 'map moved, ms a frame': 120, 'Portugal opened, ms': 7000, 'next question, ms': 250, 'answer shown, ms': 250, 'search typed, ms': 600,
};
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.json': 'application/json' };
const packed = new Map(), rows = [], over = [];
const server = http.createServer((q, r) => {
  const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0]))), type = types[path.extname(f)] || 'application/octet-stream';
  if (!fs.existsSync(f)) return r.writeHead(404).end();
  if (!packed.has(f)) { const body = fs.readFileSync(f); packed.set(f, /text|svg|json/.test(type) ? zlib.gzipSync(body) : body) }
  r.writeHead(200, { 'content-type': type, 'cache-control': 'max-age=600', ...(/text|svg|json/.test(type) && { 'content-encoding': 'gzip' }) }).end(packed.get(f));
}).listen(0);
const check = (name, value, limit, unit) => { rows.push({ name, value, limit, unit }); if (value > limit) over.push(`${name}: ${value} ${unit}, and ${limit} are allowed`) };
const middle = list => list.sort((a, b) => a - b)[list.length >> 1];
(async () => {
  const browser = await chromium.launch(), base = `http://localhost:${server.address().port}/`;
  const phone = async name => {
    const context = await browser.newContext({ viewport: { width: 393, height: 851 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const page = await context.newPage(), cdp = await context.newCDPSession(page); let bytes = 0;
    await cdp.send('Network.enable'); await cdp.send('Performance.enable'); cdp.on('Network.loadingFinished', e => bytes += e.encodedDataLength);
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 9e6 / 8, uploadThroughput: 3e6 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 6 });
    await page.addInitScript(() => {
      globalThis.SPEED = { largest: 0, blocked: 0, moved: 0 };
      new PerformanceObserver(l => l.getEntries().forEach(e => SPEED.largest = e.startTime)).observe({ type: 'largest-contentful-paint', buffered: true });
      new PerformanceObserver(l => l.getEntries().forEach(e => SPEED.blocked += Math.max(0, e.duration - 50))).observe({ type: 'longtask', buffered: true });
      new PerformanceObserver(l => l.getEntries().forEach(e => SPEED.moved += e.hadRecentInput ? 0 : e.value)).observe({ type: 'layout-shift', buffered: true });
    });
    await page.goto(base + name + '.html', { waitUntil: 'networkidle' }); await page.waitForTimeout(500);
    return { page, context, cdp, bytes: () => bytes };
  };
  // ms from an action until its picture is on the screen
  const after = (page, act) => page.evaluate(act => new Promise(async done => { const t = performance.now(); await eval(`(${act})`)(); requestAnimationFrame(() => setTimeout(() => done(performance.now() - t))) }), String(act));
  for (const name of ['index', 'map', 'play', 'picker', 'test']) {
    const runs = [];
    for (let n = 0; n < 3; n++) {
      const { page, context, cdp, bytes } = await phone(name), s = await page.evaluate(() => SPEED);
      const heap = (await cdp.send('Performance.getMetrics')).metrics.find(m => m.name === 'JSHeapUsedSize').value;
      runs.push([bytes() / 1000, s.largest, s.blocked, heap / 1e6, s.moved]);
      if (n === 2 && name === 'map') {
        const whole = await page.evaluate(async () => { while (!MAPS.state().still && performance.now() < 40000) await new Promise(d => setTimeout(d, 50)); return performance.now() });
        check('whole globe painted, ms', Math.round(whole), BUDGET['whole globe painted, ms'], 'ms');
        // Only the page's own work is counted: the drawing of the globe is the graphics chip's, which computers for tests do not have
        const busy = async () => (await cdp.send('Performance.getMetrics')).metrics.find(m => m.name === 'TaskDuration').value * 1000;
        const frames = async dx => {
          const from = await busy();
          await page.evaluate(dx => new Promise(done => {
            const c = document.getElementById('canvas'), r = c.getBoundingClientRect(); let x = r.width / 2, n = 0;
            const send = (type, x) => c.dispatchEvent(new PointerEvent(type, { pointerId: 1, isPrimary: true, pointerType: 'touch', bubbles: true, clientX: r.left + x, clientY: r.top + r.height / 2, button: 0, buttons: 1 }));
            send('pointerdown', x); const step = () => { x += dx; send('pointermove', x); if (++n < 40) requestAnimationFrame(step); else { send('pointerup', x); done() } }; requestAnimationFrame(step);
          }), dx);
          return (await busy() - from) / 40;
        };
        const before = await page.evaluate(() => JSON.stringify(MAPS.state()));
        check('globe turned, ms a frame', Math.round(await frames(3)), BUDGET['globe turned, ms a frame'], 'ms');
        const turned = before !== await page.evaluate(() => JSON.stringify(MAPS.state())); assert(turned);
        check('Portugal opened, ms', Math.round(await page.evaluate(async () => { const t = performance.now(); location.hash = '#PT'; while ((MAPS.state().open !== 'PT' || !MAPS.state().still) && performance.now() - t < 20000) await new Promise(d => setTimeout(d, 20)); await new Promise(d => requestAnimationFrame(() => setTimeout(d))); return performance.now() - t })), BUDGET['Portugal opened, ms'], 'ms');
        await page.waitForLoadState('networkidle'); await page.waitForTimeout(1500);
        check('map moved, ms a frame', Math.round(await frames(2)), BUDGET['map moved, ms a frame'], 'ms');
      }
      if (n === 2 && name === 'play') {
        await page.click('[data-g=flag]'); await page.waitForFunction(() => GAMES.state()); await page.waitForTimeout(1000); const a = [], b = [];
        for (let i = 0; i < 9; i++) { a.push(await after(page, () => GAMES.answer(GAMES.state().questions[GAMES.state().at].code))); b.push(await after(page, () => document.getElementById('next').click())) }
        check('answer shown, ms', Math.round(middle(a)), BUDGET['answer shown, ms'], 'ms'); check('next question, ms', Math.round(middle(b)), BUDGET['next question, ms'], 'ms');
      }
      if (n === 2 && name === 'picker') {
        const a = []; for (const word of ['p', 'po', 'por', 'port', 'heart', 'japan', 'a'])
          a.push(await page.evaluate(word => new Promise(done => { const t = performance.now(), i = document.querySelector('#search'); i.value = word; i.dispatchEvent(new Event('input', { bubbles: true })); requestAnimationFrame(() => setTimeout(() => done(performance.now() - t))) }), word));
        check('search typed, ms', Math.round(Math.max(...a)), BUDGET['search typed, ms'], 'ms');
      }
      await context.close();
    }
    const m = [0, 1, 2, 3, 4].map(i => middle(runs.map(r => r[i]))), b = BUDGET[name];
    check(name + ', fetched', Math.round(m[0]), b[0], 'KB'); check(name + ', drawn after', Math.round(m[1]), b[1], 'ms'); check(name + ', does not answer for', Math.round(m[2]), b[2], 'ms');
    check(name + ', memory', Math.round(m[3]), b[3], 'MB'); check(name + ', moves while it opens', Math.round(m[4] * 1000) / 1000, .1, '');
  }
  await browser.close(); server.close();
  for (const r of rows) console.log(`${r.value > r.limit ? 'OVER ' : 'ok   '}${r.name.padEnd(34)}${String(r.value).padStart(7)} ${r.unit || ''} (${r.limit})`);
  if (process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify(rows, null, 1));
  if (over.length) { console.error('\n' + over.join('\n')); process.exit(1) }
})().catch(e => { console.error(e); process.exit(1) });
