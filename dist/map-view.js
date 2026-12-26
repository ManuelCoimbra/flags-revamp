// The map of map.html (Portugal) and map-overseas.html. T has its texts, MAP its borders and flags.
{
const $ = id => document.getElementById(id), canvas = $("canvas"), ctx = canvas.getContext("2d"), lang = document.documentElement.lang;
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`), plain = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/-/g, " ");
const still = matchMedia("(prefers-reduced-motion:reduce)"), dark = matchMedia("(prefers-color-scheme:dark)");
const arms = new Image();
// Two kinds of map: Portugal with its districts, or countries of which one is shown at a time
const WORLD = !!MAP.countries, GROUPS = WORLD ? MAP.countries.map(c => T.countries[c]) : MAP.districts;

// Borders: from steps to points, then a path for each town
const points = MAP.arcs.map(a => { let x = 0, y = 0; const out = []; for (let i = 0; i < a.length; i += 2) out.push([x += a[i], y += a[i + 1]]); return out });
const users = points.map(() => new Set());
const isle = d => !WORLD && d > 17, archipelago = d => d > 19 ? T.azores : T.madeira;
const outline = (shapes, n) => {
  const path = new Path2D(), box = [1e9, 1e9, -1e9, -1e9];
  for (const ring of shapes.flat()) ring.forEach((i, first) => {
    const line = i < 0 ? points[~i].slice().reverse() : points[i];
    users[i < 0 ? ~i : i].add(n);
    line.forEach(([x, y], k) => {
      if (!first && !k) path.moveTo(x, y); else if (k) path.lineTo(x, y);
      box[0] = Math.min(box[0], x); box[1] = Math.min(box[1], y); box[2] = Math.max(box[2], x); box[3] = Math.max(box[3], y);
    });
  });
  return {path, box};
};
const towns = MAP.towns.map(([code, name, d, flag, mid, shapes, source, today = ""], n) =>
  ({n, code, name, d, flag, mid, ...outline(shapes, n), source, today, plain: plain(`${name} ${today}`)}));
const land = (MAP.land || []).map(([d, shapes], i) => ({d, ...outline(shapes, -1 - i)}));  // the rest of each country
const place = d => WORLD ? GROUPS[d] : isle(d) ? `${GROUPS[d]}, ${archipelago(d)}` : T.district.replace("{}", GROUPS[d]);
const inner = GROUPS.map(() => new Path2D()), outer = GROUPS.map(() => new Path2D()), near = GROUPS.map(() => new Set());
points.forEach((line, i) => {
  const ds = new Set([...users[i]].map(n => n < 0 ? land[-1 - n].d : towns[n].d)), path = (users[i].size > 1 && ds.size < 2 ? inner : outer)[WORLD ? [...ds][0] : 0];
  if (!path) return;
  line.forEach(([x, y], k) => k ? path.lineTo(x, y) : path.moveTo(x, y));
  if (ds.size > 1) for (const a of ds) for (const b of ds) if (a !== b) near[a].add(b);
});
// Districts next to each other get different colours
const SOFT = ["#f3b562", "#7fb7a3", "#d98880", "#8fa9d6", "#c9c36a", "#b48ec0"], tint = [];
near.forEach((others, d) => { const used = new Set([...others].map(o => tint[o])); tint[d] = SOFT.filter(c => !used.has(c))[d % 2] || SOFT.find(c => !used.has(c)) });
const middles = GROUPS.map((_, d) => { const own = towns.filter(t => t.d === d); return [0, 1].map(k => own.reduce((s, t) => s + t.mid[k], 0) / own.length) });
const around = list => list.reduce((b, t) => [Math.min(b[0], t.box[0]), Math.min(b[1], t.box[1]), Math.max(b[2], t.box[2]), Math.max(b[3], t.box[3])], [1e9, 1e9, -1e9, -1e9]);
let country = 0, whole = around(towns);
for (const [x, y, w, h] of Object.values(MAP.frames).slice(1)) { whole[0] = Math.min(whole[0], x); whole[3] = Math.max(whole[3], y + h) }

let view = "flags", at = {x: 0, y: 0, k: .1}, width = 0, height = 0, ratio = 1, chosen = null, over = null, asked = false, moved = false, flight = 0;
const bar = () => WORLD ? $("views").offsetTop + $("views").offsetHeight : 0;  // the countries' names are above the map
const fit = (b, pad) => { const top = bar(), k = Math.min((width - 2 * pad) / (b[2] - b[0]), (height - top - 2 * pad) / (b[3] - b[1])); return {k, x: width / 2 - k * (b[0] + b[2]) / 2, y: (height + top) / 2 - k * (b[1] + b[3]) / 2} };
const edge = () => WORLD ? 26 : 14, least = () => fit(whole, edge()).k, MOST = WORLD ? 1.2 : .9;
const redraw = () => { if (!asked) { asked = true; requestAnimationFrame(() => { asked = false; draw() }) } };

function cloth(t) {
  const [kind, a, b] = t.flag, [x, y] = t.mid, far = 400000;
  ctx.fillStyle = a; ctx.fillRect(t.box[0], t.box[1], t.box[2] - t.box[0], t.box[3] - t.box[1]);
  if (kind === "P") return;
  ctx.fillStyle = kind === "G" ? a : b; ctx.beginPath();
  const wedge = (x1, y1, x2, y2) => { ctx.moveTo(x, y); ctx.lineTo(x + x1 * far, y + y1 * far); ctx.lineTo(x + x2 * far, y + y2 * far); ctx.closePath() };
  if (kind === "4") { [[-far, -far], [0, -far], [-far, 0], [0, 0]].forEach(([w, h], i) => { ctx.fillStyle = t.flag[i + 1]; ctx.fillRect(x + w, y + h, far, far) }); return }
  if (kind === "Q") { ctx.rect(x, y - far, far, far); ctx.rect(x - far, y, far, far) }
  else if (kind === "X") { wedge(-1.5, -1, 1.5, -1); wedge(-1.5, 1, 1.5, 1) }
  else { ctx.fillStyle = b; ctx.fillRect(t.box[0], t.box[1], t.box[2] - t.box[0], t.box[3] - t.box[1]); ctx.fillStyle = a; wedge(-1.5, -1, 0, -1); wedge(1.5, -1, 1.5, 0); wedge(1.5, 1, 0, 1); wedge(-1.5, 1, -1.5, 0) }
  ctx.fill();
}

function draw() {
  const night = document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark" : dark.matches, {x, y, k} = at;
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0); ctx.clearRect(0, 0, width, height);
  ctx.setTransform(ratio * k, 0, 0, ratio * k, ratio * x, ratio * y);
  ctx.lineJoin = "round"; ctx.lineWidth = 1 / k; ctx.strokeStyle = night ? "#5f7683" : "#93aab6";
  for (const f of Object.values(MAP.frames).slice(1)) { ctx.beginPath(); ctx.roundRect(...f, 60); ctx.stroke() }
  const inside = t => t.box[2] * k + x > 0 && t.box[0] * k + x < width && t.box[3] * k + y > 0 && t.box[1] * k + y < height;
  ctx.fillStyle = night ? "#39424a" : "#f4f0e4";
  for (const t of land) if (t.d === country && inside(t)) ctx.fill(t.path);
  const seen = towns.filter(t => (!WORLD || t.d === country) && inside(t)), small = [];
  ctx.imageSmoothingQuality = "high";
  for (const t of seen) {
    if (view === "districts") { ctx.fillStyle = tint[t.d]; ctx.fill(t.path); continue }
    ctx.save(); ctx.clip(t.path); cloth(t); ctx.restore();
    const high = t.mid[2] * 1.8, wide = high * MAP.cell[0] / MAP.cell[1];
    if (WORLD && high * k < 13) small.push(t);
    else if (high * k > 8 && arms.complete && arms.naturalWidth)
      ctx.drawImage(arms, t.n % MAP.columns * MAP.cell[0], Math.floor(t.n / MAP.columns) * MAP.cell[1], ...MAP.cell, t.mid[0] - wide / 2, t.mid[1] - high / 2, wide, high);
  }
  const zoomed = Math.min(1.6, Math.max(1, k / least() / 3));
  ctx.strokeStyle = "#1d1a12"; ctx.lineWidth = .5 * zoomed / k; ctx.stroke(inner[WORLD ? country : 0]);
  ctx.lineWidth = 1.3 * zoomed / k; ctx.stroke(outer[WORLD ? country : 0]);
  // A place too small for its arms gets a dot that can be tapped
  for (const t of small) { ctx.beginPath(); ctx.arc(t.mid[0], t.mid[1], 5 / k, 0, 7); ctx.fillStyle = "#ffcb1f"; ctx.fill(); ctx.strokeStyle = "#1d1a12"; ctx.lineWidth = 1.5 / k; ctx.stroke() }
  for (const [t, c, w] of [[over, "#fff", 1.5], [chosen, "#fff", 4]]) if (t) { ctx.lineWidth = w * 2.2 / k; ctx.strokeStyle = "#1d1a12"; ctx.stroke(t.path); ctx.lineWidth = w / k; ctx.strokeStyle = c; ctx.stroke(t.path) }
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineWidth = 4;
  const write = (text, px, py, size, ink, edge) => { ctx.font = `${size}px "Flags Revamp",system-ui,sans-serif`; ctx.strokeStyle = edge; ctx.fillStyle = ink; ctx.strokeText(text, px, py); ctx.fillText(text, px, py) };
  if (WORLD) return;
  const [ink, edge] = night ? ["#cfe0ea", "#1c2a33"] : ["#3c5563", "#dbe7ee"];
  const top = MAP.frames["azores-west"], low = MAP.frames.madeira, last = MAP.frames.selvagens;
  ctx.textAlign = "left"; write(T.azores, top[0] * k + x, top[1] * k + y - 10, 14, ink, edge); write(T.madeira, low[0] * k + x, low[1] * k + y - 10, 14, ink, edge); write("Selvagens", last[0] * k + x + 8, (last[1] + last[3] / 2) * k + y, 12, ink, edge);
  if (view === "districts") { ctx.textAlign = "center"; middles.forEach(([mx, my], d) => !isle(d) && write(GROUPS[d], mx * k + x, my * k + y, 13, "#1d1a12", "#fff9")) }
}

function keep(v) {
  const k = Math.min(MOST, Math.max(least(), v.k)), mid = (lo, hi, size, p, top = 0) => (hi - lo) * k < size - top ? (size + top) / 2 - k * (lo + hi) / 2 : Math.min(size * .4 - lo * k, Math.max(size * .6 - hi * k, p));
  return {k, x: mid(whole[0], whole[2], width, v.x), y: mid(whole[1], whole[3], height, v.y, bar())};
}
const go = v => { at = keep(v); redraw() };
const zoom = (by, px = width / 2, py = height / 2, from = at) => { const k = Math.min(MOST, Math.max(least(), from.k * by)), f = k / from.k; return {k, x: px - (px - from.x) * f, y: py - (py - from.y) * f} };
function fly(to) {
  cancelAnimationFrame(flight); moved = true;
  const from = at, start = performance.now(), end = keep(to);
  if (still.matches) return go(end);
  const step = now => { const s = Math.min(1, (now - start) / 350), e = 1 - (1 - s) ** 3, k = from.k * (end.k / from.k) ** e;
    const c = (a, b, size) => { const p = (size / 2 - a) / from.k, q = (size / 2 - b) / end.k; return size / 2 - (p + (q - p) * e) * k };
    at = s < 1 ? {k, x: c(from.x, end.x, width), y: c(from.y, end.y, height)} : end; redraw(); if (s < 1) flight = requestAnimationFrame(step) };
  flight = requestAnimationFrame(step);
}
function resize() {
  const {clientWidth: w, clientHeight: h} = $("map");
  if (!w || !h) return;
  const mid = [(width / 2 - at.x) / at.k, (height / 2 - at.y) / at.k];
  width = w; height = h; ratio = Math.min(2, devicePixelRatio || 1);
  canvas.width = Math.round(w * ratio); canvas.height = Math.round(h * ratio);
  at = moved ? keep({k: at.k, x: w / 2 - mid[0] * at.k, y: h / 2 - mid[1] * at.k}) : fit(whole, edge());
  draw();
}

// The whole flag comes from the font, in one small file for each district
const fonts = new Map(), sequence = code => "\u{1f3f4}" + [...(WORLD ? code.replace("-", "").toLowerCase() : `pt${code}`)].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join("") + "\u{e007f}";
const font = code => {
  const id = WORLD ? code.slice(0, 2) : `PT-${code.slice(0, 2)}`;
  if (!fonts.has(id)) { const f = new FontFace(`Towns ${id}`, `url(towns/${id}.woff2)`); document.fonts.add(f); fonts.set(id, f.load().catch(() => fonts.delete(id))) }
  return `"Towns ${id}"`;
};
const when = date => { if (!Intl.DateTimeFormat.supportedLocalesOf(lang).length) return date.replace(/-/g, "/"); const parts = date.split("-").map(Number); return new Date(Date.UTC(parts[0], parts[1] - 1, parts[2])).toLocaleDateString(lang === "en" ? "en-GB" : lang, {day: "numeric", month: "long", year: "numeric", timeZone: "UTC"}) };
function visit(d) {  // another country fills the map
  if (d === country) return;
  country = d; over = null; whole = around(towns.concat(land).filter(t => t.d === d)); moved = false; views();
}
function choose(t, move = true) {
  if (WORLD && t && t.d !== country) visit(t.d);
  chosen = t;
  $("town").hidden = !t; $("say").hidden = !!t;
  if (t) {
    const [paper, number, series, date, extra] = t.source || [];
    const cite = t.source === "later" ? T.later : t.source ? T.published.replace("{}", `${paper}${number ? ` ${number}` : ""}${series ? `, ${series[0]}.ª série${series[1] ? ` ${series[1]}` : ""}` : ""}${extra ? `, ${extra}.º suplemento` : ""}, ${when(date)}`) : T.unpublished;
    $("town").innerHTML = `<i id="flag" style='font-family:${font(t.code)}' aria-hidden="true">${sequence(t.code)}</i><h2>${esc(t.name)}</h2><div><p>${esc(t.today ? T.today.replace("{}", t.today) : "")}${t.today ? "<br>" : ""}${esc(place(t.d))}</p><small>${esc(cite)}</small></div><div class="do"><button id="copy">${T.copy}</button></div><small id="note" role="status"></small><button id="close" aria-label="${T.close}">×</button>`;
    document.body.classList.remove("listing"); $("open").setAttribute("aria-expanded", false); $("open").textContent = T.list;
    document.querySelector("aside").scrollTop = 0;
  }
  mark(); resize();
  if (t && move) { const b = t.box, w = b[2] - b[0], h = b[3] - b[1]; fly(fit([b[0] - w, b[1] - h, b[2] + w, b[3] + h], 0)) }
  try { history.replaceState(null, "", t ? `#${t.code}` : location.pathname + location.search) } catch {}
}
const mark = () => { for (const b of $("list").querySelectorAll("button")) b.toggleAttribute("aria-current", chosen?.n === +b.dataset.n) };

function list() {
  const words = plain($("search").value.trim()).split(/\s+/).filter(Boolean), found = towns.filter(t => words.every(w => ` ${t.plain}`.includes(` ${w}`)) || (words.length && words.every(w => ` ${plain(GROUPS[t.d])}`.includes(` ${w}`))));
  $("clear").hidden = !$("search").value;
  const sort = new Intl.Collator("pt").compare, ds = [...new Set(found.map(t => t.d))].sort((a, b) => isle(a) - isle(b) || (isle(a) ? a - b : sort(GROUPS[a], GROUPS[b])));
  if (words.length) ds.sort((a, b) => found.some(t => t.d === b && t.plain.startsWith(words[0])) - found.some(t => t.d === a && t.plain.startsWith(words[0])));
  $("list").innerHTML = ds.map(d => `<h3>${esc(isle(d) ? place(d) : GROUPS[d])}</h3>` + found.filter(t => t.d === d).sort((a, b) => sort(a.name, b.name)).map(t => `<button data-n="${t.n}">${esc(t.today ? `${t.name} (${t.today})` : t.name)}</button>`).join("")).join("") || `<p id="none">${T.none}</p>`;
  mark();
}
const listing = on => { document.body.classList.toggle("listing", on); $("open").setAttribute("aria-expanded", on); $("open").textContent = on ? T.hide : T.list; resize() };

async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true } catch {}
  const area = document.createElement("textarea");
  area.value = text; area.style.cssText = "position:fixed;opacity:0"; document.body.append(area); area.select();
  let done = false;
  try { done = document.execCommand("copy") } catch {}
  area.remove();
  return done;
}

const hit = (px, py) => { const dot = WORLD && towns.filter(t => t.d === country && t.mid[2] * 1.8 * at.k < 13).map(t => [Math.hypot(t.mid[0] * at.k + at.x - px, t.mid[1] * at.k + at.y - py), t]).sort((a, b) => a[0] - b[0])[0]; if (dot && dot[0] < 12) return dot[1]; const x = (px - at.x) / at.k, y = (py - at.y) / at.k; ctx.setTransform(1, 0, 0, 1, 0, 0); return towns.find(t => (!WORLD || t.d === country) && x >= t.box[0] && x <= t.box[2] && y >= t.box[1] && y <= t.box[3] && ctx.isPointInPath(t.path, x, y)) || null };
const fingers = new Map();
let grip = null, travelled = 0;
const spot = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top] };
const hold = () => { const p = [...fingers.values()]; grip = p.length ? {at, mid: p.length > 1 ? [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2] : p[0], wide: p.length > 1 ? Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) : 0} : null };
canvas.onpointerdown = e => { cancelAnimationFrame(flight); try { canvas.setPointerCapture(e.pointerId) } catch {} if (!fingers.size) travelled = 0; fingers.set(e.pointerId, spot(e)); if (fingers.size > 1) travelled = 99; hold() };
canvas.onpointermove = e => {
  const p = spot(e);
  if (!fingers.has(e.pointerId)) {
    if (e.pointerType === "touch") return;
    const t = hit(...p);
    if (t !== over) { over = t; canvas.classList.toggle("over", !!t); redraw() }
    $("tip").hidden = !t; if (t) { $("tip").textContent = t.today ? `${t.name} (${t.today})` : t.name; $("tip").style.left = `${p[0]}px`; $("tip").style.top = `${Math.max(48, p[1])}px` }
    return;
  }
  fingers.set(e.pointerId, p);
  const q = [...fingers.values()], mid = q.length > 1 ? [(q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2] : q[0];
  travelled = Math.max(travelled, Math.hypot(mid[0] - grip.mid[0], mid[1] - grip.mid[1]));
  if (travelled < 7) return;
  moved = true; canvas.classList.add("drag"); $("tip").hidden = true;
  const by = q.length > 1 && grip.wide ? Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) / grip.wide : 1, z = zoom(by, ...grip.mid, grip.at);
  go({k: z.k, x: z.x + mid[0] - grip.mid[0], y: z.y + mid[1] - grip.mid[1]});
};
canvas.onpointerup = canvas.onpointercancel = e => {
  if (!fingers.delete(e.pointerId)) return;
  hold(); canvas.classList.remove("drag");
  if (e.type === "pointerup" && !fingers.size && travelled < 7) { const t = hit(...spot(e)); if (t || chosen) choose(t, false) }
};
canvas.onpointerleave = () => { if (over) { over = null; redraw() } $("tip").hidden = true };
canvas.ondblclick = e => fly(zoom(2.2, ...spot(e)));
canvas.addEventListener("wheel", e => { e.preventDefault(); cancelAnimationFrame(flight); moved = true; go(zoom(Math.exp(-e.deltaY * (e.deltaMode ? 30 : 1) * (e.ctrlKey ? .01 : .0018)), ...spot(e))) }, {passive: false});
canvas.onkeydown = e => {
  const by = {ArrowLeft: [80, 0], ArrowRight: [-80, 0], ArrowUp: [0, 80], ArrowDown: [0, -80]}[e.key];
  if (by) { moved = true; go({...at, x: at.x + by[0], y: at.y + by[1]}) } else if (e.key === "+" || e.key === "=") fly(zoom(1.6)); else if (e.key === "-") fly(zoom(1 / 1.6)); else return;
  e.preventDefault();
};
$("zoom").onclick = e => { const z = e.target.dataset.z; if (z === "all") { fly(fit(whole, edge())) } else if (z) fly(zoom(z === "in" ? 1.8 : 1 / 1.8)) };
$("views").onclick = e => { const c = e.target.closest("[data-c]"); if (c) { const d = MAP.countries.indexOf(c.dataset.c); if (d !== country) { choose(null); visit(d); resize() } } else if (e.target.dataset.v) { view = e.target.dataset.v; views(); redraw() } };
const views = () => { for (const b of $("views").children) b.setAttribute("aria-pressed", WORLD ? b.dataset.c === MAP.countries[country] : b.dataset.v === view) };
$("list").onclick = e => { const b = e.target.closest("[data-n]"); if (b) choose(towns[b.dataset.n]) };
$("open").onclick = () => listing(!document.body.classList.contains("listing"));
$("search").oninput = () => { list(); if (!document.body.classList.contains("listing")) listing(true) };
$("search").onkeydown = e => { const q = plain($("search").value.trim()), own = towns.filter(t => t.plain.startsWith(q)).sort((a, b) => a.name.length - b.name.length)[0], first = own || towns[$("list").querySelector("button")?.dataset.n]; if (e.key === "Enter" && first && q) { choose(first); $("search").blur() } };
$("clear").onclick = () => { $("search").value = ""; list(); $("search").focus() };
$("town").onclick = async e => {
  if (e.target.id === "close") return choose(null);
  if (e.target.id === "copy") { const done = await copy(sequence(chosen.code)); $("note").textContent = done ? `${T.copied}. ${T.note}` : T.failed }
};
arms.onload = redraw; arms.src = MAP.sheet || "map-arms.webp";
dark.onchange = redraw; document.fonts.ready.then(redraw);
new MutationObserver(redraw).observe(document.documentElement, {attributeFilter: ["data-theme"]});
if (WORLD) { country = -1; visit(0) }
views(); list(); resize(); new ResizeObserver(resize).observe($("map"));
globalThis.spotOf = n => [0, 1].map(i => towns[n].mid[i] * at.k + [at.x, at.y][i]);  // where a town is now, for the tests
const start = towns.find(t => `#${t.code}` === location.hash);
if (start) choose(start);
}
