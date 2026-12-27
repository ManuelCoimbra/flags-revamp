// node tests/test_pages.js DIR [LANGUAGE...]: opens the website, the test page and the picker in each language, or in some, and pictures them in DIR.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const assert = require('assert'), dist = path.join(__dirname, '../dist'), out = process.argv[2];
// What the picker finds first in each language, and the names of two countries among its regions
const FIND = {
  'en': { 'sao paulo': 'São Paulo', 'germany': 'Germany', 'homes': ['Brazil', 'Italy'] },
  'pt': { 'sao paulo': 'São Paulo', 'germany': 'Alemanha', 'vietname': 'Vietname', 'vietnã': 'Vietname', 'homes': ['Brasil', 'Itália'] },
  'pt-BR': { 'germany': 'Alemanha', 'vietna': 'Vietnã', 'vietname': 'Vietnã', 'homes': ['Brasil', 'Itália'] },
  'es': { 'germany': 'Alemania', 'alemania': 'Alemania', 'cataluna': 'Cataluña', 'guam': 'Guam', 'homes': ['Brasil', 'Italia'] },
  'ca': { 'germany': 'Alemanya', 'catalunya': 'Catalunya', 'pais valencia': 'País Valencià', 'homes': ['Brasil', 'Itàlia'] },
  'eu': { 'germany': 'Alemania', 'nafarroa': 'Nafarroa', 'euskal autonomia': 'Euskal Autonomia Erkidegoa', 'homes': ['Brasil', 'Italia'] },
};
const LANGUAGES = process.argv.length > 3 ? process.argv.slice(3) : Object.keys(FIND);
const texts = lang => lang === 'en' ? null : JSON.parse(fs.readFileSync(path.join(__dirname, `../translations/${lang}.json`), 'utf8'));
const address = (page, lang) => lang === 'en' ? `${page}.html` : page === 'index' ? `${lang.toLowerCase()}.html` : `${page}-${lang.toLowerCase()}.html`;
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
    for (const lang of LANGUAGES) {
    const local = texts(lang), dark = local ? JSON.parse(Object.values(local.site).find(t => t.startsWith('[')))[5] : 'Dark', end = lang === 'en' ? '' : `-${lang}`;
    await page.goto(base + address('index', lang));
    assert.equal(await page.evaluate(() => document.documentElement.lang), lang);
    // The list of languages opens, holds them all, and closes
    const list = page.locator('.languages a');
    assert.equal(await page.locator('.languages [aria-current]').getAttribute('lang'), lang);
    assert.deepEqual(await list.evaluateAll(l => l.map(a => a.lang)), Object.keys(FIND));
    assert(!await list.first().isVisible()); await page.click('.languages summary'); assert(await list.first().isVisible());
    await page.screenshot({ path: `${out}/languages-${name}${end}.png` });
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.keyboard.press('Escape'); assert(!await list.first().isVisible());
    for (const link of await page.locator('a').evaluateAll(l => l.map(a => a.getAttribute('href'))))
      if (!link.startsWith('#') && link !== 'https://github.com/ManuelCoimbra/flags-revamp') assert(fs.existsSync(path.join(dist, link)), link);
    await page.click('#styles button >> nth=3');
    assert.equal(await page.evaluate(() => getComputedStyle(document.getElementById('type')).fontStyle), 'italic');
    await page.click('#styles button'); await page.click(`#tones [title=${dark}]`);
    assert((await page.locator('#people').textContent()).startsWith('👋🏿'));
    // Scroll through, so that everything is drawn
    for (let y = 0; y < await page.evaluate(() => document.body.scrollHeight); y += 700) { await page.evaluate(y => scrollTo(0, y), y); await page.waitForTimeout(120); }
    await page.evaluate(() => document.fonts.ready); await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(300);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.addStyleTag({ content: '.wall span{content-visibility:visible!important}' }); await page.waitForTimeout(1500);
    await page.screenshot({ path: `${out}/site-${name}${end}.png`, fullPage: true });
    await page.goto(base + address('test', lang)); await page.waitForSelector('html[data-done]', { timeout: 60000 });
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.screenshot({ path: `${out}/test-${name}${end}.png`, fullPage: true });
    console.log(await page.locator('#sum').textContent()); console.log(await page.locator('#report').inputValue());
    assert.equal(await page.locator('html').getAttribute('data-done'), '0');
    assert((await page.locator('#report').inputValue()).includes('Installed: 12 of 12'));
    // The picker finds and names things in this language
    await page.goto(base + address('picker', lang));
    const { homes, ...words } = FIND[lang];
    for (const [word, name] of Object.entries(words)) {
      await page.fill('#search', word);
      assert.equal(await page.locator('#list button').first().getAttribute('title').then(t => t.replace(/ \(.*/, '')), name, `${lang}: ${word}`);
    }
    await page.fill('#search', ''); await page.click(`#tabs button:has-text("${local ? local.groups.Regions : 'Regions'}")`);
    const found = await page.locator('#list h2').allTextContents();
    assert(homes.every(h => found.includes(h)) && (lang === 'en' || !found.includes('Brazil')), found.join());
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.screenshot({ path: `${out}/picker-${name}${end}.png` });
    }
    // Without the font, it says so
    if (name === 'phone' && LANGUAGES.includes('en')) {
      const other = await bare.newPage(); await other.route('**/*.woff2', r => r.abort()); await other.goto(base + 'test.html'); await other.waitForSelector('html[data-done]', { timeout: 60000 });
      console.log('without the fonts:', await other.locator('#sum').textContent());
      assert.equal(await other.locator('html').getAttribute('data-done'), '12');
    }
    assert.deepEqual(errors, []);
  }));
  await browser.close(); await bare.close(); server.close(); fs.rmSync(fonts, { recursive: true }); console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
