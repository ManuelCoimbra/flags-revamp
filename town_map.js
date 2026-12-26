// Puts the arms that town_map.py draws on one sheet. node town_map.js folder count columns width height out
const { chromium } = require('playwright'), fs = require('fs');
const [folder, count, columns, w, h, out] = process.argv.slice(2).map((v, i) => i && i < 5 ? +v : v);
(async () => {
  const browser = await chromium.launch(), page = await browser.newPage();
  await page.setContent('<canvas></canvas>');
  await page.evaluate(([w, h]) => { const c = document.querySelector('canvas'); c.width = w; c.height = h; }, [columns * w, Math.ceil(count / columns) * h]);
  for (let i = 0; i < count; i++)
    await page.evaluate(async ([svg, x, y]) => {
      const image = new Image();
      image.src = 'data:image/svg+xml,' + encodeURIComponent(svg);
      await image.decode();
      document.querySelector('canvas').getContext('2d').drawImage(image, x, y);
    }, [fs.readFileSync(`${folder}/${i}.svg`, 'utf8'), i % columns * w, Math.floor(i / columns) * h]);
  const data = await page.evaluate(() => document.querySelector('canvas').toDataURL('image/webp', .82));
  fs.writeFileSync(out, Buffer.from(data.split(',')[1], 'base64'));
  await browser.close();
})();
