// The games of play.html. What they ask about is in play.js, the names in atlas/names-*.js, and the borders in atlas/world.js.
{
const $ = id => document.getElementById(id), KEY = "flags-revamp-play", LANG = document.documentElement.lang, ROUND = 10;
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`), fill = (text, ...parts) => parts.reduce((t, p) => t.replace("{}", p), text);
const {countries, regions} = PLAY, KINDS = ["flag", "find", "shape", "capital", "map", "people", "region"], WHERE = ["001", "150", "002", "142", "019", "009"];
const flagOf = code => code.length === 2 ? String.fromCodePoint(...[...code].map(c => 0x1F1A5 + c.charCodeAt()))
  : "\u{1F3F4}" + [...code.replace("-", "").toLowerCase()].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join("") + "\u{E007F}";
// Flags of the regions come from a font for each country, as on the front page. With "cover", the name that is written on a flag stays hidden until the answer
const extra = new Set(PLAY.extra), fonts = new Map(), em = n => `${(n / 140).toFixed(3)}em`;
const flag = (code, css = "", cover = false) => `<i class="${css}${extra.has(code) ? " wait" : ""}"${extra.has(code) ? ` data-font="${code.slice(0, 2)}"` : ""} aria-hidden="true">${flagOf(code)}${cover ? (PLAY.cover[code] || []).map(([x, y, w, h, ring]) => `<s style="left:${em(x)};top:${em(y)};width:${em(w)};height:${em(h)}${ring ? `;background:none;border-radius:50%;border:${em(ring)} solid var(--tape)` : ""}"></s>`).join("") : ""}</i>`;
const dress = part => { for (const i of part.querySelectorAll("[data-font]")) {
  const c = i.dataset.font;
  if (!fonts.has(c)) { const face = new FontFace(`Regions ${c}`, `url(towns/${c}.woff2)`); document.fonts.add(face); fonts.set(c, face.load().catch(e => { fonts.delete(c); throw e })) }
  fonts.get(c).then(() => { i.style.fontFamily = `"Regions ${c}"`; i.classList.remove("wait") }, () => {});
} };
const name = code => NAMES[code] || code;
const capitalOf = code => countries[code].capital?.[Math.max(0, ["en", "pt", "pt-BR", "es", "ca", "eu"].indexOf(LANG))];
const alike = (a, b) => a === b || PLAY.same.some(s => s.includes(a) && s.includes(b));
let saved = {}; try { saved = JSON.parse(localStorage.getItem(KEY)) || {} } catch {}
const keep = () => { try { localStorage.setItem(KEY, JSON.stringify(saved)) } catch {} };
saved.best ||= {}; if (!WHERE.includes(saved.where)) saved.where = "001";
const now = new Date(), today = [now.getFullYear(), now.getMonth() + 1, now.getDate()].map(n => String(n).padStart(2, "0")).join("-");

// ---- Chance: the game of the day takes it from the date, so that everyone gets the same
let random = Math.random;
const seeded = text => { let a = [...text].reduce((h, c) => Math.imul(h ^ c.charCodeAt(), 16777619), 2166136261); return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } };
const mix = list => { const out = [...list]; for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); [out[i], out[j]] = [out[j], out[i]] } return out };

// ---- Borders, in degrees. world.js hands them to ATLAS
let world = null, waiting = null;
globalThis.ATLAS = {got(_, data) {
  const lines = data.arcs.map(a => { let x = 0, y = 0; const out = []; for (let i = 0; i < a.length; i += 2) out.push([(x += a[i]) / data.per, (y += a[i + 1]) / data.per]); return out });
  const ring = arcs => arcs.flatMap((i, n) => { const line = i < 0 ? [...lines[~i]].reverse() : lines[i]; return n ? line.slice(1) : line });
  world = new Map(data.parts.filter(p => p[0]).map(p => [p[0], p[2].map(polygon => polygon.map(ring))]));
}};
const borders = () => world ? Promise.resolve() : waiting ||= new Promise((done, failed) => {
  const s = document.createElement("script"); s.src = "atlas/world.js"; s.onload = done; s.onerror = () => { waiting = null; s.remove(); failed() }; document.head.append(s);
});
const RAD = Math.PI / 180, boxOf = points => points.reduce((b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)], [1e9, 1e9, -1e9, -1e9]);
// Lambert's projection of true areas, from the middle of what is shown
const lambert = (lon0, lat0) => { const s0 = Math.sin(lat0 * RAD), c0 = Math.cos(lat0 * RAD); return ([lon, lat]) => {
  const l = (lon - lon0) * RAD, s = Math.sin(lat * RAD), c = Math.cos(lat * RAD), near = s0 * s + c0 * c * Math.cos(l);
  if (near < -.4) return null;
  const k = 1000 * Math.sqrt(2 / (1 + near)); return [k * c * Math.sin(l), -k * (c0 * s - s0 * c * Math.cos(l))];
} };
const draw = polygons => polygons.map(p => p.map(r => "M" + r.map(q => q.map(n => n.toFixed(1)).join(" ")).join("L") + "Z").join("")).join("");
const size = b => Math.max(b[2] - b[0], b[3] - b[1]);
// The outline of a country, with the islands that are large and near enough
const shapes = new Map();
const shapeOf = code => {
  if (shapes.has(code)) return shapes.get(code);
  const first = world.get(code).map(p => [p, boxOf(p[0])]).sort((a, b) => size(b[1]) - size(a[1]))[0][1];
  const project = lambert((first[0] + first[2]) / 2, (first[1] + first[3]) / 2);
  const parts = world.get(code).map(p => p.map(r => r.map(project))).filter(p => p.every(r => !r.includes(null))).map(p => ({p, box: boxOf(p[0])})).sort((a, b) => size(b.box) - size(a.box));
  const shown = [], gap = (a, b) => Math.hypot(Math.max(0, a[0] - b[2], b[0] - a[2]), Math.max(0, a[1] - b[3], b[1] - a[3])), most = size(parts[0].box);
  let rest = parts.filter(q => size(q.box) > most * .05);
  for (let more = [rest.shift()]; more.length;) { shown.push(...more); more = rest.filter(q => shown.some(s => gap(s.box, q.box) < most * .7)); rest = rest.filter(q => !more.includes(q)) }
  const box = boxOf(shown.flatMap(q => [[q.box[0], q.box[1]], [q.box[2], q.box[3]]])), points = shown.reduce((n, q) => n + q.p[0].length, 0);
  const out = {box, points, path: draw(shown.map(q => q.p))}; shapes.set(code, out); return out;
};
const outline = (code, css) => { const {box: [x, y, X, Y], path} = shapeOf(code), m = Math.max(X - x, Y - y) * .02; return `<svg class="${css}" viewBox="${[x - m, y - m, X - x + 2 * m, Y - y + 2 * m].map(n => n.toFixed(1)).join(" ")}" aria-hidden="true"><path d="${path}"/></svg>` };
// The map of a continent, and its countries that are large enough to tap on a phone
const VIEWS = {"150": [-24, 34.5, 42, 71.5], "002": [-19, -36, 52, 38], "142": [26, -11, 146, 60], "019": [-168, -56, -34, 72], "009": [111, -48, 180, 0]}, maps = new Map();
const mapOf = part => {
  if (maps.has(part)) return maps.get(part);
  const [w, s, e, n] = VIEWS[part], project = lambert((w + e) / 2, (s + n) / 2), edge = boxOf(Array.from({length: 13}, (_, i) => i / 12).flatMap(t => [[w + (e - w) * t, s], [w + (e - w) * t, n], [w, s + (n - s) * t], [e, s + (n - s) * t]]).map(project));
  const k = 800 / (edge[2] - edge[0]), height = Math.round((edge[3] - edge[1]) * k), paths = [], fit = [];
  for (const [code, polygons] of world) {
    const drawn = polygons.map(p => p.map(r => r.map(q => { const o = project(q); return o && [(o[0] - edge[0]) * k, (o[1] - edge[1]) * k] }))).filter(p => p.every(r => !r.includes(null)));
    const inside = drawn.map(p => boxOf(p[0])).filter(b => b[2] > 0 && b[0] < 800 && b[3] > 0 && b[1] < height); if (!inside.length) continue;
    paths.push([code, draw(drawn.filter(p => { const b = boxOf(p[0]); return b[2] > 0 && b[0] < 800 && b[3] > 0 && b[1] < height }))]);
    const large = inside.map(b => [Math.min(800, b[2]) - Math.max(0, b[0]), Math.min(height, b[3]) - Math.max(0, b[1])]).sort((a, b) => b[0] * b[1] - a[0] * a[1])[0];
    if (countries[code]?.in.includes(part) && Math.max(...large) >= 34 && Math.min(...large) >= 20) fit.push(code);
  }
  const out = {height, paths, fit: new Set(fit)}; maps.set(part, out); return out;
};
const homeOf = (code, where) => where !== "001" ? where : countries[code].in.find(p => mapOf(p).fit.has(code));

// ---- Questions
const here = (where, all) => Object.keys(countries).filter(c => (where === "001" || countries[c].in.includes(where)) && (all || countries[c].state));
const pool = (kind, where, all) => {
  const list = here(where, all);
  return kind === "region" ? regions.filter(r => list.includes(r.slice(0, 2))) : kind === "capital" ? list.filter(c => capitalOf(c)) : kind === "people" ? list.filter(c => countries[c].people > 0)
    : kind === "map" ? list.filter(c => where === "001" ? countries[c].in.some(p => mapOf(p).fit.has(c)) : mapOf(where).fit.has(c)) : kind === "shape" ? list.filter(c => countries[c].state && world.has(c) && shapeOf(c).points > 24) : list;
};
// Three others, first from the same part of the world, so that it is not too easy
const others = (code, list, count = 3) => { const near = c => countries[c].in.some(p => countries[code].in.includes(p)), all = mix(list.filter(c => !alike(c, code))); const out = []; for (const c of [...all.filter(near), ...all.filter(c => !near(c))]) if (out.length < count && !out.some(o => alike(o, c))) out.push(c); return out };
const question = (kind, about, where, all) => {
  const code = about.slice(0, 2), wide = here("001", all);
  if (kind === "map") return {kind, about, code, part: homeOf(code, where)};
  if (kind === "people") {
    const mine = countries[code].people, list = pool("people", where, all).filter(c => c !== code), ratio = c => { const r = countries[c].people / mine; return r > 1 ? r : 1 / r };
    const other = mix(list.filter(c => ratio(c) > 1.15 && ratio(c) < 6))[0] || mix(list.filter(c => ratio(c) > 1.15))[0];
    return {kind, about, code: countries[other].people > mine ? other : code, answers: mix([code, other])};
  }
  const list = kind === "capital" ? pool("capital", "001", all) : kind === "region" ? here("001", false) : kind === "shape" ? here("001", false) : wide;
  return {kind, about, code, answers: mix([code, ...others(code, list)])};
};

// ---- The game being played
let game = null;
const key = (kind, where, all) => `${kind} ${where}${all ? " all" : ""}`;
async function start(kind) {
  const daily = kind === "daily", where = daily ? "001" : saved.where, all = !daily && !!saved.all;
  try { if (daily || kind === "shape" || kind === "map") await borders() } catch { $("note").textContent = T.offline; return }
  // The flags first: without them a browser shows letters, and those would be the answer
  $("games").inert = true;
  await Promise.all([flagOf("PT"), ...(daily || kind === "region" ? [flagOf("US-CA")] : [])].map(t => document.fonts.load('20px "Flags Revamp"', t))).catch(() => {});
  $("games").inert = false;
  random = daily ? seeded(today) : Math.random;
  let asked;
  if (daily) { const used = new Set(); asked = mix([...KINDS, ...mix(KINDS).slice(0, ROUND - KINDS.length)]).map(k => { const about = mix(pool(k, "001", false)).find(c => !used.has(c.slice(0, 2))); used.add(about.slice(0, 2)); return [k, about] }) }
  else {
    const list = mix(pool(kind, where, all)), turn = new Map();
    if (kind === "region") { const next = new Map(); for (const r of list) { const c = r.slice(0, 2); next.set(r, turn.get(c) || 0); turn.set(c, (turn.get(c) || 0) + 1) } list.sort((a, b) => next.get(a) - next.get(b)) }  // a country with many regions does not take every question
    asked = mix(list.slice(0, ROUND)).map(c => [kind, c]);
    if (asked.length < 4) { $("note").textContent = T.few; return }
  }
  game = {kind, where, all, at: 0, results: [], questions: asked.map(([k, about]) => question(k, about, where, all))};
  show(); scrollTo(0, 0);
}
function show() {
  const on = !!game, over = on && game.at >= game.questions.length;
  document.body.classList.toggle("playing", on);
  $("start").hidden = $("games").hidden = on; $("play").hidden = !on || over; $("end").hidden = !over;
  if (!on) return menu(); if (over) return finish();
  const q = game.questions[game.at], [, , ask] = T[q.kind], {kind, about, code} = q;
  $("dots").innerHTML = game.questions.map((_, i) => `<span class="${i < game.at ? game.results[i] ? "yes" : "no" : i === game.at ? "now" : ""}"></span>`).join(""); $("dots").setAttribute("aria-label", `${game.at + 1} / ${game.questions.length}`);
  $("score").textContent = `${game.at + 1}/${game.questions.length}`;
  const subject = kind === "flag" || kind === "region" ? flag(about, "big", true) : kind === "shape" ? outline(code, "shape") : kind === "people" ? "" : `<p class="about">${kind === "find" ? "" : flag(code)}${esc(name(code))}</p>`;
  $("play").classList.remove("told"); $("ask").innerHTML = `<h2 tabindex="-1">${esc(ask)}</h2>${subject}`;
  $("answers").style.display = kind === "map" ? "block" : "";
  if (kind === "map") { const {height, paths} = mapOf(q.part); $("answers").innerHTML = `<svg id="map" class="open" viewBox="0 0 800 ${height}" role="group">${paths.map(([c, d]) => `<path data-a="${c}" tabindex="-1" d="${d}"/>`).join("")}</svg>` }
  else $("answers").innerHTML = q.answers.map(c => `<button data-a="${c}"${kind === "find" ? ` aria-label="${esc(q.answers.indexOf(c) + 1)}"` : ""}>${kind === "find" ? flag(c, "", true) : kind === "people" ? flag(c) + esc(name(c)) : esc(kind === "capital" ? capitalOf(c) : name(c))}</button>`).join("");
  dress($("play")); $("told").textContent = ""; $("next").hidden = true; $("ask").firstChild.focus({preventScroll: true});
}
function answer(chosen) {
  const q = game?.questions[game.at]; if (!q || q.done || !chosen) return;
  q.done = true; const good = chosen === q.code, {kind, code} = q; game.results.push(good);
  for (const b of $("answers").querySelectorAll("[data-a]")) {
    const c = b.dataset.a; if (c === code) b.classList.add("yes"); else if (c === chosen) b.classList.add("no");
    if (b.tagName !== "BUTTON") continue; b.setAttribute("aria-disabled", true);
    if (kind === "people") b.insertAdjacentHTML("beforeend", `<small>${countries[c].people.toLocaleString(LANG)}</small>`);
    if (kind === "find" || kind === "capital") b.insertAdjacentHTML("beforeend", `<small>${esc(name(c))}</small>`);
  }
  $("play").classList.add("told"); $("map")?.classList.remove("open");
  $("dots").children[game.at].className = good ? "yes" : "no";
  const is = kind === "capital" ? capitalOf(code) : name(code), more = kind === "region" ? `${name(q.about)}, ${name(code)}` : kind === "shape" ? `${flagOf(code)} ${name(code)}` : kind === "map" && !good && world.has(chosen) ? fill(T.that, name(chosen)) : "";
  $("told").innerHTML = esc(good ? T.right : fill(T.wrong, is)) + (more ? `<small>${esc(more)}</small>` : "");
  $("next").hidden = false; $("next").focus({preventScroll: true});
  const r = $("after").getBoundingClientRect(); if (r.bottom > innerHeight) scrollBy({top: r.bottom - innerHeight + 12});
}
const onward = () => { if (!game?.questions[game.at]?.done) return; game.at++; show(); if (scrollY > 200) scrollTo(0, 0) };
const title = g => T[g.kind][0] + (g.kind === "daily" ? ` ${today}` : g.where === "001" ? "" : ` · ${name(g.where)}`);
function finish() {
  const right = game.results.filter(Boolean).length, of = game.results.length, squares = game.results.map(r => r ? "🟩" : "🟥").join("");
  if (!game.kept) { game.kept = true; if (game.kind === "daily") { if (saved.day?.on !== today) saved.day = {on: today, right, of} } else { const k = key(game.kind, game.where, game.all), best = saved.best[k]; if (!best || right / of > best[0] / best[1]) saved.best[k] = [right, of] } keep() }
  const missed = game.questions.filter((_, i) => !game.results[i]);
  $("end").innerHTML = `<h2 tabindex="-1">${esc(title(game))}</h2><p class="sum">${right}/${of}</p><p class="squares" aria-hidden="true">${squares}</p><p>${esc(T.praise[right === of ? 3 : right >= of * .75 ? 2 : right >= of * .5 ? 1 : 0])}</p>
<div class="actions">${game.kind === "daily" ? "" : `<button class="pill" id="again">${esc(T.again)}</button>`}<button class="pill line" id="share">${esc(T.share)}</button><button class="pill line" id="back">${esc(T.others)}</button></div>
${missed.length ? `<h3>${esc(T.missed)}</h3><ul id="missed">${missed.map(({kind, about, code}) => `<li>${flag(kind === "region" ? about : code)}${esc(name(kind === "region" ? about : code))}<small>${esc(kind === "region" ? name(code) : kind === "capital" ? capitalOf(code) : kind === "people" ? countries[code].people.toLocaleString(LANG) : "")}</small></li>`).join("")}</ul>` : ""}`;
  dress($("end")); $("end").firstChild.focus({preventScroll: true});
  if ($("again")) $("again").onclick = () => start(game.kind);
  $("back").onclick = leave;
  $("share").onclick = async () => {
    const text = `Flags Revamp · ${title(game)}\n${squares} ${right}/${of}\n${location.protocol === "file:" ? "" : location.href.split("#")[0]}`.trim(); let done = false;
    try { await navigator.clipboard.writeText(text); done = true } catch { const a = document.createElement("textarea"); a.value = text; a.style.cssText = "position:fixed;opacity:0"; document.body.append(a); a.select(); try { done = document.execCommand("copy") } catch {} a.remove() }
    if (done) $("share").textContent = T.copied;
  };
}
const leave = () => { const kind = game?.kind; game = null; show(); scrollTo(0, 0); $("games").querySelector(`[data-g=${kind}]`)?.focus({preventScroll: true}) };

// ---- The start: where, and which game
const SIGNS = {daily: "📅", flag: "🇧🇷", find: "🔎", capital: "🏛️", map: "🗺️", people: "👥", region: flagOf("US-CA")}, ITALY = "M8 6L22 2L34 7L31 12L27 13L29 20L37 30L46 36L44 39L40 37L39 44L36 48L36 41L31 35L22 27L17 18L10 16Z M26 45L35 46L33 52L26 48Z M12 29L16 28L16 38L12 38Z";
function menu() {
  $("where").innerHTML = WHERE.map(w => `<button data-w="${w}" aria-pressed="${w === saved.where}">${esc(name(w))}</button>`).join("") + `<label><input id="all" type="checkbox"${saved.all ? " checked" : ""}> ${esc(T.territories)}</label>`;
  $("games").innerHTML = ["daily", ...KINDS].map(k => {
    const day = saved.day?.on === today && saved.day, best = saved.best[key(k, saved.where, saved.all)], [head, text] = T[k];
    return `<button class="game" data-g="${k}">${k === "shape" ? `<svg viewBox="0 0 54 54" aria-hidden="true"><path d="${ITALY}"/></svg>` : `<i aria-hidden="true">${SIGNS[k]}</i>`}<b>${esc(head)}</b><span>${esc(text)}</span>${k === "daily" ? day ? `<small>${esc(fill(T.done, day.right, day.of))}</small>` : "" : best ? `<small>${esc(fill(T.best, ...best))}</small>` : ""}</button>`;
  }).join("") + '<p id="note" role="status" style="grid-column:1/-1"></p>';
}
$("where").onclick = e => { const w = e.target.dataset.w; if (!w) return; saved.where = w; keep(); menu(); $("where").querySelector(`[data-w="${w}"]`).focus() };
$("where").onchange = e => { saved.all = e.target.checked; keep(); menu(); $("all").focus() };
$("games").onclick = e => { const b = e.target.closest("[data-g]"); if (b) start(b.dataset.g) };
// A tap in the sea or on a tiny country counts for the land right beside it
$("answers").onclick = e => {
  let hit = e.target.closest("[data-a]")?.dataset.a;
  if (!hit && $("map")) for (let r = 4; r <= 12 && !hit; r += 4) for (let a = 0; a < 8 && !hit; a++) hit = document.elementFromPoint(e.clientX + r * Math.cos(a * Math.PI / 4), e.clientY + r * Math.sin(a * Math.PI / 4))?.closest("#map [data-a]")?.dataset.a;
  answer(hit);
};
$("next").onclick = onward; $("leave").onclick = leave;
addEventListener("keydown", e => {
  if (!game || e.ctrlKey || e.metaKey || e.altKey) return;
  if (/^[1-4]$/.test(e.key)) $("answers").querySelectorAll("button")[e.key - 1]?.click(); else if (e.key === "Escape" && !document.querySelector(".languages").open) leave();
});
globalThis.GAMES = {flag, dress, start, answer, state: () => game, pool, mapOf, borders};
menu();
}
