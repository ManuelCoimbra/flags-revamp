// node tests/test_bundle.js FOLDER [PICTURES]: the map in a copy made by bundle.py opens parts, fonts, arms and pictures from the packs. The files outside the packs come from dist/.
const http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert'), {chromium} = require('playwright');
const folder = path.resolve(process.argv[2]), dist = path.join(__dirname, '../dist'), types = {'.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.woff2': 'font/woff2'};
(async () => {
  const packed = new Set(Object.values(JSON.parse(fs.readFileSync(path.join(folder, 'packs.js'), 'utf8').match(/\{[^]*\}/)[0])).flat()), asked = [];
  const server = http.createServer((q, r) => {
    const name = decodeURI(q.url.split('?')[0]).slice(1); asked.push(name);
    if (packed.has(name)) { r.writeHead(404); return r.end() }
    const file = [folder, dist].map(d => path.join(d, path.normalize(name))).find(f => fs.existsSync(f)); if (!file) { r.writeHead(404); return r.end() }
    let body = fs.readFileSync(file); if (name === 'map.html' && !body.includes('packs.js')) body = String(body).replace('<script src="export.js">', '<script src="packs.js"></script><script src="export.js">');
    r.writeHead(200, {'content-type': types[path.extname(name)] || 'application/octet-stream'}); r.end(body);
  }).listen(0);
  const browser = await chromium.launch(), page = await browser.newPage({viewport: {width: 420, height: 800}}), wrong = [];
  page.on('pageerror', e => wrong.push(e.message));
  for (const code of ['AD', 'PT-1509', 'PT-150904', 'PT-1106', 'AO', 'FR', 'SK', 'GB']) {
    await page.goto(`http://localhost:${server.address().port}/map.html#${code}`); await page.reload();
    await page.waitForFunction(c => MAPS.state().open === c || document.querySelector('#town')?.textContent.trim(), code, {timeout: 9000}).catch(e => { throw Error(`${code} ${wrong} ${e.message}`) });
    await page.waitForTimeout(900);
    if (process.argv[3]) await page.screenshot({path: path.join(process.argv[3], `bundle-${code}.png`)});
  }
  const some = d => [...packed].find(n => n.startsWith(d + '/PT-')), alone = 'pictures/PT-1509.json';
  const made = await page.evaluate(async names => { for (const n of names) if (!((await self.packed(n))?.length > 1000)) return false; return true }, [some('pictures'), some('towns')]);
  if (!packed.has(alone)) assert(fs.existsSync(path.join(folder, alone)) && await page.evaluate(async n => await self.packed(n) === null && (await fetch(n)).ok, alone));  // too big for a pack: served as it is
  assert(made); assert.deepEqual(wrong, []);
  const lost = asked.filter(n => packed.has(n)); assert.deepEqual(lost, []);
  assert(asked.some(n => n.startsWith('packs/arms-PT-15')) && asked.some(n => n.startsWith('packs/towns-')) && asked.some(n => n.startsWith('packs/atlas-')));
  console.log(packed.size, 'files in packs: all checks passed'); await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1) });
