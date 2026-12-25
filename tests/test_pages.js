// node tests/test_pages.js DIR: opens the website, the test page and the Portuguese pages in a browser, and pictures them in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
  const server = http.createServer((q, r) => {
    const f = path.join(dist, path.normalize(decodeURI(q.url.split('?')[0])));
    if (!fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }).end(fs.readFileSync(f));
  }).listen(0);
  // Only our fonts are installed, whatever this computer has
  const fonts = fs.mkdtempSync(path.join(require('os').tmpdir(), 'fonts-'));
  for (const f of ['', '-Bold', '-Italic', '-BoldItalic']) fs.symlinkSync(`${dist}/FlagsRevamp${f}.ttf`, `${fonts}/FlagsRevamp${f}.ttf`);
  fs.writeFileSync(`${fonts}/fonts.conf`, `<?xml version="1.0"?><fontconfig><dir>${fonts}</dir><cachedir>${fonts}/cache</cachedir></fontconfig>`);
  fs.writeFileSync(`${fonts}/none.conf`, '<?xml version="1.0"?><fontconfig><dir>/nowhere</dir></fontconfig>');
  const bare = await chromium.launch({ env: { ...process.env, FONTCONFIG_FILE: `${fonts}/none.conf` } });
  const browser = await chromium.launch({ env: { ...process.env, FONTCONFIG_FILE: `${fonts}/fonts.conf` } }), base = `http://localhost:${server.address().port}/`;
  await Promise.all([[390, 'light', 'phone'], [1280, 'dark', 'wide']].map(async ([width, colorScheme, name]) => {
    const page = await browser.newPage({ viewport: { width, height: 850 }, colorScheme }), errors = [];
    page.on('pageerror', e => errors.push(e.message)); page.on('response', r => r.status() > 399 && !r.url().endsWith('.ico') && errors.push(r.url()));
    for (const pt of [false, true]) {
    await page.goto(base + (pt ? 'pt.html' : 'index.html'));
    assert.equal(await page.evaluate(() => document.documentElement.lang), pt ? 'pt' : 'en');
    for (const link of await page.locator('a').evaluateAll(l => l.map(a => a.getAttribute('href'))))
      if (!link.startsWith('#')) assert(fs.existsSync(path.join(dist, link)), link);
    await page.click('#styles button >> nth=3');
    assert.equal(await page.evaluate(() => getComputedStyle(document.getElementById('type')).fontStyle), 'italic');
    await page.click('#styles button'); await page.click(`#tones [title=${pt ? 'Escuro' : 'Dark'}]`);
    assert((await page.locator('#people').textContent()).startsWith('👋🏿'));
    // Scroll through, so that everything is drawn
    for (let y = 0; y < await page.evaluate(() => document.body.scrollHeight); y += 700) { await page.evaluate(y => scrollTo(0, y), y); await page.waitForTimeout(120); }
    await page.evaluate(() => document.fonts.ready); await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(300);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.addStyleTag({ content: '.wall span{content-visibility:visible!important}' }); await page.waitForTimeout(1500);
    await page.screenshot({ path: `${out}/site-${name}${pt ? '-pt' : ''}.png`, fullPage: true });
    await page.goto(base + (pt ? 'test-pt.html' : 'test.html')); await page.waitForSelector('html[data-done]', { timeout: 60000 });
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.screenshot({ path: `${out}/test-${name}${pt ? '-pt' : ''}.png`, fullPage: true });
    console.log(await page.locator('#sum').textContent()); console.log(await page.locator('#report').inputValue());
    assert.equal(await page.locator('html').getAttribute('data-done'), '0');
    assert((await page.locator('#report').inputValue()).includes('Installed: 12 of 12'));
    }
    // The Portuguese picker finds and names things in Portuguese
    await page.goto(base + 'picker-pt.html');
    await page.fill('#search', 'sao paulo');
    assert.equal(await page.locator('#list button').first().textContent(), '🏴󠁢󠁲󠁳󠁰󠁿São Paulo');
    await page.fill('#search', 'germany');
    assert.equal(await page.locator('#list button').first().textContent(), '🇩🇪Alemanha');
    await page.fill('#search', ''); await page.click('#tabs button:has-text("Regiões")');
    const homes = await page.locator('#list h2').allTextContents();
    assert(homes.includes('Brasil') && homes.includes('Itália') && !homes.includes('Brazil'), homes.join());
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.screenshot({ path: `${out}/picker-${name}-pt.png` });
    // Without the font, it says so
    if (name === 'phone') {
      const other = await bare.newPage(); await other.route('**/*.woff2', r => r.abort()); await other.goto(base + 'test.html'); await other.waitForSelector('html[data-done]', { timeout: 60000 });
      console.log('without the fonts:', await other.locator('#sum').textContent());
      assert.equal(await other.locator('html').getAttribute('data-done'), '12');
    }
    assert.deepEqual(errors, []);
  }));
  await browser.close(); await bare.close(); server.close(); fs.rmSync(fonts, { recursive: true }); console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
