// "Save as picture", for a flag on the map or in the picker: SVG from the shapes of the font (pictures/, see pictures.py), and PNG,
// JPEG and WebP of any width drawn from that.
globalThis.PICTURE = (() => {
const TEXTS = {
  en: ["Save as picture", "Width", "Saved", "Loading…", "Could not save it here. Open this page in a browser.", "Not saved."],
  pt: ["Guardar como imagem", "Largura", "Guardada", "A carregar…", "Não foi possível guardar aqui. Abra esta página num navegador.", "Não guardada."],
  "pt-BR": ["Salvar como imagem", "Largura", "Salva", "Carregando…", "Não foi possível salvar aqui. Abra esta página em um navegador.", "Não salva."],
  es: ["Guardar como imagen", "Ancho", "Guardada", "Cargando…", "No se pudo guardar aquí. Abre esta página en un navegador.", "No guardada."],
  ca: ["Desa com a imatge", "Amplada", "Desada", "S’està carregant…", "No s’ha pogut desar aquí. Obre aquesta pàgina en un navegador.", "No desada."],
  eu: ["Gorde irudi gisa", "Zabalera", "Gordeta", "Kargatzen…", "Ezin izan da hemen gorde. Ireki orri hau nabigatzaile batean.", "Ez da gorde."],
};
const [SAVE, WIDTH, SAVED, LOADING, FAILED, DECLINED] = TEXTS[document.documentElement.lang] || TEXTS.en;
// A file of the map as text, or as bytes: from a pack if this copy of the page has them (bundle.py), otherwise the file itself
const piles = new Map(), home = new Map(Object.entries(self.PACKS || {}).flatMap(([pack, names]) => names.map(n => [n, pack])));
self.packed = async name => {
  const pack = home.get(name); if (!pack) return null;
  if (!piles.has(pack)) piles.set(pack, fetch(`packs/${pack}.json`).then(a => { if (!a.ok) throw Error(pack); return a.json() }).catch(e => { piles.delete(pack); throw e }));
  const text = (await piles.get(pack))[name];
  return /\.js(on)?$/.test(name) ? text : Uint8Array.from(atob(text), c => c.charCodeAt());
};
const packs = new Map(), KINDS = {svg: "image/svg+xml", png: "image/png", jpg: "image/jpeg", webp: "image/webp"};
const fileOf = code => code.length === 2 ? "world" : !code.includes("-") ? "others" : /^PT-\d{4}\w\w$/.test(code) ? code.slice(0, 7) : code.startsWith("PT-") && code.length > 5 ? code.slice(0, 5) : code.slice(0, 2);
const get = name => {
  if (!packs.has(name)) packs.set(name, (async () => {
    let data = await packed(`pictures/${name}.json`);
    if (data) data = JSON.parse(data); else { const answer = await fetch(`pictures/${name}.json`); if (!answer.ok) throw Error(name); data = await answer.json() }
    const bytes = Uint8Array.from(atob(data.gzip), c => c.charCodeAt());
    return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).json();
  })().catch(e => { packs.delete(name); throw e }));
  return packs.get(name);
};
// The flag as an SVG: one <path> for each shape, from below to above
async function svg(code, name = code) {
  const {flags, shapes, fills} = await get(fileOf(code)), [[x, y, w, h], row] = flags[code], fades = new Map(), out = [];
  for (let i = 0; i < row.length; i += 2) {
    let fill = fills[row[i + 1]];
    if (fill.startsWith("x1")) { if (!fades.has(fill)) fades.set(fill, `g${fades.size}`); fill = `url(#${fades.get(fill)})` }
    out.push(`<path fill="${fill}" d="${shapes[row[i]]}"/>`);
  }
  const defs = fades.size ? `<defs>${[...fades].map(([f, id]) => `<linearGradient id="${id}" gradientUnits="userSpaceOnUse" ${f}</linearGradient>`).join("")}</defs>` : "";
  return {width: w, height: h, text: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x} ${y} ${w} ${h}" width="${w}" height="${h}"><title>${name.replace(/&/g, "&amp;").replace(/</g, "&lt;")}</title>${defs}${out.join("")}</svg>\n`};
}
async function make(code, name, kind, wide = 1024) {
  const {text, width, height} = await svg(code, name);
  if (kind === "svg") return new Blob([text], {type: KINDS.svg});
  const image = new Image(), c = document.createElement("canvas"), x = c.getContext("2d");
  const url = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(text);
  await new Promise((done, failed) => { image.onload = done; image.onerror = () => failed(Error("picture")); image.src = url });
  c.width = wide; c.height = Math.round(wide * height / width);
  if (kind === "jpg") { x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height) }
  x.drawImage(image, 0, 0, c.width, c.height);
  return new Promise((done, failed) => c.toBlob(b => b?.type === KINDS[kind] ? done(b) : failed(Error("kind")), KINDS[kind], .92));
}
// In the Claude app a page may not start a download itself: it asks the app to
const host = [globalThis, parent].map(w => { try { return w.claude } catch {} }).find(c => c?.use), app = host ? host.use("downloads").catch(() => null) : null;  // a page in a frame asks the one around it
async function keep(blob, filename) {
  const downloads = app && await Promise.race([app, new Promise(d => setTimeout(d, 4000, null))]);
  if (downloads) return downloads.save({filename, data: blob});
  if (app) throw {code: "unavailable"};
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = filename; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 6e4);
}
// The buttons, put into an element of the page
function panel(code, name) {
  const box = document.createElement("div"); box.className = "picture";
  box.innerHTML = `<b>${SAVE}</b><label>${WIDTH} <select>${[256, 512, 1024, 2048, 4096].map(w => `<option value="${w}"${w === 1024 ? " selected" : ""}>${w} px</option>`).join("")}</select></label><div>${Object.keys(KINDS).map(k => `<button type="button" data-kind="${k}">${k === "jpg" ? "JPEG" : k === "webp" ? "WebP" : k.toUpperCase()}</button>`).join("")}</div><small role="status"></small>`;
  const say = box.querySelector("small"), buttons = [...box.querySelectorAll("button")];
  get(fileOf(code)).catch(() => {});
  box.onclick = async e => {
    const kind = e.target.dataset.kind; if (!kind) return;
    e.stopPropagation(); say.textContent = LOADING; buttons.forEach(b => b.disabled = true);
    try {
      const wide = +box.querySelector("select").value, filename = `${name.replace(/[\\/:*?"<>|]+/g, " ").trim()}${kind === "svg" ? "" : ` ${wide}`}.${kind}`;
      await keep(await make(code, name, kind, wide), filename); say.textContent = `${SAVED}: ${filename}`;
    } catch (problem) { say.textContent = problem?.code === "declined" ? DECLINED : FAILED }
    buttons.forEach(b => b.disabled = false);
  };
  return box;
}
const style = document.createElement("style");
style.textContent = `.picture{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-top:12px;grid-column:1/-1}.picture b{font-size:15px}.picture label{font-size:15px}.picture select{font:inherit;font-size:16px;height:40px;border-radius:8px;border:1px solid #8888;background:light-dark(#fff,#2c281d);color:inherit;padding:0 6px}
.picture>div{display:flex;flex-wrap:wrap;gap:8px;flex-basis:100%}.picture button{font:inherit;height:44px;padding:0 16px;border:0;border-radius:10px;background:light-dark(#efe9d8,#3b3524);color:light-dark(#1d1a12,#f6f0df);cursor:pointer}.picture button:disabled{opacity:.5}.picture small{flex-basis:100%;min-height:1.4em}`;
document.head.append(style);
return {panel, svg, make, SAVE, has: code => get(fileOf(code)).then(p => code in p.flags, () => false)};
})();
