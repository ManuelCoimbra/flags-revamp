// node tests/test_play.js DIR: plays every game of play.html, on a phone and a computer, and pictures the covered flags in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
const GAMES = ['flag', 'find', 'shape', 'capital', 'map', 'people', 'region'];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml' };
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }).end(fs.readFileSync(f));
  }).listen(0);
  const browser = await chromium.launch(), base = `http://localhost:${server.address().port}/`, daily = [];
  await Promise.all([[360, 'light'], [1280, 'dark']].map(async ([width, colorScheme]) => {
    const page = await browser.newPage({ viewport: { width, height: 760 }, colorScheme, hasTouch: width < 400 }), errors = [];
    page.on('pageerror', e => errors.push(e.message)); page.on('response', r => r.status() > 399 && !r.url().endsWith('.ico') && errors.push(r.url()));
    await page.goto(base + 'play.html');
    // The questions, drawn many times: one right answer, no equal flags beside each other, and only from the part of the world that was chosen
    await page.evaluate(() => GAMES.borders());
    for (const where of ['001', '150', '002', '142', '019', '009']) for (const all of [false, true]) {
      await page.click(`[data-w="${where}"]`); await page.locator('#all').setChecked(all);
      for (const kind of GAMES) {
        const wrong = await page.evaluate(async ([kind, where]) => {
          const same = (a, b) => a === b || PLAY.same.some(s => s.includes(a) && s.includes(b)), bad = [];
          for (let round = 0; round < 3; round++) {
            await GAMES.start(kind); const g = GAMES.state();
            if (!g) { if (kind !== 'map' || where !== '009' || !document.getElementById('note').textContent) bad.push('did not start'); break }  // Oceania has too few countries that a finger can tap, and the page says so
            if (new Set(g.questions.map(q => q.about)).size !== g.questions.length) bad.push('asked twice');
            for (const q of g.questions) {
              const a = q.answers || [];
              if (where !== '001' && !PLAY.countries[q.about.slice(0, 2)].in.includes(where)) bad.push(`${q.about} elsewhere`);
              if (kind === 'map' ? !GAMES.mapOf(q.part).fit.has(q.code) : a.length !== (kind === 'people' ? 2 : 4) || !a.includes(q.code)) bad.push(JSON.stringify(q));
              if (kind === 'people' ? PLAY.countries[q.code].people !== Math.max(...a.map(c => PLAY.countries[c].people)) : a.some((x, i) => a.some((y, j) => i < j && same(x, y)))) bad.push(JSON.stringify(q));
            }
            document.getElementById('leave').click();
          }
          return bad;
        }, [kind, where]);
        assert.deepEqual(wrong, [], `${kind} ${where} ${all}`);
      }
    }
    // Each game with clicks: the first answer wrong, the others right
    await page.click('[data-w="001"]');
    for (const kind of [...GAMES, 'daily']) {
      await page.click(`[data-g=${kind}]`); await page.waitForFunction(() => GAMES.state());
      if (kind === 'daily') daily.push(await page.evaluate(() => JSON.stringify(GAMES.state().questions)));
      for (let n = 0; n < 10; n++) {
        const want = await page.evaluate(n => { const q = GAMES.state().questions[GAMES.state().at]; return n ? q.code : q.answers ? q.answers.find(c => c !== q.code) : [...GAMES.mapOf(q.part).fit].find(c => c !== q.code) }, n);
        const button = page.locator(`#answers button[data-a="${want}"]`);
        if (await button.count()) await button.click(); else await page.evaluate(c => GAMES.answer(c), want);
        assert.equal(await page.locator('#answers .yes').count(), 1); assert.equal(await page.locator('#answers .no').count(), n ? 0 : 1);
        // No flag is wider than its button, and Next can be seen
        assert(await page.evaluate(() => [...document.querySelectorAll('#answers i')].every(i => i.getBoundingClientRect().width <= i.parentNode.getBoundingClientRect().width)), kind);
        assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
        const next = await page.locator('#next').boundingBox(); assert(next.y > 0 && next.y + next.height <= 760, `${kind}: Next at ${next.y}`);
        await page.click('#next');
      }
      assert.equal(await page.locator('#end .sum').textContent(), '9/10'); assert.equal(await page.locator('#missed li').count(), 1);
      await page.click('#back');
      assert((await page.locator(`[data-g=${kind}] small`).textContent()).includes('9'));
    }
    // Written names are covered until the answer
    await page.evaluate(() => {
      const list = Object.keys(PLAY.cover), box = document.createElement('div'); box.id = 'sheet'; box.className = 'sheet';
      box.innerHTML = '<style>.sheet{display:flex;flex-wrap:wrap;gap:8px;font-size:90px;line-height:1.1;padding:8px}.sheet i{position:relative}</style>' + list.map(c => GAMES.flag(c, '', true)).join(''); document.querySelector('main').append(box); GAMES.dress(box);
    });
    await page.waitForFunction(() => !document.querySelector('#sheet .wait'));
    assert(await page.evaluate(() => [...document.querySelectorAll('#sheet i')].every(i => { const a = i.getBoundingClientRect(); return i.querySelector('s') && [...i.querySelectorAll('s')].every(s => { const b = s.getBoundingClientRect(); return b.left >= a.left && b.right <= a.right + 1 && b.top >= a.top && b.bottom <= a.bottom }) })));
    await page.locator('#sheet').screenshot({ path: `${out}/covered-${width}.png` });
    await page.goto(base + 'play.html'); await page.click('[data-w="001"]'); await page.click('[data-g=region]'); await page.waitForFunction(() => GAMES.state());
    await page.evaluate(() => { const q = GAMES.state().questions[0]; GAMES.answer(q.code) }); await page.waitForTimeout(600);
    assert(await page.evaluate(() => [...document.querySelectorAll('#play s')].every(s => getComputedStyle(s).opacity === '0')));
    // The keys: 1 to 4 answer, Escape ends
    await page.click('#next'); await page.keyboard.press('2'); assert.equal(await page.evaluate(() => GAMES.state().results.length), 2);
    await page.keyboard.press('Escape'); assert(await page.locator('#games').isVisible());
    assert.deepEqual(errors, []);
  }));
  assert.equal(daily[0], daily[1]);  // the same for everyone
  await browser.close(); server.close(); console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
