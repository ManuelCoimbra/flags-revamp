// node tests/test_picker.js DIR: tries dist/picker.html in a browser and pictures it in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
  let bytes = 0; const files = new Set();
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    const b = fs.readFileSync(f); bytes += b.length; files.add(path.relative(dist, f));
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'text/plain' }).end(b);
  }).listen(0);
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: 390, height: 800 }, permissions: ['clipboard-read', 'clipboard-write'] });
  const page = await context.newPage(), errors = [];
  page.on('pageerror', e => errors.push(e.message)); page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await page.goto(`http://localhost:${server.address().port}/picker.html`);
  const settle = async () => { await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(400); };
  const picture = async n => { await settle(); await page.screenshot({ path: `${out}/${n}.png` }); };
  const clip = () => page.evaluate(() => navigator.clipboard.readText());
  const first = async q => { await page.fill('#search', q); return page.evaluate(() => { const b = document.querySelector('[data-n]'); return b && ITEMS[b.dataset.n][1]; }); };
  await picture('start');
  console.log('first view', Math.round(bytes / 1024), 'KB');

  for (const [q, want] of Object.entries({ 'brazil': 'Brazil', 'BRASIL': 'Brazil', 'us-oh': 'Ohio', 'baviera': 'Bavaria', 'coração vermelho': 'red heart',
    'coracao vermelho': 'red heart', 'levantino': 'Levant (proposed, for Levantine Arabic)', 'gt': 'Guatemala', 'pirate': 'pirate flag', 'são tomé': 'São Tomé & Príncipe',
    'sao tome': 'São Tomé & Príncipe', '🔥': 'fire', '❤': 'red heart', '🇵🇹': 'Portugal', 'genebra': 'Geneva', 'fire': 'fire', 'ussr': 'Soviet Union',
    'pizza': 'pizza', 'fogo': 'fire', 'foguete': 'rocket', 'foguetão': 'rocket', 'vietnã': 'Vietnam', 'vietname': 'Vietnam', 'polônia': 'Poland', 'alemanha': 'Germany', 'suiça': 'Switzerland', 'zzzz': null, '<b>"': null })) {
    const got = await first(q);
    console.log(got === want ? 'ok ' : 'BAD', q, '→', got); if (got !== want) process.exitCode = 1;
  }
  await first('ohio'); await page.press('#search', 'Enter');
  assert.equal(await clip(), await page.evaluate(() => ITEMS.find(i => i[3] === 'US-OH')[0]));
  await picture('ohio');
  await first('heart'); await picture('heart');
  await page.click('#clear');
  for (const t of ['Countries', 'Regions', 'People', 'Symbols']) { await page.click(`[data-t=${t}]`); await picture(t); }
  // Every entry copies exactly itself
  const wrong = await page.evaluate(async () => {
    const bad = [], write = navigator.clipboard.writeText, spelled = t => t;
    let got; navigator.clipboard.writeText = async t => { got = t };
    for (const tab of new Set(ITEMS.map(i => i[2]))) {
      document.querySelector(`[data-t="${tab}"]`).click();
      for (const b of document.querySelectorAll('section:last-child [data-n], section [data-n]')) {
        b.click(); await 0; if (got !== b.querySelector('i').textContent || got !== spelled(ITEMS[b.dataset.n][0])) bad.push(ITEMS[b.dataset.n]);
      }
    }
    delete navigator.clipboard.writeText; return bad;
  });
  assert.deepEqual(wrong, []);
  // With a skin tone, what is copied is in Unicode's list
  const listed = new Set(fs.readFileSync(path.join(__dirname, '../source/emoji/emoji-test.txt'), 'utf8').split('\n')
    .filter(l => /; (fully-qualified|component)/.test(l)).map(l => String.fromCodePoint(...l.split(';')[0].trim().split(' ').map(x => parseInt(x, 16)))));
  await page.click('#tone'); await page.click('#tones [aria-label=medium]'); await page.click('[data-t=People]'); await picture('tones');
  const toned = await page.evaluate(() => [...document.querySelectorAll('section:last-child [data-n]')].map(b => b.dataset.text));
  assert.deepEqual(toned.filter(t => !listed.has(t)), []);
  console.log(toned.filter(t => t.includes('🏽')).length, 'of', toned.length, 'people in the tone');
  await page.click('section:last-child [data-n]'); assert.equal(await clip(), '👋🏽');
  await page.reload(); assert.equal(await page.locator('#tone').textContent(), '✋🏽'); await settle();
  assert.equal(await page.locator('[data-n]').first().getAttribute('data-text'), '👋🏽');
  await page.click('#tone'); await picture('choose'); await page.click('#tones [aria-label=yellow]');
  // Every entry is one glyph: as wide as a flag or an emoji, not as its parts
  const parts = await page.evaluate(async () => {
    const c = document.createElement('canvas').getContext('2d'); c.font = '100px "Flags Revamp"';
    const texts = ITEMS.map(i => i[0]); await document.fonts.load(c.font, texts.join(''));
    return ITEMS.filter(i => c.measureText(i[0]).width > 240 || c.measureText(i[0]).width < 60).map(i => [i[1], Math.round(c.measureText(i[0]).width)]);
  });
  console.log('odd widths', parts); if (parts.length) process.exitCode = 1;
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 390);
  await page.reload(); assert.equal(await page.locator('#forget').count(), 1);
  await page.click('#forget'); assert.equal(await page.locator('#forget').count(), 0);
  await page.setViewportSize({ width: 1200, height: 800 }); await page.emulateMedia({ colorScheme: 'dark' }); await page.click('[data-t=Countries]');
  await picture('dark');
  assert.deepEqual(errors, []);
  await browser.close(); server.close();
  console.log([...files].sort().join(' '));
  console.log(process.exitCode ? 'failed' : 'ok');
})().catch(e => { console.error(e); process.exit(1); });
