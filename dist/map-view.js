// The map of map.html: the world, its countries, their parts and the towns in them. TREE (atlas/tree.js) has every place, NAMES their
// names and T the page's texts; the borders come from atlas/, one file for the world and one for each country with parts.
{
const $ = id => document.getElementById(id), canvas = $("canvas"), face = canvas.getContext("2d"), lang = document.documentElement.lang;
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`), plain = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[-’']/g, " ");
const still = matchMedia("(prefers-reduced-motion:reduce)"), dark = matchMedia("(prefers-color-scheme:dark)");
const {cell: CELL, columns: COLUMNS} = TREE, sort = new Intl.Collator(lang).compare, RAD = Math.PI / 180, R = 6371.007, WORLD = "001", ROUND = 2 * Math.PI * 6371.007, EAST = -168 * Math.PI / 180 * 6371.007;

let ctx = document.createElement("canvas").getContext("2d");  // what is painted on, out of sight: see Drawing

// ---- The places
const places = new Map();
for (const [code, up, name, today = ""] of TREE.tree) {
  const own = name || NAMES[code];
  places.set(code, {code, up, name: NAMES[code] || own, today, kids: [], land: [], plain: plain(`${NAMES[code] || own} ${name || ""} ${today}`)});
}
// Old and new are kept apart: a country that was a colony has a second place, "AO~", for the land as it was until that year. The towns
// with their arms of those days are parts of that one, never of today's country.
const PAST = "past";
for (const [code, year] of Object.entries(TREE.past)) {
  const now = places.get(code), name = T.until.replace("{}", code === "IN" ? T.india : now.name).replace("{}", year), old = {code: `${code}~`, up: "", name, today: "", kids: [], land: [], plain: plain(name), now, year, scattered: code === "IN"};
  places.set(old.code, old); now.old = old; TREE.flags[old.code] = TREE.flags.PT; TREE.wears[old.code] = "PT";  // the flag that flew there
}
// The timeline: whose flag flew where in each year since 3000 BC. The states have their borders of the time, from atlas/history.js and, before
// 1640, history-old.js (see history_borders.py). A state is plain where no flag of its is known or drawn. The lands of Portugal overseas are shown with their towns in
// the years when those had arms, from about 1935 on: before, their lands are states like the others
const COLONIAL = {};
TREE.within[PAST] = Object.keys(TREE.past).map(c => `${c}~`);
for (const p of places.values()) if (p.up) places.get(p.up).kids.push(p);
// The parishes of Portugal, 3,259 of them, come later: their names for a search, their borders by district when a municipality opens.
// So do the municipalities of the Catalan and Basque lands, "XL.08019", when their comarca opens
const inner = p => p.view || !p.code ? 0 : TREE.inner[p.code] || 0, localOf = p => !TREE.lands[p.code.slice(0, 2)] ? p.code.slice(0, 5) : p.code[2] === "-" ? p.code : p.up, count = p => p.kids.length || inner(p);
const addParish = (code, name, up = code.slice(0, 7)) => { if (!places.has(code)) { const p = {code, up, name, today: "", kids: [], land: [], plain: plain(name)}; places.set(code, p); places.get(p.up).kids.push(p) } };
const order = [WORLD, "150", "002", "142", "019", "009", PAST];
const views = Object.fromEntries(order.map(code => [code, {code, up: "", view: true, name: NAMES[code] || T.past, kids: (TREE.within[code] || [...places.keys()].filter(c => !places.get(c).up && !TREE.lands[c] && !places.get(c).now && !places.get(c).twin)).map(c => places.get(c))}]));
const find = code => places.get(code) || views[code];
const isTown = p => p.code.length > 6 && p.code[2] === "-";
const country = p => { while (p.up) p = places.get(p.up); return p };
const path = p => { const out = [p]; while (p.up) out.unshift(p = places.get(p.up)); return out };
const flagged = p => p.code in TREE.flags;
const apart = new Set(TREE.apart);  // flags in a font of their own, Flags Revamp Regions: a page fetches one country of it
const tag = text => "\u{1f3f4}" + [...text.toLowerCase()].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join("") + "\u{e007f}";
const worn = code => TREE.wears[code] || code;  // the claims to Antarctica have the flag of their country, or of its province there
for (const [code, flag] of Object.entries(TREE.wears)) { TREE.flags[code] = TREE.flags[flag]; if (apart.has(flag)) apart.add(code) }
const sequence = code => TREE.wears[code] ? sequence(worn(code)) : code.endsWith("~") ? sequence("PT") : code.length === 2 ? [...code].map(c => String.fromCodePoint(0x1F1A5 + c.charCodeAt())).join("") : tag(code.replace("-", ""));

// ---- Borders: a file at a time, in degrees
const files = new Map(), waiting = new Map(), sheets = {}, states = [];  // the states of the timeline, when it is first opened
let facts = null;
const armsOn = name => { if (!sheets[name]) { const image = sheets[name] = new Image(); image.onload = () => redraw(); packed(name).then(b => { image.src = b ? URL.createObjectURL(new Blob([b], {type: "image/webp"})) : name }, () => delete sheets[name]) } return sheets[name] };
globalThis.ATLAS = {got(name, data) {
  const lines = data.arcs.map(a => { let x = 0, y = 0; const out = []; for (let i = 0; i < a.length; i += 2) out.push([(x += a[i]) / data.per, (y += a[i + 1]) / data.per]); return out });
  const file = {name, lines, land: [], sheet: data.sheet};
  if (/^(PT|XL|XB)-/.test(name)) for (const row of data.parts) addParish(row[0], row.pop(), row[1]);
  for (const [code, up, polygons, mid, cloth, cell, source, capital] of data.parts) {
    const part = {file, polygons, mid, fit: cell === undefined ? cloth : null, cloth: cell === undefined ? null : cloth, cell, source, capital};
    const p = places.get(code), around = places.get(up || name.replace("-past", "~"));
    if (code) { p[name === "world" ? "world" : "part"] = part; if (name === "world" && p.old) p.old.world = {...part, fit: null} } else { file.land.push(part); if (name !== "world") around.land.push(part) }
  }
  files.set(name, file);
}, history(data) {
  const lines = data.arcs.map(a => { let x = 0, y = 0; const out = []; for (let i = 0; i < a.length; i += 2) out.push([(x += a[i]) / data.per, (y += a[i + 1]) / data.per]); return out });
  const file = {name: data.name, lines, land: []}, language = Math.max(0, ["en", "pt", "pt-BR", "es", "ca", "eu"].indexOf(lang));
  for (const [first, last, names, spans, like, polygons, mid] of data.states) {
    const code = `H${states.length}~`, name = names[language] ?? names[0];
    states.push({code, up: "", name, today: "", twin: true, state: {first, last, spans}, like: like || code, kids: [], land: [], plain: plain(`${name} ${names[0]}`), world: {file, polygons, mid, fit: null}});
    places.set(code, states.at(-1)); TREE.within[PAST].push(code);
  }
  Object.assign(COLONIAL, data.arms);
  files.set(data.name, file);
}, facts(all) { facts = all; files.set("facts", {}) }, parishes(all) { for (const [up, list] of Object.entries(all)) for (const [end, name] of list) addParish(end[2] === "." ? end : up + end, name, up); files.set("parishes", {}) }};
const load = name => {
  if (files.has(name)) return Promise.resolve();
  if (!waiting.has(name)) waiting.set(name, new Promise((done, failed) => {
    const s = document.createElement("script"), gone = () => { waiting.delete(name); s.remove(); failed(Error(name)) };
    packed(`atlas/${name}.js`).then(text => {
      if (text) { s.textContent = text; document.head.append(s); done() } else { s.src = `atlas/${name}.js`; s.onload = done; s.onerror = gone; document.head.append(s) }
    }).catch(gone);
  }));
  return waiting.get(name);
};
const fileOf = p => { const {now, code} = country(p); return now ? `${now.code}-past` : code }, hasFile = p => TREE.files.includes(fileOf(p));
const ready = p => (p.kids.length || p.land.length) && files.has(inner(p) ? localOf(p) : fileOf(p));

// ---- Projections, both of true areas: Equal Earth for the world, and Lambert's from the middle of what is open
const equalEarth = ([lon, lat]) => {
  const a = [1.340264, -.081106, .000893, .003796], m = Math.sqrt(3) / 2, t = Math.asin(m * Math.sin(lat * RAD)), t2 = t * t, t6 = t2 ** 3;
  return [R * lon * RAD * Math.cos(t) / (m * (a[0] + 3 * a[1] * t2 + t6 * (7 * a[2] + 9 * a[3] * t2))), -R * t * (a[0] + a[1] * t2 + t6 * (a[2] + a[3] * t2))];
};
const lambert = (lon0, lat0, dx = 0, dy = 0) => {
  const s0 = Math.sin(lat0 * RAD), c0 = Math.cos(lat0 * RAD);
  const project = ([lon, lat], beyond) => {
    const l = (lon - lon0) * RAD, s = Math.sin(lat * RAD), c = Math.cos(lat * RAD), near = s0 * s + c0 * c * Math.cos(l);
    if (near < -.5 && !beyond) return null;  // the other side of the world
    const k = R * Math.sqrt(2 / Math.max(.020, 1 + near));
    return [k * c * Math.sin(l) + dx, -k * (c0 * s - s0 * c * Math.cos(l)) + dy];
  };
  project.back = ([x, y]) => {  // from the map to degrees
    x -= dx; y = dy - y;
    const far = Math.hypot(x, y) || 1e-9, a = 2 * Math.asin(Math.min(1, far / 2 / R)), s = Math.sin(a), c = Math.cos(a);
    return [lon0 + Math.atan2(x * s, far * c0 * c - y * s0 * s) / RAD, Math.asin(Math.max(-1, Math.min(1, c * s0 + y * s * c0 / far))) / RAD];
  };
  return project;
};
const ICE = "AQ", POLE = lambert(0, -90);  // Antarctica, as seen from below
// Islands far away are moved closer, at the same scale: what part of the world, and where its middle goes (km from the middle of the map)
const INSETS = {
  PT: {middle: [-8, 39.560], boxes: [[[-31.450, 39.300, -30.950, 39.800], [-254, -80]], [[-28.950, 38.330, -26.950, 39.130], [-224, 72]], [[-25.950, 36.860, -24.720, 38], [-216, 208]], [[-17.350, 32.330, -16.200, 33.180], [-120, 340]], [[-16.150, 29.980, -15.780, 30.220], [0, 340]]]},
  ES: {middle: [-3.700, 40], boxes: [[[-18.400, 27.450, -13.250, 29.550], [-330, 640]]]},
};
const sheetOf = ([lon, lat]) => [R * lon * RAD, -R * lat * RAD];  // the globe's skin: degrees as they are, wider towards the poles
sheetOf.back = ([x, y]) => [x / R / RAD, -y / R / RAD]; sheetOf.flat = true;
let sight = null;  // how the map looks at the world now: its projection, the box to show, and what is made for it
const boxOf = points => points.reduce((b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)], [1e9, 1e9, -1e9, -1e9]);
const join = boxes => boxOf(boxes.flatMap(b => [[b[0], b[1]], [b[2], b[3]]]));
const edgeOf = ([w, s, e, n], project) => boxOf(Array.from({length: 13}, (_, i) => i / 12).flatMap(t => [[w + (e - w) * t, s], [w + (e - w) * t, n], [w, s + (n - s) * t], [e, s + (n - s) * t]].map(project)).filter(Boolean));

function look(p) {
  const land = p.view ? null : fileOf(p), set = INSETS[land];
  if (p.code === WORLD || p.code === PAST) return {key: p.code, project: equalEarth, insets: []};
  if (p.code === ICE || p.up === ICE) return {key: ICE, project: POLE, insets: []};
  if (p.view) { const [w, s, e, n] = TREE.views[p.code]; return {key: p.code, project: lambert((w + e) / 2, (s + n) / 2), insets: []} }
  if (TREE.lands[land]) { const [w, s, e, n] = TREE.lands[land]; return {key: land, project: lambert((w + e) / 2, (s + n) / 2), insets: []} }
  if (set) return {key: land, project: lambert(...set.middle), insets: set.boxes.map(([box, [x, y]]) => {
    const project = lambert((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, x, y);
    return {box, project, frame: edgeOf(box, project)};
  })};
  const {polygons, file} = country(p).world, main = polygons.map(q => boxOf(q[0].flatMap(i => file.lines[i < 0 ? ~i : i]))).sort((a, b) => (b[2] - b[0]) * (b[3] - b[1]) - (a[2] - a[0]) * (a[3] - a[1]))[0];
  return {key: land, project: lambert((main[0] + main[2]) / 2, (main[1] + main[3]) / 2), insets: []};
}

// The shape of a part in this sight: its path, its outline, and groups of polygons that wear one flag together
function shapeOf(part) {
  const {made} = sight;
  if (made.has(part)) return made.get(part);
  const {lines} = part.file, own = part.file.name.replace(/-\d+$/, "") === sight.key, groups = [], beyond = new Set(), path = new Path2D(), outline = new Path2D();
  for (const polygon of part.polygons) {
    const start = lines[polygon[0][0] < 0 ? ~polygon[0][0] : polygon[0][0]][0];
    const inset = sight.insets.find(({box: b}) => start[0] >= b[0] && start[0] <= b[2] && start[1] >= b[1] && start[1] <= b[3]);
    if (inset && !own) continue;
    const project = (inset || sight).project, rings = [];
    let far = false;
    for (const ring of polygon) {
      const points = [];
      for (const [n, i] of ring.entries()) {
        const key = `${i < 0 ? ~i : i}${inset ? sight.insets.indexOf(inset) : ""}`, store = part.file.name + key + sight.key;
        let line = made.get(store);
        if (!line) made.set(store, line = lines[i < 0 ? ~i : i].map(project));
        if (line.includes(null)) { far = true; break }
        for (let j = n ? 1 : 0; j < line.length; j++) points.push(line[i < 0 ? line.length - 1 - j : j]);
      }
      if (far) break;
      rings.push(points);
    }
    if (far) continue;
    if (sight.project.flat && rings[0].every(q => q[0] < EAST)) { beyond.add(polygon); for (const [i, ring] of rings.entries()) rings[i] = ring.map(([x, y]) => [x + ROUND, y]) }
    const box = boxOf(rings[0]), shape = new Path2D();
    for (const points of rings) for (const p of [path, shape]) { points.forEach(([x, y], k) => k ? p.lineTo(x, y) : p.moveTo(x, y)); p.closePath() }
    const outer = rings[0], step = Math.ceil(outer.length / 150), n = outer.length;
    const long = (box[2] - box[0] + box[3] - box[1]) / 30, apiece = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) > long;  // the corners of straight borders count too
    groups.push({inset, box, shape, size: Math.hypot(box[2] - box[0], box[3] - box[1]), rings: [outer.filter((_, i) => i % step === 0 || apiece(outer[i], outer[(i + 1) % n]) || apiece(outer[i], outer[(i + n - 1) % n])), ...rings.slice(1).filter(q => { const b = boxOf(q); return b[2] - b[0] + b[3] - b[1] > long * 1.500 }).map(q => q.filter((_, i) => i % Math.ceil(q.length / 40) === 0))], area: Math.abs(outer.reduce((m, [x, y], i) => m + x * outer[(i + 1) % n][1] - outer[(i + 1) % n][0] * y, 0)) / 2});
  }
  // Islands join the nearest large land, or else each other; two large lands only if hardly any sea is between them
  groups.sort((a, b) => b.size - a.size);
  const most = groups[0]?.size || 0, apart = (a, b) => Math.hypot(Math.max(0, a[0] - b[2], b[0] - a[2]), Math.max(0, a[1] - b[3], b[1] - a[3])), found = groups.splice(0), large = q => q.size > most * .200;
  const each = part === places.get("PT")?.world;  // every island of the Azores and Madeira has a flag of its own
  for (const g of found) {
    const near = !each && groups.filter(q => q.inset === g.inset).map(q => [apart(g.box, q.box), q]).filter(([far, q]) => far < (large(g) && large(q) ? .030 : .060) * most).sort((a, b) => a[0] - b[0])[0]?.[1];
    if (near) { near.shape.addPath(g.shape); near.rings.push(...g.rings); near.area += g.area; near.reach = join([near.reach || near.box, g.box]) } else groups.push(g);
  }
  for (const g of groups) if (g.reach) g.box = g.reach;
  const spot = q => { const inset = own && sight.insets.find(({box: b}) => q[0] >= b[0] && q[0] <= b[2] && q[1] >= b[1] && q[1] <= b[3]); return (inset || sight).project(q) };
  const shape = {path, groups, box: groups.length ? join(groups.map(g => g.box)) : null, mid: groups.length ? spot(part.mid) : null, room: part.mid[2], fit: groups.length && part.fit && spot(part.fit) ? [...spot(part.fit), part.fit[2]] : null};
  // Its outline has no line where the world's map is cut, at 180 degrees and at the south pole
  if (shape.box) for (const polygon of part.polygons) for (const i of polygon.flat()) uses(outline, part.file, i, own, beyond.has(polygon) ? q => { const [x, y] = spot(q); return [x + ROUND, y] } : spot);
  shape.outline = outline;
  made.set(part, shape);
  return shape;
}
function uses(outline, file, i, own, spot) {
  const line = file.lines[i < 0 ? ~i : i];
  let pen = false;
  for (const [k, q] of line.entries()) {
    const cut = k && ((Math.abs(q[0]) > 179.980 && Math.abs(line[k - 1][0]) > 179.980) || (q[1] < -89 && line[k - 1][1] < -89)), at = spot(q);
    if (!at) { pen = false; continue }
    if (pen && !cut) outline.lineTo(...at); else outline.moveTo(...at);
    pen = true;
  }
}
// What is made of others: all their land, and the lines that only one of them has
const partsOf = p => p.part?.polygons.length ? [p.part] : [...p.kids.flatMap(partsOf), ...p.scattered ? [] : p.land];
function whole(p) {
  const part = p.scattered ? p.kids[0].part : p.part || p.world, exact = p.scattered || (!p.up && ready(p) && (!open.view || all));
  if (part?.polygons.length && !exact) return shapeOf(part);
  const key = `whole ${p.code}`, {made} = sight;
  if (made.has(key)) return made.get(key);
  const parts = partsOf(p);
  if (!parts.length) return {path: new Path2D(), outline: new Path2D(), groups: [], box: null, mid: null, room: 0, fit: null};  // its file is still on the way
  const found = parts.map(shapeOf).filter(s => s.box);
  const path = new Path2D(), outline = new Path2D(), count = new Map(), own = parts[0].file.name.replace(/-\d+$/, "") === sight.key;
  for (const s of found) path.addPath(s.path);
  for (const q of parts) for (const i of q.polygons.flat(2)) count.set(i < 0 ? ~i : i, (count.get(i < 0 ? ~i : i) || 0) + 1);
  const spot = q => { const inset = own && sight.insets.find(({box: b}) => q[0] >= b[0] && q[0] <= b[2] && q[1] >= b[1] && q[1] <= b[3]); return (inset || sight).project(q) };
  for (const [i, n] of count) if (n === 1) uses(outline, parts[0].file, i, own, spot);
  const groups = [];
  for (const s of found) for (const g of s.groups) groups.push({inset: g.inset, box: g.box, shape: g.shape, rings: g.rings, area: g.area, size: Math.hypot(g.box[2] - g.box[0], g.box[3] - g.box[1])});
  const shape = {path, outline, groups: [], box: join(found.map(s => s.box)), mid: part?.mid[2] ? spot(part.mid) : null, room: part?.mid[2] || 0, fit: part?.fit && spot(part.fit) ? [...spot(part.fit), part.fit[2]] : null};
  // one flag for each group of islands
  const boxes = (a, b) => a[0] - 25 < b[2] && b[0] - 25 < a[2] && a[1] - 25 < b[3] && b[1] - 25 < a[3];
  // Islands of their own are told apart by their coasts: the boxes around two of them can overlap
  const near = !APART.test(p.code) ? (a, b) => boxes(a.box, b.box) : (a, b) => { const by = Math.max(a.box[2] - a.box[0], b.box[2] - b.box[0]) * .040; return a.rings.some(q => q.some(([x, y]) => b.rings.some(r => r.some(([u, v]) => Math.hypot(x - u, y - v) < by)))) };
  for (const g of groups) {
    const mine = {inset: g.inset, shape: new Path2D(), box: g.box, rings: [...g.rings], area: g.area}; mine.shape.addPath(g.shape);
    for (let i; (i = shape.groups.findIndex(h => h.inset === mine.inset && near(mine, h))) >= 0;) { const [h] = shape.groups.splice(i, 1); mine.shape.addPath(h.shape); mine.rings.push(...h.rings); mine.area += h.area; mine.box = join([mine.box, h.box]) }
    shape.groups.push(mine);
  }
  made.set(key, shape);
  return shape;
}

// ---- What is open, and what is drawn of it
let open = views[WORLD], from = WORLD, all = false, chosen = null, over = null;
let at = {x: 0, y: 0, k: .02}, width = 0, height = 0, ratio = 1, moved = false, flight = 0, home = null;
const top = () => $("path").offsetHeight + ($("views").hidden ? 0 : $("views").offsetHeight + 8) + 16;
const fit = (b, pad = 14) => { const up = top(), k = Math.min((width - 2 * pad) / (b[2] - b[0]), (height - up - 2 * pad) / (b[3] - b[1])); return {k, x: width / 2 - k * (b[0] + b[2]) / 2, y: (height + up) / 2 - k * (b[1] + b[3]) / 2} };
const spare = [0, 0];  // how far beyond the screen is painted, too: nothing is missing while a finger moves the map
const visible = b => b && b[2] * at.k + at.x > -spare[0] && b[0] * at.k + at.x < width + spare[0] && b[3] * at.k + at.y > -spare[1] && b[1] * at.k + at.y < height + spare[1];
const across = b => Math.hypot(b[2] - b[0], b[3] - b[1]) * at.k;
// Everything at once: a place opens as soon as its parts have room
function unfold(p, out) {
  if (inner(p) && (open.code === "PT" || TREE.lands[open.code] || open.view)) return void out.shown.push(p);  // parishes only from a district on
  if (open.view && p.up === "PT") return void out.shown.push(p);  // beside the regions of other countries, Portugal shows its districts; its municipalities are on its own map
  const box = ready(p) && whole(p).box, rooms = p.kids.map(q => (q.part?.mid[2] || 0) * at.k).sort((a, b) => a - b);
  if (box && visible(box) && (!open.view || rooms[rooms.length >> 1] > .300)) { if (p.part?.polygons.length || !p.part) out.under.push(p); p.kids.forEach(q => unfold(q, out)); out.over.push(p) } else out.shown.push(p);
}
// With everything shown, a country gives way to its parts only where most of these have a flag of their own
const parted = p => hasFile(p) && (p.parted ??= p.now != null || p.up.length > 0 || p.kids.filter(q => flagged(q) || q.part?.cloth || q.kids.length).length * 2 > p.kids.length);
// A country with flags for only some of its parts keeps its own, and those parts wear theirs on top of it
const patchy = p => hasFile(p) && !parted(p) && p.kids.some(flagged);
function patch(p, out) {
  out.shown.push(p);
  const box = ready(p) && whole(p).box, rooms = p.kids.map(q => (q.part?.mid[2] || 0) * at.k).sort((a, b) => a - b);
  if (box && visible(box) && rooms[rooms.length >> 1] > .300) out.shown.push(...p.kids.filter(flagged));
}
function scene() {
  const out = {under: [], shown: [], over: [], muted: []};
  if (open.view) {
    const inside = new Set(open.kids);
    out.muted = open.code === WORLD ? [] : views[WORLD].kids.filter(p => !inside.has(p) && !(p.old && inside.has(p.old) && !p.old.scattered));
    for (const p of open.kids) all && parted(p) ? unfold(p, out) : all && patchy(p) ? patch(p, out) : out.shown.push(p);
  } else {
    out.muted = views[WORLD].kids.filter(p => p !== country(open) && p !== country(open).now);
    if (!ready(open)) out.shown.push(open);
    else for (const p of path(open)) {
      out.under.push(p);
      if (p === open) { for (const q of p.kids) all ? unfold(q, out) : out.shown.push(q); if (p.up) out.over.push(p); break }
      out.muted.push(...p.kids.filter(q => !path(open).includes(q)));
    }
  }
  return out;
}

// Flags as pictures, from the font, at the size that is needed
const LITTLE = (navigator.deviceMemory || 8) <= 4;  // a phone with 4 GB of memory or less
const pictures = new Map(), ROOM = LITTLE ? 5e6 : 16e6;  // in pixels of four bytes: 20 MB there, 64 MB elsewhere
let held = 0;
function picture(code, high) {
  const step = high > 260 ? 640 : high > 90 ? 260 : 90, key = code + step;
  const found = pictures.get(key);
  if (found) { pictures.delete(key); pictures.set(key, found); return found }  // the ones used longest ago go first
  const [x0, y0, x1, y1] = TREE.flags[code][0], size = step / (y1 - y0) * 1000, c = document.createElement("canvas"), x = c.getContext("2d");
  c.height = step; c.width = Math.round((x1 - x0) * size / 1000);
  x.fillStyle = code === "NP" ? "#dc143c" : "#fff"; x.fillRect(0, 0, c.width, c.height);
  const ready = apart.has(code) ? loaded.has(worn(code).slice(0, 2)) : sequence(code).startsWith("\u{1f3f4}") ? regionsReady || void wantRegions() : fontsReady;
  if (!ready && !apart.has(code)) return c;  // white until its font is here
  x.font = `${size}px ${apart.has(code) ? font(code) : '"Flags Revamp"'}`; x.fillStyle = "#000"; x.fillText(sequence(code), -x0 * size / 1000, y1 * size / 1000);
  if (ready) {
    pictures.set(key, c); held += c.width * c.height;
    for (const [k, old] of pictures) { if (held <= ROOM || old === c) break; held -= old.width * old.height; pictures.delete(k); old.width = 0 }
  }
  return c;
}
let fontsReady = false, regionsReady = false, regionsAsked = null;
const wantRegions = () => regionsAsked ||= document.fonts.load('20px "Flags Revamp"', tag("esct")).catch(() => {}).then(() => { regionsReady = true; redraw() });  // 1.3 MB, so only when the first is drawn
const wantFonts = async () => { await document.fonts.load('20px "Flags Revamp"', "\u{1f1f5}\u{1f1f9}").catch(() => {}); fontsReady = true; pictures.clear(); held = 0; redraw() };

// A flag is not stretched to its land: its cloth is woven anew in other proportions, and what is on it keeps its own (see flag_fit.py)
const ONE = {"AU-VIC": 1, "US-GA": 0, "US-NC": 0};  // from this charge on they stay together: the crown over the stars, a ring of stars
const designs = new Map(), pathOf = c => { const p = new Path2D(); for (let i = 0; i < c.length; i += 2) i ? p.lineTo(c[i], c[i + 1]) : p.moveTo(c[i], c[i + 1]); p.closePath(); return p };
function designOf(code) {
  if (designs.has(code)) return designs.get(code);
  const [size, kind, cloth, charges, main] = TREE.flags[code], sums = [0, 1].map(a => (cloth || []).flatMap(([, c]) => c.filter((_, i) => i % 2 === a)));
  const d = {W: size[2] - size[0], H: size[3] - size[1], kind: kind?.replace(/[+j]/, ""), jack: kind?.endsWith("j"), cross: kind?.endsWith("+"), cloth, main, stops: sums.map(v => [...new Set(v)].sort((a, b) => a - b).filter((x, i, all) => !i || x - all[i - 1] > 2)),
    charges: (charges || []).map(c => ({path: pathOf(c), box: boxOf(c.filter((_, i) => !(i % 2)).map((x, i) => [x, c[2 * i + 1]]))}))};
  if (ONE[code] != null) { const alone = d.charges.slice(0, ONE[code]), signs = d.charges.slice(ONE[code]), b = [0, 1, 2, 3].map(i => Math[i < 2 ? "min" : "max"](...signs.map(c => c.box[i]))); d.charges = [...alone, {box: b, path: pathOf([b[0], b[1], b[2], b[1], b[2], b[3], b[0], b[3]])}] }
  if (code === "SK") {  // the white rim of the shield is a gap in the stripes: stretched with them it grew fat, so the stripes are whole and the rim goes with the shield
    const stripe = (a, b) => [0, a, d.W, a, d.W, b, 0, b], rim = [272, 205, 654, 205, 654, 417, 651, 463, 639, 507, 619, 548, 591, 586, 548, 627, 505, 656, 462, 679, 394, 639, 357, 608, 333, 586, 307, 548, 287, 507, 276, 463, 272, 417];
    d.cloth = [[d.cloth[0][0], stripe(0, d.H)], [d.cloth[1][0], stripe(293, 586)], [d.cloth.at(-1)[0], stripe(585, d.H)]];
    d.charges = [{path: pathOf(rim), box: [272, 205, 654, 679]}];
    d.stops = [[0, d.W], [0, 293, 585, d.H]];
  }
  if (code === "CD") {  // the blue and the stripes go on beyond the flag, as far as the land reaches
    const [W, H] = [d.W, d.H], x0 = -W, x1 = 2 * W, band = (a, b) => [x0, a(x0), x1, a(x1), x1, b(x1), x0, b(x0)], line = (x, y) => v => y + (v - x) * m, m = -H * .755 / W * .997;
    d.cloth = [[d.cloth[0][0], [x0, -2 * H, x1, -2 * H, x1, 3 * H, x0, 3 * H]], [d.cloth[1][0], band(line(0, .750 * H, m), line(73, H, m))], [d.cloth[2][0], band(line(0, .800 * H, m), line(0, H, m))]];
  }
  if (code === "GB" || code === "GB-SCT") {  // the crosses go on beyond the flag, at their own angles
    const [W, H] = [d.W, d.H], far = 4 * W, unit = H / 30, turned = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
    const blue = d.cloth[0][0], white = d.cloth[1][0], red = d.cloth[2]?.[0];
    const arm = slope => (sx, sy, from, to) => { const m = Math.hypot(1, slope), x = sx / m, y = sy * slope / m, side = sx < 0 ? 1 : -1, nx = -y, ny = x, turn = Math.sign(ny) === side ? 1 : -1;  // a strip beside the middle of one arm
      return [[0, from], [far, from], [far, to], [0, to]].flatMap(([a, o]) => [W / 2 + x * a + nx * turn * o, H / 2 + y * a + ny * turn * o]) };
    const over = [-far, -far, W + far, -far, W + far, H + far, -far, H + far], bar = (w, h) => [W / 2 - w, H / 2 - h, W / 2 + w, H / 2 - h, W / 2 + w, H / 2 + h, W / 2 - w, H / 2 + h];
    d.sloped = slope => [[blue, over], ...turned.map(([x, y]) => [white, arm(slope)(x, y, -3 * unit, 3 * unit)]),  // as steep as the land is tall
      ...code !== "GB" ? [] : [...turned.map(([x, y]) => [red, arm(slope)(x, y, 0, 2 * unit)]),
        [white, bar(far, 5 * unit)], [white, bar(5 * unit, far)], [red, bar(far, 3 * unit)], [red, bar(3 * unit, far)]]];
    d.cloth = d.sloped(H / W);
    d.charges = [];
  }
  if (code === "NL-FR" || code === "TT") {  // and so do Friesland's stripes, and Trinidad's bands
    const [W, H] = [d.W, d.H], far = 3 * W;
    d.cloth = [[d.cloth[0][0], [-far, -far, W + far, -far, W + far, H + far, -far, H + far]], ...d.cloth.slice(1).map(([colour, c]) => {
      const q = c.flatMap((v, i) => i % 2 ? [] : [[v, c[i + 1]]]), [a, b] = q.map((v, i) => [v, q[(i + 1) % q.length]]).sort(([a, b], [e, f]) => Math.hypot(f[0] - e[0], f[1] - e[1]) - Math.hypot(b[0] - a[0], b[1] - a[1]))[0];
      const m = Math.hypot(b[0] - a[0], b[1] - a[1]), x = (b[0] - a[0]) / m, y = (b[1] - a[1]) / m, side = q.map(v => (v[1] - a[1]) * x - (v[0] - a[0]) * y), [low, high] = [Math.min(...side), Math.max(...side)];
      return [colour, [[-far, low], [far, low], [far, high], [-far, high]].flatMap(([t, o]) => [a[0] + x * t - y * o, a[1] + y * t + x * o])];
    })];
  }
  if (code === "NA") {  // the same for Namibia
    const [W, H] = [d.W, d.H], x0 = -W, x1 = 2 * W, m = -702 / 1053, line = (x, y) => v => y + (v - x) * m;
    const half = (a, y) => [x0, a(x0), x1, a(x1), x1, y, x0, y], band = (a, b) => [x0, a(x0), x1, a(x1), x1, b(x1), x0, b(x0)];
    d.cloth = [[d.cloth[0][0], [x0, -4 * H, x1, -4 * H, x1, 5 * H, x0, 5 * H]], [d.cloth[1][0], half(line(1053, 0), -4 * H)], [d.cloth[2][0], half(line(266, H), 5 * H)], [d.cloth[3][0], band(line(1121, 0), line(197, H))]];
  }
  if (code === "ZA") {  // the fields and the arms of the Y go on beyond the flag
    const [W, H] = [d.W, d.H], [, red, blue, green, gold, black] = d.cloth.map(([c]) => c), [white] = d.cloth[0];
    const far = 3 * H, mirror = c => c.map((v, i) => i % 2 ? H - v : v);
    const along = (x, y, m, v) => y + (v - x) * m, slope = 295 / 440;  // the diagonals of the Y, and where they end far off
    const upper = [-far, -far, 2 * W + far, -far, 2 * W + far, 295, 706, 295, 706 - (295 + far) / slope, -far];
    const middle = [159 - far / slope, -far, 684, 352, 2 * W + far, 352, 2 * W + far, H - 352, 684, H - 352, 159 - far / slope, H + far, -2 * far, H + far, -2 * far, -far];
    const triangle = (x, y, m) => [-W, along(x, y, -m, -W), x, y, -W, H - along(x, y, -m, -W)];
    d.cloth = [[white, [-2 * far, -far, 2 * W + far, -far, 2 * W + far, H + far, -2 * far, H + far]], [red, upper], [blue, mirror(upper)], [green, middle], [gold, triangle(500, H / 2, 333 / 500)], [black, triangle(391, H / 2, 263 / 391)]];
  }
  if (code === "GE") d.charges = [];  // a long low land has no room for the four small crosses
  if (code === "IT-88") d.cross = true;  // between four heads
  if (code === "IT-42" || code === "CH-VD") { d.main = 0; d.cross = false }
  designs.set(code, d);
  return d;
}
const bend = stops => v => { let i = 1; while (i < stops.length - 1 && v > stops[i][0]) i++; const [a, b] = stops[i - 1], [c, e] = stops[i]; return b + (v - a) * (e - b) / (c - a || 1) };
// Charges that would fall into the sea go to the nearest land under the same part of the cloth: how far each of them moves
function settle(d, g, fx, fy, u) {
  const [x0, y0, x1, y1] = g.box, cloth = d.cloth.map(([, c]) => { const p = new Path2D(); for (let i = 0; i < c.length; i += 2) p.lineTo(fx(c[i]), fy(c[i + 1])); p.closePath(); return p }), below = (x, y) => cloth.findLastIndex(p => ctx.isPointInPath(p, x, y));
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const placed = [], moves = d.charges.map(({box: b}, n) => {
    if (n === 0 && d.jack) {  // the Union Jack: upright in its corner and out to the coast, with the middle of its cross on land
      const big = Math.sqrt((fx(b[2]) - fx(0)) * (fy(b[3]) - fy(0)) / (b[2] * b[3])), a = b[2] / 2, c = b[3] / 2, x = fx(a), y = fy(c), W = x1 - x0, H = y1 - y0, N = 40;
      const land = [], share = (l, t, r, e) => { let on = 0, all = 0; for (let j = Math.max(0, t); j < Math.min(N, e); j++) for (let i = Math.max(0, l); i < Math.min(N, r); i++) { on += land[j * N + i]; all++ } return [on, all] };
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) land.push(g.inside(x0 + W * (i + .5) / N, y0 + H * (j + .5) / N) ? 1 : 0);
      const [on, all] = share(0, 0, 10, 6), square = on > .850 * all;  // land right into the corner: the field lies in it, as on the flag
      let best = null;
      for (let q = 24; q > 5; q--) for (let i = 2; i < N; i++) for (let j = 2; j < N; j++) {
        const k = big * q / 20, w = a * k, h = c * k, px = x0 + W * i / N, py = y0 + H * j / N, l = Math.round((px - w - x0) / W * N), r = Math.round((px + w - x0) / W * N), t = Math.round((py - h - y0) / H * N), e = Math.round((py + h - y0) / H * N);
        if (r > N + 2 || e > N + 2 || r - l < 2 || e - t < 2) continue;
        const [on] = share(l, t, r, e), cover = on / ((r - l) * (e - t)), beyond = (share(0, 0, l, e)[0] + share(l, 0, r, t)[0]) / (on || 1);
        const cost = (square ? 1.500 * Math.hypot((px - w - x0) / W, (py - h - y0) / H) : Math.hypot((px + w - fx(b[2])) / W, (py + h - fy(b[3])) / H)) + .800 * Math.abs(1 - q / 20) + 3 * Math.max(0, .680 - cover) + .700 * Math.min(1, beyond) + [[0, 0], [.300, 0], [-.300, 0], [0, .400], [0, -.400], [.920, .850], [.920, 0], [0, .900]].filter(([m, o]) => !g.inside(px + m * w, py + o * h)).length * .250;
        if (!best || cost < best[0]) best = [cost, px - x, py - y, k / u, px, py, w, h];
      }
      best ||= [0, 0, 0, big * .600 / u, x, y, a * big * .600, c * big * .600];
      g.jack = best.slice(4);
      return best.slice(1, 4);
    }
    const x = fx((b[0] + b[2]) / 2), y = fy((b[1] + b[3]) / 2), w = (b[2] - b[0]) * u * (d.cloth.length === 3 && d.kind === "free" && n === 0 && d.charges.length === 1 ? .480 : .400), h = (b[3] - b[1]) * u * .400;
    if ((b[2] - b[0]) * (b[3] - b[1]) < .010 * d.W * d.H) return [0, 0, 1];
    const [ax, ay] = d.cross && g.seat || [], quarter = (px, py, z) => ax != null && ((x > ax ? px - ax : ax - px) < w * z * .500 || (x > ax) !== (px > ax) || (y > ay) !== (py > ay)) ? 5 : 0;
    const own = below(x, y), cost = (px, py, z) => quarter(px, py, z) + Math.hypot(px - x, py - y) / Math.hypot(x1 - x0, y1 - y0) + (1 - z) * .500 + (g.jack && Math.abs(px - g.jack[0]) < g.jack[2] + w * z * 1.500 && Math.abs(py - g.jack[1]) < g.jack[3] + h * z * 1.500 ? .800 : 0) + placed.filter(([a, c, e]) => Math.hypot(px - a, py - c) < e + w * z * 1.250).length * .400 + [[0, 0], [-w, -h], [w, -h], [-w, h], [w, h], [0, -h * 1.150], [0, h * 1.150], [w * 1.150, 0], [-w * 1.150, 0]].filter(([a, c]) => !g.inside(px + a * z, py + c * z) || below(px + a * z, py + c * z) !== own).length * .250;
    let best = [cost(x, y, 1), 0, 0, 1];
    if (best[0]) for (const z of d.cross ? [1] : [1, .850]) for (let i = 1; i < 30; i++) for (let j = 1; j < 30; j++) { const px = x0 + (x1 - x0) * i / 30, py = y0 + (y1 - y0) * j / 30, c = cost(px, py, z); if (c < best[0] - .010) best = [c, px - x, py - y, z] }
    placed.push([x + best[1], y + best[2], w * best[3] * 1.250]);
    return best.slice(1);
  });
  // A sign that finds no room is left out: the map only has to be known at a glance, and the card shows the whole flag
  for (const [n, m] of moves.entries()) {
    const b = d.charges[n].box, w = (b[2] - b[0]) * u * m[2], h = (b[3] - b[1]) * u * m[2], x = fx((b[0] + b[2]) / 2) + m[0], y = fy((b[1] + b[3]) / 2) + m[1], far = Math.hypot(m[0] / (x1 - x0), m[1] / (y1 - y0));
    let on = 0; for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) on += g.inside(x + w * i / 7, y + h * j / 7) / 49;
    m[3] = !(n === 0 && d.jack) && w * h < .250 * d.W * d.H * u * u * m[2] ** 2 && (on < .450 || (far > .250 && on < .600) || (far > .300 && w * h < .015 * d.W * d.H * u * u));
  }
  ctx.restore();
  return moves;
}
const TURN = {CU: 20, NZ: -75};  // degrees, for a flag that leans with a long land; all others stand upright
// The place on the land for something of this size, as near as can be to where the flag has it
function seat(g, [x0, y0, x1, y1], [x, y], w, h, near = 1) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const around = [[0, 0], [-w, 0], [w, 0], [0, -h], [0, h], [-w * .700, -h * .700], [w * .700, -h * .700], [-w * .700, h * .700], [w * .700, h * .700]];
  const cost = (px, py) => near * Math.hypot((px - x) / (x1 - x0), (py - y) / (y1 - y0)) + around.filter(([a, b]) => !g.inside(px + a, py + b)).length * .120;
  let best = [cost(x, y), x, y];
  for (let i = 1; i < 40; i++) for (let j = 1; j < 40; j++) { const px = x0 + (x1 - x0) * i / 40, py = y0 + (y1 - y0) * j / 40, c = cost(px, py); if (c < best[0] - .010) best = [c, px, py] }
  ctx.restore();
  return best.slice(1);
}
// In the view of a part of the world, a country that goes on far beyond it wears its flag on the part that can be seen: Russia in Europe
function cutOf(g) {
  if (!open.view || open.code === WORLD || open.code === PAST || !home) return null;
  if (g.cut?.home !== home) {
    const f = [-home.x / home.k, (top() - home.y) / home.k, (width - home.x) / home.k, (height - home.y) / home.k], b = g.box, wide = f[2] - f[0], high = f[3] - f[1];
    const out = Math.max((f[0] - b[0]) / wide, (f[1] - b[1]) / high, (b[2] - f[2]) / wide, (b[3] - f[3]) / high);
    const seen = [];
    g.cut = {home, box: null, seen};
    if (out > .080) {
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (let i = 0; i <= 60; i++) for (let j = 0; j <= 60; j++) { const x = f[0] + wide * i / 60, y = f[1] + high * j / 60; if (ctx.isPointInPath(g.shape, x, y)) seen.push([x, y]) }
      ctx.restore();
      if (seen.length > 8) g.cut.box = boxOf(seen);
    }
  }
  return g.cut.box;
}
// The frame in which a flag is laid out. Its lines are straight, on the globe too, where they are the shortest ways. Only on lands as
// large as Russia across is along the parallels and down along the meridians, so that the flag bends. It may also be turned. `go` leads from the frame to the map, `back` from the map to the frame
const BENT = new Set(["RU", "AQ"]);
// On the globe alone: the flag runs with the parallels, as the long northern border of the United States does
const BALL = new Set(["US"]);
// A round emblem that is made small enough to lie whole within the land: Kyrgyzstan's sun
const WHOLE = new Set(["KG", "XH-A", "XH-B", "XH-C", "XH-E"]);
// A flag kept in its own shape in the middle of the land, its diagonal going on to the borders: DR Congo
const THROUGH = new Set(["CD", "NA", "GB", "GB-SCT", "NL-FR", "TT"]);  // the flag in its true shape in the middle of the land, and its fields on to the coast
// How wide the flag is beside the land, and how much taller than true
const SPREAD = {GB: [1.100, 1], "GB-SCT": [1.100, 1], "NL-FR": [1.050, 1]};
// Charges drawn larger than on the flag, to be seen on the map, and moved inland by so many of the flag's units: Namibia's sun
const BIG = {NA: [1.650, 165, -210], MZ: [.700], SU: [.550]};
// The hoist starts at the west coast half way up, so its triangle is in sight, and the flag keeps its shape, so both
// arms of the Y are alike: South Africa
const HOIST = new Set(["ZA"]);
function lay(land, angle, cut) {
  if (land.laid?.cut === cut && land.laid.angle === angle) return land.laid;
  const b = cut || land.box, mid = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], {project} = sight, [lon, lat] = project.back?.(mid) || [0, 90], round = Math.abs(lat) < 78 && (land.bent || project.flat), sin = Math.sin(lat * RAD), cos = Math.cos(lat * RAD);
  const wide = R * RAD * Math.cos(lat * RAD), high = R * RAD, clamp = (v, m) => Math.max(-m, Math.min(m, v)), c = Math.cos(angle), s = Math.sin(angle);
  const go = (x, y) => { const u = (x - mid[0]) * c - (y - mid[1]) * s, v = (x - mid[0]) * s + (y - mid[1]) * c;
    if (round && !land.bent) {
      const a = u / R, b = -v / R, k = Math.hypot(1, a, b), z = (sin + b * cos) / k;
      return project([lon + Math.atan2(a, cos - b * sin) / RAD, Math.asin(clamp(z, 1)) / RAD], true);
    }
    return round ? project([lon + clamp(u / wide, 170), clamp(lat - v / high, 89.500)], true) : [mid[0] + u, mid[1] + v] };
  const back = q => {
    let u = q[0] - mid[0], v = q[1] - mid[1];
    if (round && !land.bent) {
      const [a, e] = project.back(q), t = (a - lon) * RAD, p = e * RAD, near = Math.max(.150, sin * Math.sin(p) + cos * Math.cos(p) * Math.cos(t));
      u = R * Math.cos(p) * Math.sin(t) / near; v = -R * (cos * Math.sin(p) - sin * Math.cos(p) * Math.cos(t)) / near;
    } else if (round) { const [a, e] = project.back(q); u = ((a - lon + 540) % 360 - 180) * wide; v = (lat - e) * high }
    return [mid[0] + u * c + v * s, mid[1] - u * s + v * c];
  };
  const rings = land.rings.map(q => q.map(back)), box = boxOf(rings.flat());
  // Long tails, such as the Aleutians, do not count: the flag lies on the body of the land
  const body = [...box];
  for (const a of [0, 1]) {
    const from = box[1 - a], to = box[3 - a], n = 40, lengths = [], o = 1 - a;
    for (let i = 0; i < n; i++) {
      const v = from + (to - from) * (i + .5) / n, hits = [];
      for (const q of rings) q.forEach((c, k) => { const e = q[(k + 1) % q.length]; if (c[o] > v !== e[o] > v) hits.push(c[a] + (e[a] - c[a]) * (v - c[o]) / (e[o] - c[o])) });
      hits.sort((x, y) => x - y); let sum = 0; for (let k = 0; k + 1 < hits.length; k += 2) sum += hits[k + 1] - hits[k];
      lengths.push(sum);
    }
    const all = lengths.reduce((x, y) => x + y, 0), limit = [from, to];
    for (let i = 0, sum = 0; i < n; i++) { sum += lengths[i]; if (sum > all * .025) { limit[0] = from + (to - from) * i / n; break } }
    for (let i = n - 1, sum = 0; i >= 0; i--) { sum += lengths[i]; if (sum > all * .025) { limit[1] = from + (to - from) * (i + 1) / n; break } }
    if (all && (to - from) > 1.200 * (limit[1] - limit[0])) [body[o], body[o + 2]] = limit;
  }
  // Nor do islands beside one large land: Papua New Guinea
  const sizes = rings.map(q => Math.abs(q.reduce((m, [x, y], i) => m + x * q[(i + 1) % q.length][1] - q[(i + 1) % q.length][0] * y, 0))), most = sizes.indexOf(Math.max(...sizes));
  if (rings.length > 1 && sizes[most] > .780 * sizes.reduce((x, y) => x + y, 0)) boxOf(rings[most]).forEach((v, i) => { body[i] = i < 2 ? Math.max(body[i], v) : Math.min(body[i], v) });
  const tail = body.some((v, i) => v !== box[i]) ? body : null;
  return land.laid = {wide: project.flat ? 1 / Math.max(.050, Math.cos(lat * RAD)) : 1, cut, angle, go, back, box, cut0: cut ? boxOf(land.cut.seen.map(back)) : tail, inside: maskOf(rings, box)};
}
// Whether a point is on the land, from a small picture of it: thousands of questions, while a flag looks for its place
const small = document.createElement("canvas").getContext("2d", {willReadFrequently: true}), GRID = 128;
function maskOf(rings, [x0, y0, x1, y1]) {
  let mask = null;
  const kx = GRID / (x1 - x0), ky = GRID / (y1 - y0);
  return (x, y) => {
    if (!mask) {
      if (small.canvas.width !== GRID) small.canvas.width = small.canvas.height = GRID;
      small.clearRect(0, 0, GRID, GRID); small.beginPath();
      for (const q of rings) { q.forEach(([a, b], i) => i ? small.lineTo((a - x0) * kx, (b - y0) * ky) : small.moveTo((a - x0) * kx, (b - y0) * ky)); small.closePath() }
      small.fill("evenodd"); const {data} = small.getImageData(0, 0, GRID, GRID); mask = new Uint8Array(GRID * GRID); for (let i = 0; i < mask.length; i++) mask[i] = data[i * 4 + 3] > 127 ? 1 : 0;
    }
    const i = Math.floor((x - x0) * kx), j = Math.floor((y - y0) * ky);
    return i >= 0 && j >= 0 && i < GRID && j < GRID && mask[j * GRID + i] === 1;
  };
}
// Flags whose parts belong together are laid over the land as they are, almost without stretching, so that what is most of all
// the flag (left, top, right, bottom, of 100) is on land. Beyond the flag its edges go on. Then: the part inside a frame
const LAID = {
  "GB-BKM": [30, 10, 62, 92], "GB-NTT": [32, 22, 68, 84], "GB-OXF": [38, 26, 62, 72], "GB-STS": [38, 18, 62, 58], "GB-WIL": [40, 26, 66, 78], "GB-XBD": [22, 2, 78, 98], "GB-ABD": [18, 14, 82, 86], "GB-HEF": [28, 2, 72, 84], "GB-HRT": [28, 12, 72, 86], "GB-SOM": [26, 4, 74, 96],
  "MD-BS": [58, 4, 92, 96], "MD-CS": [6, 10, 46, 60], "GB-XSU": [6, 10, 60, 92], "GB-XBW": [20, 4, 80, 96], "GB-XCH": [12, 4, 88, 96], "FR-PDL": [12, 12, 88, 88],
  "NO-18": [10, 10, 90, 92], "AR-K": [28, 14, 72, 86, 3, 5, 97, 95], "AR-P": [54, 4, 88, 60], "AR-R": [2, 2, 60, 98], "AR-Z": [18, 16, 82, 98], "CL-LL": [2, 2, 48, 90], "CL-MA": [8, 4, 64, 92],
  "MY-10": [10, 0, 80, 100], "AR-S": [34, 8, 66, 92], "AR-V": [8, 0, 100, 92], "AL-12": [32, 14, 68, 74], "UA-35": [2, 4, 50, 96], "UA-51": [36, 20, 64, 80], "WF-UV": [2, 4, 92, 90], "AZ-BA": [34, 12, 66, 88], "LK-4": [22, 12, 78, 88, 6, 10, 94, 90], "UY-LA": [4, 6, 97, 96], "UY-SO": [1, 16, 99, 84], "GB-XSX": [13, 8, 85, 92], "GB-WOR": [22, 0, 78, 98], "TH-34": [16, 2, 84, 96], "CO-VAC": [6, 8, 94, 92, 5, 7, 95, 93], "AE-AZ": [2, 4, 96, 96], "RU-MAG": [4, 4, 90, 92], "EG-BNS": [28, 12, 72, 88],
  "KR-26": [28, 12, 72, 86], "KR-28": [26, 22, 74, 82], "KR-30": [22, 10, 78, 90], "KR-31": [20, 14, 80, 86], "KR-41": [18, 18, 82, 82], "KR-43": [28, 10, 72, 90], "KR-44": [20, 10, 80, 88],
  "KR-47": [18, 8, 82, 90], "KR-48": [22, 8, 78, 92], "KR-50": [10, 12, 92, 82], "DK-81": [8, 60, 96, 98], "DK-82": [12, 22, 88, 78], "DK-83": [8, 14, 94, 84], "FR-PDL": [2, 6, 94, 94], "HU-BE": [22, 6, 78, 92], "LR-BG": [8, 2, 90, 74], "LR-CM": [12, 34, 92, 74], "LR-GG": [2, 0, 90, 75], "LR-MG": [4, 0, 86, 76], "LR-RI": [14, 32, 94, 80], "MN-041": [30, 6, 70, 98], "MY-11": [30, 22, 70, 78, 9, 18, 91, 82],
  IR: [36, 30, 64, 70], BA: [12, 8, 96, 92], SI: [15, 8, 38, 70], PS: [0, 0, 52, 100], EH: [0, 0, 68, 100], KM: [0, 4, 46, 96], CV: [20, 24, 57, 100], BI: [22, 12, 78, 88],
  SZ: [12, 22, 88, 78], MW: [27, 0, 73, 66], GD: [0, 0, 100, 100], IO: [40, 6, 88, 94], DG: [40, 6, 88, 94], LK: [52, 16, 88, 84, 5, 9, 95, 91], ME: [30, 14, 70, 86, 4.500, 8, 95.500, 92], MV: [22, 20, 78, 80],
  "CA-PE": [6, 4, 90, 88, 0, 0, 92, 89], "CA-NS": [30, 20, 70, 80], "CA-NT": [28, 10, 72, 90], "US-AK": [10, 4, 90, 96],
  "US-MD": [10, 10, 90, 90], "IT-21": [10, 8, 90, 92, 4, 6, 96, 94], "NL-UT": [0, 0, 60, 100], "US-RI": [16, 12, 84, 90, 5, 6, 95, 94], "US-WV": [22, 12, 78, 90, 8, 13, 92, 87], "US-WY": [22, 20, 78, 80, 10, 14, 90, 86], "US-FL": [28, 16, 72, 84],
  "BR-PE": [22, 8, 78, 92], "BR-ES": [18, 34, 82, 66], "BR-RR": [24, 12, 76, 88], "BQ-SE": [18, 14, 82, 86, 4, 6, 96, 94], "GB-FLN": [6, 4, 94, 96], "GB-XCR": [6, 20, 94, 80], "GB-XCA": [0, 0, 80, 100],
  "GB-SRY": [0, 0, 100, 100], "GB-NBL": [0, 0, 100, 100], "PT-20": [0, 0, 76, 90], "ES-MC": [6, 6, 94, 94], "NL-ZE": [24, 2, 76, 98], "PK-JK": [0, 0, 100, 100],
};
const CUT = new Set(["PT-20", "PT-30", "CA-NL", "US-CA", "SE-G", "SE-Y", "XH-ESB"]);
const COVER = new Set(["BA", "IO", "DG", "PS", "US-MD", "NL-UT", "IT-21", "LK", "GB-NBL", "GB-SRY", "KM"]), PLAIN = new Set(["GD"]);  // cut sooner than going on beyond the edge; and those that go on in one colour
// Frames follow the coast: colour and width, in hundredths of the land's size, from the outside in
const FRAME = {"CO-VAC": [["#e4e4e4", 3]], "LK-4": [["#2b2bff", 4]], "AR-K": [["#ffd42a", 3]], "MY-11": [["#ffffff", 9]], "IT-21": [["#003f98", 4]], NP: [["#003893", 3]], LK: [["#ffbe29", 5]], ME: [["#d3ae3b", 4.500]], "US-RI": [["#ffc20e", 3]], "US-WV": [["#003f73", 4.500]], "CA-PE": [["#ffffff", 2.500], ["#dd4a45", 2.500, 1]], "US-WY": [["#c10e2c", 5], ["#ffffff", 2.500]], "BQ-SE": [["#dc241f", 3.500]]};
function overlay(p, d, land, g, box, seen) {
  const laid = LAID[p.code].map(v => v / 100), {W, H} = d, [a0, b0, a1, b1] = laid.length > 4 ? laid.slice(4) : [0, 0, 1, 1], w = (a1 - a0) * W, h = (b1 - b0) * H;
  const f = [(laid[0] - a0) * W, (laid[1] - b0) * H, (laid[2] - a0) * W, (laid[3] - b0) * H], [x0, y0, x1, y1] = box, LW = x1 - x0, LH = y1 - y0, N = 6;
  if (!g.over) {
    let best = null;
    const low = Math.min(LW / w, LH / h) * .700, high = Math.max(LW / w, LH / h);
    for (const q of [.780, .880, 1, 1.140, 1.280]) for (let e = 0; e <= 9; e++) {
      const v = low * (high / low) ** (e / 9), a = v * Math.sqrt(q), c = v / Math.sqrt(q), fw = (f[2] - f[0]) * a, fh = (f[3] - f[1]) * c;
      if (fw > LW * 1.150 || fh > LH * 1.150) continue;
      for (let i = 0; i <= 12; i++) for (let j = 0; j <= 12; j++) {
        const x = x0 + LW * i / 12 - fw * i / 12 - f[0] * a, y = y0 + LH * j / 12 - fh * j / 12 - f[1] * c;  // the flag's corner
        const l = Math.max(x, x0), t = Math.max(y, y0), on = Math.max(0, Math.min(x + w * a, x1) - l) * Math.max(0, Math.min(y + h * c, y1) - t);
        let cost = (COVER.has(p.code) ? 6 : .550) * (1 - on / (LW * LH)) + .450 * (1 - on / (w * a * h * c)) + .500 * Math.abs(Math.log(q)) + .100 * Math.hypot((x + w * a / 2 - (x0 + x1) / 2) / LW, (y + h * c / 2 - (y0 + y1) / 2) / LH);
        if (best && cost >= best[0]) continue;
        let out = 0;
        for (let m = 0; m <= N; m++) for (let n = 0; n <= N; n++) out += !g.inside(x + (f[0] + (f[2] - f[0]) * m / N) * a, y + (f[1] + (f[3] - f[1]) * n / N) * c);
        cost += 2.600 * out / (N + 1) ** 2;
        if (!best || cost < best[0]) best = [cost, x, y, a, c];
      }
    }
    g.over = best || [0, x0, y0, LW / w, LH / h];
  }
  const [, x, y, a, c] = g.over, image = picture(p.code, d.H * c * at.k * ratio), kx = image.width / W, ky = image.height / H, X = x + w * a / 2, Y = y + h * c / 2, [ax, ay] = g.go(X, Y), [bx, by] = g.go(X + 1, Y);
  const from = [a0 * W * kx, b0 * H * ky, w * kx, h * ky], far = Math.max(LW, LH) * 2, e = 1.500 / at.k / ratio, fw = w * a, fh = h * c;
  ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax)); ctx.scale(g.wide, 1); ctx.translate(-fw / 2, -fh / 2);
  const n = Math.max(2, Math.round(image.height / 100));  // a little inside, where the colours are pure
  const ux = fw / from[2], uy = fh / from[3], ex = e + ux, ey = e + uy;  // without the outermost pixels, which are half see-through
  const xs = [[from[0] + n, 1, -far, far + ex], [from[0] + 1, from[2] - 2, ux, fw - 2 * ux], [from[0] + from[2] - n - 1, 1, fw - ex, far]], ys = [[from[1] + n, 1, -far, far + ey], [from[1] + 1, from[3] - 2, uy, fh - 2 * uy], [from[1] + from[3] - n - 1, 1, fh - ey, far]];
  if (PLAIN.has(p.code)) { for (const [dx, dy, dw, dh] of [[-far, -far, 2 * far + fw, far + e], [-far, fh - e, 2 * far + fw, far], [-far, -e, far + e, fh + 2 * e], [fw - e, -e, far, fh + 2 * e]]) ctx.drawImage(image, from[0] + n, from[1] + n, 1, 1, dx, dy, dw, dh) }
  for (const [i, j] of PLAIN.has(p.code) ? [[1, 1]] : [[0, 0], [2, 0], [0, 2], [2, 2], [1, 0], [1, 2], [0, 1], [2, 1], [1, 1]]) { const [sx, sw, dx, dw] = xs[i], [sy, sh, dy, dh] = ys[j]; ctx.drawImage(image, sx, sy, sw, sh, dx, dy, dw, dh) }
  ctx.restore();
}
function frame(p, land, box) {
  const size = Math.min(Math.sqrt((box[2] - box[0]) * (box[3] - box[1])), (land.box[2] - land.box[0] + land.box[3] - land.box[1]) * .500) / 100;
  let deep = FRAME[p.code].reduce((m, [, w]) => m + w, 0);
  ctx.lineJoin = "round";
  const rows = [...FRAME[p.code]], dashed = rows.find(q => q[2]);
  if (dashed) { ctx.strokeStyle = rows[0][0]; ctx.lineWidth = rows[0][1] * size * 2; ctx.stroke(land.shape); ctx.strokeStyle = dashed[0]; ctx.setLineDash([7 * size, 5 * size]); ctx.stroke(land.shape); ctx.setLineDash([]); return }
  for (const [colour, w] of rows.reverse()) { ctx.strokeStyle = colour; ctx.lineWidth = deep * size * 2; ctx.stroke(land.shape); deep -= w }
}
// The colours of the cloth, as they lie on the map: long lines follow the bend, and the edges go a little beyond the coast
function clothOf(d, g, fx, fy) {
  const {W, H} = d, [x0, y0, x1, y1] = g.box, pad = Math.max(x1 - x0, y1 - y0) * .025, step = Math.max(x1 - x0, y1 - y0) / 30;
  const at = (x, y) => [fx(x) - (x < 1.500 ? pad : x > W - 1.500 ? -pad : 0), fy(y) - (y < 1.500 ? pad : y > H - 1.500 ? -pad : 0)];
  return d.cloth.map(([colour, c]) => {
    const path = new Path2D(), points = []; for (let i = 0; i < c.length; i += 2) points.push(at(c[i], c[i + 1]));
    points.forEach(([x, y], i) => { const [a, b] = points[(i + 1) % points.length], n = Math.min(60, Math.ceil(Math.hypot(a - x, b - y) / step)) || 1; for (let k = 0; k < n; k++) path.lineTo(...g.go(x + (a - x) * k / n, y + (b - y) * k / n)) });
    path.closePath();
    return [colour, path];
  });
}
// One flag goes on over all pieces of a land, islands and exclaves too; only what is far away has one of its own
// The Azores and Madeira: every island has a whole flag of its own, not a slice of one across the sea
const APART = /^PT-[23]0$/;
const FAR = {PT: 0, "PT-20": 0, "PT-30": 0, US: .020, FR: .300, NL: .300, NO: .300, EC: .300, CL: .300, CO: .300, KI: .100, GB: .600, "GB-FLN": .020, BS: .050, "US-AK": .020, FJ: .050, "XH-ESB": .300};
// A place of the timeline has the same land as its country, and wears the flag of the year: the rules for a land go by the first,
// those for a flag by the second
const landOf = p => p.like || (p.code.endsWith("~") ? p.code.slice(0, -1) : p.code), flagOf = p => p.code.endsWith("~") && TREE.wears[p.code] || p.code;
function groupsOf(p, s) {
  if (s.joined) return s.joined;
  const area = g => (g.box[2] - g.box[0]) * (g.box[3] - g.box[1]), left = [...s.groups].sort((a, b) => area(b) - area(a)), out = [], limit = p.state ? .030 : FAR[flagOf(p)] ?? FAR[landOf(p)] ?? .650;  // a state of the timeline has a flag on each of its lands
  while (left.length) {
    const [first] = left.splice(0, 1), most = Math.hypot(first.box[2] - first.box[0], first.box[3] - first.box[1]);
    let mine = first;
    for (let i; (i = left.findIndex(g => g.inset === mine.inset && Math.hypot(Math.max(0, mine.box[0] - g.box[2], g.box[0] - mine.box[2]), Math.max(0, mine.box[1] - g.box[3], g.box[1] - mine.box[3])) < limit * most)) >= 0;) {
      const [g] = left.splice(i, 1);
      if (mine === first) { mine = {...first, shape: new Path2D(), rings: [...first.rings]}; mine.shape.addPath(first.shape) }
      mine.shape.addPath(g.shape); mine.rings.push(...g.rings); mine.area += g.area; mine.box = join([mine.box, g.box]);
    }
    out.push(mine);
  }
  return s.joined = out;
}
// Where the main charge stands from left to right, if not in the middle: India's wheel on the main land, not between it and the far northeast
const SEAT = {IN: .400};
function wear(p, s) {
  const code = flagOf(p), at_ = landOf(p), d = designOf(code), {W, H, main} = d, groups = groupsOf(p, s);
  let largest = groups[0];
  for (const g of groups) if ((g.box[2] - g.box[0]) * (g.box[3] - g.box[1]) > (largest.box[2] - largest.box[0]) * (largest.box[3] - largest.box[1])) largest = g;
  for (const g of groups) g.bent = (BENT.has(at_) || sight.key === "globe" && BALL.has(at_)) && !cutOf(g);  // Russia in Europe: straight, on the part in view
  let angle = (TURN[at_] || 0) * Math.PI / 180;
  const part = largest && cutOf(largest);
  if (!angle && largest && (largest.upright == null || largest.of !== part))  // upright in the middle, and bent with the globe from there
    { const {go, box: a} = lay(largest, 0, null), b = part || a, q = go((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), e = go((b[0] + b[2]) / 2 + 1, (b[1] + b[3]) / 2); largest.upright = -Math.atan2(e[1] - q[1], e[0] - q[0]); largest.of = part }
  angle ||= largest?.upright || 0;
  if (sight.key === "ice" && p.up) angle += p.part.mid[0] * RAD;  // on the globe, north is up for each of them
  for (const land of groups) {
    if (!visible(land.box)) continue;
    if (across(land.box) < 9 && toneOf(code)) { ctx.fillStyle = toneOf(code); ctx.fill(land.shape); continue }
    ctx.save(); ctx.clip(land.shape);
    const seen = cutOf(land), g = lay(land, angle, seen), cut = g.cut0, [x0, y0, x1, y1] = cut || g.box, w = x1 - x0, h = y1 - y0, sx = w / W, sy = h / H;
    if (code === "PT" && land !== largest) {  // an island has the whole flag, right over it: not where the bent sheet would put it, far from the middle
      const [a, b, c, e] = land.box, across = Math.max((c - a) / W, (e - b) / H);
      ctx.drawImage(picture(code, H * across * at.k * ratio), (a + c - W * across) / 2, (b + e - H * across) / 2, W * across, H * across); ctx.restore(); continue;
    }
    if (CUT.has(code)) {  // as it is, hardly stretched, over all of the land
      const r = Math.max(.740, Math.min(1.350, sx / sy)), v = Math.max(sx / Math.sqrt(r), sy * Math.sqrt(r)), a = v * Math.sqrt(r), c = v / Math.sqrt(r), X = (x0 + x1) / 2, Y = (y0 + y1) / 2, [px, py] = g.go(X, Y), [qx, qy] = g.go(X + 1, Y);
      ctx.fillStyle = p.code === "PT-30" ? d.cloth[0][0] : "#fff"; ctx.fill(land.shape); ctx.translate(px, py); ctx.rotate(Math.atan2(qy - py, qx - px)); ctx.scale(g.wide, 1); ctx.drawImage(picture(code, H * c * at.k * ratio), -W * a / 2, -H * c / 2, W * a, H * c); ctx.restore(); continue;
    }
    if (LAID[code]) { overlay({code}, d, land, g, cut || g.box, seen); if (FRAME[code]) frame({code}, land, largest.box); ctx.restore(); continue }
    if (!d.cloth) {  // as it is, cut at the edges
      const b = seen || land.box, a = (b[2] - b[0]) / W, c = (b[3] - b[1]) / H, across = Math.max(a, c / 1.500), down = Math.max(c, a / 1.500);  // a little stretched sooner than cut
      ctx.drawImage(picture(code, H * down * at.k * ratio), b[0], (b[1] + b[3] - H * down) / 2, W * across, H * down); ctx.restore();
      continue;
    }
    // Stripes and fields keep their shares of the flag, and what is on them its size: it is cut at the coast sooner than made smaller
    let fx = v => x0 + v * sx, fy = v => y0 + v * sy, u = Math.sqrt(sx * sy), rigid = null;
    const loose = !main;
    if (d.cross && d.kind === "axis" && !main) {  // arms equally thick, and the fields go on to the edges
      const own = d.arms ||= d.stops.map((v, i) => { const inner = v.filter(q => q > 2 && q < [W, H][i] - 2); return inner.length ? [Math.min(...inner), Math.max(...inner)] : [[W, H][i] / 2, [W, H][i] / 2] });
      const mx = (own[0][0] + own[0][1]) / 2, my = (own[1][0] + own[1][1]) / 2, [cx, cy] = g.seat ||= seat(g, [x0, y0, x1, y1], [x0 + mx * sx, y0 + my * sy], H * u * .100, H * u * .100, 1);
      const stops = (c, [a, b], m, end, from, to) => bend([[0, Math.min(from, c - (m - a) * u - 1)], ...(b > a ? [[a, c - (m - a) * u], [b, c + (b - m) * u]] : [[m, c]]), [end, Math.max(to, c + (b - m) * u + 1)]]);
      fx = stops(cx, own[0], mx, W, x0, x1); fy = stops(cy, own[1], my, H, y0, y1);
    } else if (d.kind === "free" && !cut) {  // slanted lines: what does not fit is cut off sooner than squeezed
      const own = d.cloth.at(-1)?.[1].filter((_, i) => !(i % 2)) || [], most = d.cross ? 3 : d.cloth.length === 2 && !d.charges.length && Math.min(...own) > 2 ? 9 : 1.500, tall = sy / sx > most ? sy / most : sx, flat = sx / sy > most ? sx / most : sy;
      d.hoist ??= d.cloth.some(([, c]) => { const px = c.filter((_, i) => !(i % 2)), py = c.filter((_, i) => i % 2); return Math.min(...px) < 2 && Math.max(...px) < W * .750 && Math.max(...py) - Math.min(...py) > H * .500 });
      const left = d.hoist ? x0 : (x0 + x1 - W * tall) / 2, up = (y0 + y1 - H * flat) / 2;
      fx = v => left + v * tall; fy = v => up + v * flat; u = Math.sqrt(tall * flat);
    }
    if (THROUGH.has(at_)) {
      const [cx, cy] = g.heart ||= (() => { let n = 0, a = 0, b = 0; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); for (let i = 0; i < 40; i++) for (let j = 0; j < 40; j++) { const x = x0 + w * (i + .5) / 40, y = y0 + h * (j + .5) / 40; if (g.inside(x, y)) { n++; a += x; b += y } } ctx.restore(); return n ? [a / n, b / n] : [(x0 + x1) / 2, (y0 + y1) / 2] })();
      const [wide, tall] = SPREAD[at_] || [], k = wide ? Math.min(w / W * wide, h / H) : Math.min(w / W, h / H) * .920, down = k * (tall || 1);  // the true shape of the flag, so the star is in its corner and not stretched away
      fx = v => cx + (v - W / 2) * k; fy = v => cy + (v - H / 2) * down; u = k;
    }
    if (HOIST.has(at_)) {
      const west = g.west ??= (() => { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); let i = 0; while (i < 60 && !g.inside(x0 + w * (i + .5) / 60, y0 + h * .600)) i++; ctx.restore(); return i < 60 ? x0 + w * i / 60 : x0 })();
      const k = (x1 - west) / W;
      fx = v => west + v * k; fy = v => y0 + h * .600 + (v - H / 2) * k; u = k;
    }
    if (main) {  // the main charge in its place, or a little beside it if most of it would lie in the sea
      const mx = (main[0] + main[2]) / 2, my = (main[1] + main[3]) / 2, mw = (main[2] - main[0]) * u / 2, mh = (main[3] - main[1]) * u / 2;
      g.seat ||= SEAT[at_] && !seen ? [x0 + w * SEAT[at_], fy(my)] : (() => {
        const on = (x, y) => { let n = 0; for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) n += g.inside(x + mw * i / 3.500, y + mh * j / 3.500); return n / 49 }, from = [fx(mx), fy(my)];
        let best = [Math.max(0, .720 - on(...from)) * 1.500, ...from];
        if (best[0]) for (let i = 1; i < 30; i++) for (let j = 1; j < 30; j++) { const x = x0 + w * i / 30, y = y0 + h * j / 30, c = Math.hypot((x - from[0]) / w, (y - from[1]) / h) + Math.max(0, .720 - on(x, y)) * 1.500; if (c < best[0] - .010) best = [c, x, y] }
        return best.slice(1);
      })();
      rigid = [mx, my, ...g.seat];
      if (WHOLE.has(code)) {
        const [at0, at1, share] = g.whole ||= (() => {
          ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
          const R0 = Math.max(main[2] - main[0], main[3] - main[1]) * u / 2;
          let found = [x0 + w / 2, y0 + h / 2, .300];
          for (let share = 1; share > .350; share -= .050) {
            const r = R0 * share * 1.060, clear = (x, y) => { for (let a = 0; a < 16; a++) if (!g.inside(x + r * Math.cos(a * Math.PI / 8), y + r * Math.sin(a * Math.PI / 8))) return false; return g.inside(x, y) };
            let near = null;
            for (let i = 1; i < 40; i++) for (let j = 1; j < 40; j++) { const x = x0 + w * i / 40, y = y0 + h * j / 40, far = Math.hypot(x - (x0 + x1) / 2, y - (y0 + y1) / 2); if ((!near || far < near[0]) && clear(x, y)) near = [far, x, y] }
            if (near) { found = [near[1], near[2], share]; break }
          }
          ctx.restore(); return found;
        })();
        rigid = [mx, my, at0, at1, share];
      }
    }
    if (cut && !THROUGH.has(at_) && !HOIST.has(at_)) { const [ex, ey] = [fx, fy]; fx = v => v < 1.500 ? Math.min(g.box[0], x0) : v > W - 1.500 ? Math.max(g.box[2], x1) : ex(v); fy = v => v < 1.500 ? Math.min(g.box[1], y0) : v > H - 1.500 ? Math.max(g.box[3], y1) : ey(v) }
    if (code === "CL" && land === largest) {  // a land this thin: the blue is all its north, then the white, then the red
      const half = (y0 + y1) / 2, blue = y0 + h * .170, y = y0 + h * .085;
      const [lx0, , lx1] = land.box, on = []; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (let i = 0; i < 200; i++) { const x = x0 + w * (i + .5) / 200; if (g.inside(x, y)) on.push(x) }
      ctx.restore();
      ctx.fillStyle = "#fff"; ctx.fill(land.shape); ctx.fillStyle = d.cloth[1][0]; ctx.fillRect(lx0 - w, half, 3 * w, h); ctx.fillStyle = d.cloth[2][0]; ctx.fillRect(lx0 - w, y0 - h, 3 * w, blue - y0 + h);
      if (on.length) { const size = (on.at(-1) - on[0]) * .900, b = d.charges[0].box, k = size / (b[2] - b[0]), [ax, ay] = g.go((on[0] + on.at(-1)) / 2, y); ctx.translate(ax, ay); ctx.scale(k * g.wide, k); ctx.fillStyle = "#fff"; ctx.translate(-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2); ctx.fill(d.charges[0].path) }
      ctx.restore(); continue;
    }
    ctx.fillStyle = "#fff"; ctx.fill(land.shape);  // behind a flag with notches: Ohio
    for (const [colour, path] of g.cloth ||= clothOf(d.sloped ? {...d, cloth: d.sloped(Math.max(.600, Math.min(1.500, h / w)))} : d, g, fx, fy)) { ctx.fillStyle = colour; ctx.fill(path) }
    if (loose && !g.moves && (d.jack || d.charges.length < 7) && across(land.box) > 22) g.moves = settle(d, g, fx, fy, u);
    if (code === "OM" && g.moves) g.moves[0] = (() => {  // the emblem stays on the red by the hoist, as high as that has land
      const b = d.charges[0].box, x = fx(.125 * W), wide = (b[2] - b[0]) * u, tall = (b[3] - b[1]) * u; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      let found = null;
      for (let s = 1; !found && s > .300; s -= .100) for (let i = 0; !found && i < 60; i++) { const y = y0 + h * i / 60; if ([[-.500, 0], [.500, 0], [0, .500], [-.500, 1], [.500, 1]].every(([a, c]) => g.inside(x + a * wide * s, y + c * tall * s))) found = [x - fx((b[0] + b[2]) / 2), y + tall * s / 2 - fy((b[1] + b[3]) / 2), s, false] }
      ctx.restore(); return found || g.moves[0];
    })();
    if (code === "TW" && g.jack) { const [px, py, jw, jh] = g.jack; ctx.fillStyle = "#000095"; ctx.fillRect(g.box[0] - w, g.box[1] - h, px + jw - g.box[0] + w, py + jh - g.box[1] + h) }  // the blue reaches the coast
    if (rigid && g.moves) rigid = [rigid[0], rigid[1], rigid[2] + g.moves[0][0], rigid[3] + g.moves[0][1]];
    // The fifty stars are spread over as much of the blue as is on land, from the stripes and the lowest stripe of the
    // canton outwards: the largest block that the coast and the border leave
    const stars = /^US$|^XH-U\d/.test(code) && land === largest && (g.canton ||= (() => {
      const right = fx(.400 * W), bottom = fy(.538 * H), left = fx(0), top = fy(0);
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      const dry = (l, t) => { let n = 0; for (let i = 0; i <= 14; i++) for (let j = 0; j <= 10; j++) n += g.inside(l + (right - l) * (.060 + .880 * i / 14), t + (bottom - t) * (.070 + .860 * j / 10)); return n / 165 };
      let best = [0, left + (right - left) * .200, top + (bottom - top) * .200];
      for (let i = 0; i <= 14; i++) for (let j = 0; j <= 14; j++) {
        const l = left + (right - left) * i / 40, t = top + (bottom - top) * j / 40, area = (right - l) * (bottom - t);
        if (area > best[0] && dry(l, t) > .985) best = [area, l, t];
      }
      ctx.restore();
      const [, l, t] = best;
      return {l, t, wide: right - l, high: bottom - t, size: Math.min(1.150, (right - l) / (.400 * W * u), (bottom - t) / (.538 * H * u))};
    })());
    let image;
    for (const [n, {path, box: b}] of d.charges.entries()) {
      const mx = (b[0] + b[2]) / 2, my = (b[1] + b[3]) / 2, own = rigid && (d.kind === "plain" || (mx > main[0] && mx < main[2] && my > main[1] && my < main[3]));
      if (!d.jack && (b[3] - b[1] > .700 * H && b[2] - b[0] < .300 * W && b[3] - b[1] > 2.500 * (b[2] - b[0])) || (b[2] - b[0] > .700 * W && b[3] - b[1] < .300 * H)) {  // along a side: as long as the cloth, bent with it
        const down = b[3] - b[1] > b[2] - b[0], from = b[down ? 1 : 0], span = b[down ? 3 : 2] - from, n = 12;
        image ||= picture(code, H * u * at.k * ratio);
        if (down && d.kind === "plain" && g.shift == null) {  // where the land is high enough to show it
          ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
          const high = x => { let sum = 0; for (let i = 0; i < 30; i++) sum += g.inside(x, y0 + h * (i + .5) / 30); return sum / 30 }, x = fx((b[0] + b[2]) / 2);
          let best = [high(x), 0]; for (let i = 1; i < 12 && best[0] < .600; i++) { const q = high(x + w * i / 40); if (q > best[0] + .030) best = [q, w * i / 40] }
          ctx.restore(); g.shift = best[1];
        }
        for (let i = 0; i < n; i++) {
          const v0 = from + span * i / n, v1 = from + span * (i + 1) / n, [q, e, o] = down ? [[b[0], v0], [b[2], v0], [b[0], v1]] : [[v0, b[1]], [v1, b[1]], [v0, b[3]]], [Q, E, O] = [q, e, o].map(([x, y]) => g.go(fx(x) + (g.shift || 0), fy(y)));
          const wx = e[0] - q[0], wy = o[1] - q[1];
          ctx.save(); ctx.transform((E[0] - Q[0]) / wx, (E[1] - Q[1]) / wx, (O[0] - Q[0]) / wy, (O[1] - Q[1]) / wy, Q[0], Q[1]); ctx.translate(-q[0], -q[1]);
          ctx.beginPath(); ctx.rect(q[0] - (down ? 9 : .5), q[1] - (down ? .5 : 9), wx + (down ? 18 : 1), wy + (down ? 1 : 18)); ctx.clip(); ctx.clip(path); ctx.drawImage(image, 0, 0, W, H); ctx.restore();
        }
        continue;
      }
      if (g.moves?.[n][3]) continue;
      const size = (g.moves?.[n][2] || 1) * u * (BIG[code]?.[0] || 1) * (stars ? stars.size : own && rigid[4] || 1), [px, py] = stars ? [stars.l + mx / (.400 * W) * stars.wide, stars.t + my / (.538 * H) * stars.high] : own ? [rigid[2] + (mx - rigid[0]) * u * (rigid[4] || 1), rigid[3] + (my - rigid[1]) * u * (rigid[4] || 1)] : [fx(mx) + (g.moves?.[n][0] || 0), fy(my) + (g.moves?.[n][1] || 0)];
      const [, east = 0, south = 0] = BIG[code] || [], ax0 = px + east * u, ay0 = py + south * u;
      if (land === largest) (g.placed = n && g.placed || []).push([n, ax0, ay0, (b[2] - b[0]) * size, (b[3] - b[1]) * size]);
      if (Math.max(b[2] - b[0], b[3] - b[1]) * size * at.k < .8) continue;
      image ||= picture(code, H * u * at.k * ratio);
      const [ax, ay] = g.go(ax0, ay0), [bx, by] = g.go(ax0 + 1, ay0);
      ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax)); ctx.scale(size * g.wide, size); ctx.translate(-mx, -my); ctx.clip(path); ctx.drawImage(image, 0, 0, W, H); ctx.restore();
    }
    if (FRAME[code]) frame({code}, land, largest.box);
    ctx.restore();
  }
}
function dress(p, s) {  // a town: the colours of the cloth around the middle, for its arms to stand on
  const [kind, a, b] = p.part.cloth, [x, y] = s.mid, far = 9000, box = s.box;
  ctx.save(); ctx.clip(s.path);
  ctx.fillStyle = a; ctx.fillRect(box[0], box[1], box[2] - box[0], box[3] - box[1]);
  const wedge = (x1, y1, x2, y2) => { ctx.moveTo(x, y); ctx.lineTo(x + x1 * far, y + y1 * far); ctx.lineTo(x + x2 * far, y + y2 * far); ctx.closePath() };
  if (kind === "4") [[-far, -far], [0, -far], [-far, 0], [0, 0]].forEach(([w, h], i) => { ctx.fillStyle = p.part.cloth[i + 1]; ctx.fillRect(x + w, y + h, far, far) });
  else if (kind !== "P") {
    ctx.fillStyle = b; ctx.beginPath();
    if (kind === "Q") { ctx.rect(x, y - far, far, far); ctx.rect(x - far, y, far, far) }
    else if (kind === "X") { wedge(-1.500, -1, 1.500, -1); wedge(-1.500, 1, 1.500, 1) }
    else { ctx.fillRect(box[0], box[1], box[2] - box[0], box[3] - box[1]); ctx.fillStyle = a; wedge(-1.500, -1, 0, -1); wedge(1.500, -1, 1.500, 0); wedge(1.500, 1, 0, 1); wedge(-1.500, 1, -1.500, 0) }
    ctx.fill();
  }
  ctx.restore();
}
const SOFT = ["#f3b562", "#7fb7a3", "#d98880", "#8fa9d6", "#c9c36a", "#b48ec0"], tints = new Map();
function tint(p) {  // neighbours get different colours
  if (!tints.has(p.code)) {
    const list = places.get(p.up).kids, own = new Map(list.map(q => [q, new Set(partsOf(q).flatMap(l => l.polygons.flat(2).map(i => i < 0 ? ~i : i)))]));
    for (const [i, q] of list.entries()) {
      const used = new Set(list.filter(o => o !== q && tints.has(o.code) && [...own.get(o)].some(a => own.get(q).has(a))).map(o => tints.get(o.code)));
      tints.set(q.code, SOFT.filter(c => !used.has(c))[i % 2] || SOFT.find(c => !used.has(c)) || SOFT[i % 6]);
    }
  }
  return tints.get(p.code);
}

// The map is painted out of sight, a few milliseconds at a time, onto a sheet a little larger than the screen. The screen shows the last
// sheet, moved and scaled to where the map is now, so that a finger never waits for the flags: a phone could paint them only twice a second.
let marks = [], drawn = [], sheet = null, job = null, stale = false, asked = false, stirred = 0;
const night = () => document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark" : dark.matches, INK = "#1d1a12";
const show = () => { if (!asked) { asked = true; requestAnimationFrame(tick) } };
// The world's borders once more, finer: fetched when the map is brought closer, and for the timeline
const closer = () => {
  if (waiting.has("world-fine") || !files.has("world")) return;
  load("world-fine").then(() => { if (sight) sight.made = new Map(); if (ball.sight) ball.sight.made = new Map(); stale = true; sharpen(); show() }, () => {});
};
const redraw = () => { stale = true; ball.stale = true; show() };
const blank = () => { const c = document.createElement("canvas"); return {canvas: c, ctx: c.getContext("2d", {willReadFrequently: true})} };  // painted at once, not saved up for later: so its time can be shared out
const spares = [blank(), blank()];
function begin() {  // a new sheet for the map as it is now
  stale = false;
  const mine = spares.find(b => b !== sheet), [w, h] = [Math.round((width + 2 * spare[0]) * ratio), Math.round((height + 2 * spare[1]) * ratio)];
  if (mine.canvas.width !== w || mine.canvas.height !== h) { mine.canvas.width = w; mine.canvas.height = h }
  Object.assign(mine, {at, sight, open, size: [width, height], spare: [...spare]});
  ctx = mine.ctx; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, w, h);
  job = {sheet: mine, steps: paint(plan())};
}
function work(ms) {  // go on with the sheet for so long
  if (!job) return;
  const until = performance.now() + ms, now = at, {at: then, spare: [sx, sy]} = job.sheet;
  at = then; ctx = job.sheet.ctx; ctx.setTransform(ratio * at.k, 0, 0, ratio * at.k, ratio * (at.x + sx), ratio * (at.y + sy)); ctx.lineJoin = "round"; ctx.imageSmoothingQuality = "high";
  let end = false;
  while (!end && performance.now() < until) end = job.steps.next().done;
  at = now;
  if (end) { sheet = job.sheet; job = null }
}
const fits = b => b && b.sight === sight && b.size[0] === width && b.size[1] === height;
function tick() {
  asked = false;
  if (!sight || !width) return;
  if (globe()) return turnBall();
  ball.drew = null;
  const moving = performance.now() - stirred < 140, last = job?.sheet || sheet, f = last ? at.k / last.at.k : 1;
  const far = !last || f > 1.900 || f < .600 || Math.abs(at.x - (width / 2 - (width / 2 - last.at.x) * f)) > last.spare[0] || Math.abs(at.y - (height / 2 - (height / 2 - last.at.y) * f)) > last.spare[1];
  const changed = last && (last.at.k !== at.k || last.at.x !== at.x || last.at.y !== at.y);
  if (job && (!fits(job.sheet) || job.sheet.open !== open)) job = null, stale = true;
  if (!job && (stale || !fits(sheet) || (changed && (!moving || far)))) begin();
  work(moving ? 5 : 22);
  put();
  if (job || stale || changed || moving) show(); else settled();
}
function put() {  // the last sheet on the screen, and what is chosen
  const from = fits(sheet) ? sheet : job?.sheet, {k, x, y} = at, now = performance.now();
  if (from && from === job?.sheet) { if (now - from.shown < 150) return; from.shown = now }  // nothing older to show: how far it is
  face.setTransform(1, 0, 0, 1, 0, 0); face.clearRect(0, 0, canvas.width, canvas.height);
  if (!from) return;
  const f = k / from.at.k, whole1 = f === 1;
  face.imageSmoothingEnabled = !whole1;
  const dx = (x - (from.at.x + from.spare[0]) * f) * ratio, dy = (y - (from.at.y + from.spare[1]) * f) * ratio;
  if (whole1) face.drawImage(from.canvas, Math.round(dx), Math.round(dy)); else face.drawImage(from.canvas, dx, dy, from.canvas.width * f, from.canvas.height * f);
  face.setTransform(ratio * k, 0, 0, ratio * k, ratio * x, ratio * y); face.lineJoin = "round";
  const line = (path, w, c = INK) => { face.strokeStyle = c; face.lineWidth = w / k; face.stroke(path) };
  for (const [p, c, w] of [[over, "#fff", 1.500], [chosen, "#fff", 3.500]]) if (p && p !== open) { const s = whole(p); if (s.box) { line(s.outline, w * 2.200); line(s.outline, w, c); if (across(s.box) < 9) { face.beginPath(); face.arc(...s.mid, 8 / k, 0, 7); face.lineWidth = 5 / k; face.strokeStyle = INK; face.stroke(); face.lineWidth = 2.500 / k; face.strokeStyle = c; face.stroke() } } }
}
function draw() {  // at once, as far as that is quick
  if (!sight || !width) return;
  if (globe()) return show();
  $("map").classList.remove("globe"); begin(); work(30); put(); show();
}
// The colour that most of a flag has, for land of a few pixels
const tones = new Map(), toneOf = code => {
  if (!tones.has(code)) {
    const sizes = new Map();
    for (const [colour, c] of designOf(code).cloth || []) { let a = 0; for (let i = 0, n = c.length; i < n; i += 2) a += c[i] * c[(i + 3) % n] - c[(i + 2) % n] * c[i + 1]; sizes.set(colour, (sizes.get(colour) || 0) + Math.abs(a)) }
    tones.set(code, [...sizes].sort((a, b) => b[1] - a[1])[0]?.[0] || null);
  }
  return tones.get(code);
};
let planned = [];
function plan() {  // what is where: known at once, before it is painted
  planned = [at, open, sight, all];
  const {k} = at, {under, shown, over: borders, muted} = scene(), small = [], arms = [], seen = p => { const s = whole(p); return s.box && visible(s.box) ? s : null };
  const around = muted.map(p => [p, seen(p)]).filter(([, s]) => s), lands = shown.map(p => [p, seen(p)]).filter(([, s]) => s);
  drawn = [...around.filter(([, s]) => open.code !== PAST && !country(open).now && (!open.view || across(s.box) > 6)), ...lands]; marks = [];
  for (const [p, s] of lands) if (p.part?.cloth) arms.push([p, s]); else if (flagged(p) && across(s.box) < (width < 500 ? 5 : 9) && !(p.up && open.view)) small.push([p, s]);
  arms.sort((a, b) => b[1].room - a[1].room);
  const few = arms.length < 10 && !open.view, least = open.view ? 0 : few ? 24 : 11, r = Math.min(4.500, (width < 500 ? 1.200 : 1.800) * Math.max(1, k / (home?.k || k)));
  for (const [p, s] of arms) if (across(s.box) < 14 || s.room * k < 6) marks.push([p, s.mid, few ? 14 : Math.min(12, Math.max(5, s.room * k * 1.500))]);
  for (const [p, s] of small) marks.push([p, s.mid, Math.max(6, r + 5)]);
  return {under, borders, around, lands, small, arms, few, least, r};
}
// Land around India that two or three states claim, from Natural Earth (public domain). The map stripes it, and takes no side.
const DISPUTED = [[[78.469,32.227],[78.649,32.036],[78.734,31.985],[78.714,31.883],[78.682,31.951],[78.471,32.141],[78.442,32.123],[78.382,32.182]],[[78.918,33.386],[79.098,33.288],[79.42,33.275],[79.456,33.25],[79.373,33.112],[79.399,33.027],[79.334,32.994],[79.414,32.972],[79.621,32.729],[79.443,32.535],[79.407,32.53],[79.379,32.576],[79.32,32.592],[79.287,32.533],[79.113,32.472],[79.075,32.371],[78.943,32.346],[78.882,32.376],[78.771,32.462],[78.737,32.546],[78.751,32.613],[78.713,32.638],[78.63,32.578],[78.408,32.558],[78.294,32.473],[78.27,32.504],[78.293,32.575],[78.378,32.657],[78.367,32.765],[78.009,32.61],[77.858,32.873],[77.721,33.013],[77.554,32.923],[77.349,32.867],[77.088,32.95],[76.755,33.195],[76.626,33.189],[76.542,33.233],[76.294,33.148],[76.237,33.063],[76.101,33.013],[75.955,32.901],[75.815,32.932],[75.812,32.884],[75.909,32.773],[75.923,32.617],[75.829,32.498],[75.743,32.464],[75.698,32.406],[75.573,32.375],[75.502,32.301],[75.442,32.36],[75.298,32.332],[75.024,32.466],[74.907,32.445],[74.838,32.475],[74.689,32.471],[74.63,32.588],[74.689,32.809],[74.672,32.841],[74.574,32.753],[74.501,32.746],[74.439,32.786],[74.346,32.767],[74.317,32.823],[73.983,32.969],[73.943,33.018],[73.806,33.015],[73.64,33.103],[73.623,33.124],[73.655,33.185],[73.615,33.232],[73.581,33.229],[73.603,33.333],[73.574,33.387],[73.628,33.452],[73.635,33.541],[73.573,33.634],[73.6,33.709],[73.567,33.803],[73.58,33.91],[73.519,34.008],[73.474,34.269],[73.4,34.376],[73.437,34.522],[73.464,34.571],[73.593,34.588],[73.623,34.564],[73.651,34.677],[73.74,34.785],[73.884,34.811],[74.018,34.881],[74.1,35.01],[74.068,35.055],[74.123,35.107],[74.102,35.14],[73.81,35.234],[73.722,35.216],[73.69,35.357],[73.784,35.447],[73.772,35.522],[73.41,35.548],[73.383,35.588],[73.307,35.6],[73.126,35.725],[73.155,35.825],[73.088,35.876],[72.872,35.874],[72.792,35.838],[72.516,35.904],[72.589,36.016],[72.529,36.098],[72.565,36.23],[72.877,36.384],[72.896,36.462],[72.985,36.473],[72.98,36.508],[73.055,36.54],[73.094,36.603],[73.078,36.701],[73.416,36.752],[73.679,36.704],[73.721,36.727],[73.879,36.712],[73.887,36.771],[73.72,36.851],[73.712,36.894],[74.035,36.816],[74.094,36.831],[74.13,36.898],[74.236,36.902],[74.436,37.003],[74.537,36.962],[74.542,37.022],[74.662,37.054],[74.825,36.994],[74.872,36.907],[74.925,36.971],[75.1,36.994],[75.351,36.916],[75.432,36.723],[75.493,36.721],[75.571,36.767],[75.729,36.723],[75.875,36.619],[75.981,36.445],[76.149,36.425],[76.239,36.32],[76.389,36.31],[76.469,36.22],[76.719,36.16],[76.779,36.04],[76.779,35.91],[76.839,35.86],[77.009,35.82],[77.09,35.74],[77.209,35.71],[77.349,35.72],[77.421,35.64],[77.469,35.652],[77.52,35.477],[77.661,35.458],[77.76,35.498],[77.89,35.482],[77.955,35.562],[78.102,35.538],[78.162,35.624],[78.276,35.695],[78.545,35.781],[78.665,35.853],[78.971,35.887],[79.133,35.836],[79.194,35.887],[79.184,35.941],[79.29,35.977],[79.4,35.962],[79.461,35.886],[79.738,35.802],[79.876,35.785],[80.005,35.839],[80.111,35.68],[80.292,35.607],[80.327,35.477],[80.284,35.446],[80.261,35.27],[80.188,35.151],[80.163,34.951],[80.078,34.837],[80.05,34.673],[79.996,34.647],[79.867,34.658],[79.813,34.565],[79.702,34.52],[79.737,34.463],[79.713,34.415],[79.523,34.426],[79.552,34.21],[79.488,34.182],[79.495,34.106],[79.406,34.022],[79.132,34.026],[78.903,33.983],[78.898,33.907],[78.991,33.752],[79.011,33.658],[79.003,33.619],[78.917,33.633],[78.885,33.592]],[[97.293,28.095],[97.362,27.995],[97.334,27.894],[97.223,27.9],[97.036,27.743],[97.036,27.788],[96.954,27.847],[96.656,27.958],[96.404,28.163],[96.334,28.116],[96.182,28.216],[95.989,28.163],[95.842,28.263],[95.79,28.257],[95.286,28.075],[95.234,27.906],[94.882,27.736],[94.484,27.595],[94.198,27.543],[94.092,27.402],[93.805,27.168],[93.77,27.028],[93.724,26.987],[93.589,26.928],[93.103,26.864],[92.77,26.881],[92.641,26.969],[92.582,26.969],[92.383,26.887],[92.036,26.855],[92.084,26.937],[91.988,27.122],[92.089,27.292],[92.024,27.447],[91.975,27.472],[91.78,27.456],[91.657,27.479],[91.573,27.62],[91.636,27.783],[91.566,27.821],[91.564,27.851],[91.827,27.808],[91.865,27.73],[91.952,27.725],[91.989,27.769],[92.065,27.762],[92.24,27.865],[92.304,27.786],[92.329,27.833],[92.368,27.804],[92.393,27.856],[92.428,27.821],[92.575,27.848],[92.684,27.91],[92.736,27.986],[92.689,28.048],[92.639,28.057],[92.679,28.133],[92.779,28.196],[92.835,28.184],[92.975,28.282],[93.208,28.341],[93.218,28.395],[93.186,28.432],[93.287,28.521],[93.317,28.603],[93.446,28.672],[93.863,28.705],[93.928,28.683],[93.992,28.845],[94.174,28.93],[94.25,28.933],[94.347,29.024],[94.271,29.098],[94.288,29.148],[94.336,29.15],[94.396,29.207],[94.515,29.221],[94.63,29.319],[94.756,29.231],[94.777,29.167],[94.989,29.154],[95.2,29.094],[95.225,29.059],[95.367,29.036],[95.488,29.069],[95.515,29.209],[95.564,29.246],[95.717,29.218],[95.745,29.34],[95.796,29.353],[95.863,29.324],[95.954,29.359],[96.142,29.368],[96.176,29.286],[96.235,29.241],[96.35,29.274],[96.367,29.244],[96.327,29.18],[96.175,29.109],[96.195,28.941],[96.249,28.945],[96.367,29.037],[96.458,28.995],[96.577,28.809],[96.598,28.71],[96.501,28.688],[96.502,28.644],[96.302,28.421],[96.37,28.378],[96.562,28.447],[96.717,28.437],[96.966,28.33],[97.116,28.367],[97.323,28.217]],[[80.988,30.197],[80.921,30.177],[80.884,30.21],[80.976,30.255]],[[79.919,30.881],[80.092,30.775],[80.157,30.793],[80.231,30.725],[80.167,30.674],[80.203,30.606],[80.18,30.559],[80.077,30.678],[80.009,30.69],[80.001,30.8]],[[78.921,31.27],[79.078,31.462],[79.238,31.33],[79.253,31.245],[79.383,31.078],[78.952,31.108],[78.849,31.291]]];
// The NUTS regions of Portugal, laid over its map when asked for: 0 is the map as usual
let nuts = 0, picked = null;
const nutsShown = () => nuts && open.code === "PT" && window.NUTS;
const regions = () => NUTS[nuts].map(([code, name, rings], i) => {  // projected for this sight, the islands into their boxes
  const path = new Path2D(), rows = rings.map(ring => {
    const [x, y] = ring[0], inset = sight.insets.find(({box: b}) => x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3]), points = ring.map((inset || sight).project);
    points.forEach((q, j) => j ? path.lineTo(...q) : path.moveTo(...q)); path.closePath(); return points;
  });
  return {code, name, path, rows, hue: i * 137 % 360};
});
function* paintNuts() {
  const {k, x, y} = at, all = regions(), taken = [];
  ctx.strokeStyle = INK; ctx.lineWidth = 1.600 / k;
  for (const r of all) { ctx.fillStyle = `hsl(${r.hue} 55% ${r.code === picked ? 80 : 66}%)`; ctx.fill(r.path); ctx.stroke(r.path); yield }
  // Names: the one that was tapped first, then the largest; a name with no room waits for a tap
  ctx.save(); ctx.setTransform(ratio, 0, 0, ratio, ratio * spare[0], ratio * spare[1]); ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineWidth = 4; ctx.font = '600 12px "Flags Revamp",system-ui,sans-serif';
  const sized = all.map(r => { const b = boxOf(r.rows[0]); return {...r, b, area: (b[2] - b[0]) * (b[3] - b[1])} }).sort((a, b) => (b.code === picked) - (a.code === picked) || b.area - a.area);
  for (const r of sized) {
    const words = r.name.replace("Região Autónoma d", "D").replace(/^D(a|os) /, "").split(" "), half = Math.ceil(words.length / 2), rows = words.length > 1 ? [words.slice(0, half).join(" "), words.slice(half).join(" ")] : words;
    const lx = (r.b[0] + r.b[2]) / 2 * k + x, ly = (r.code.startsWith("2") || r.code.startsWith("3") ? r.b[3] * k + y + 9 : (r.b[1] + r.b[3]) / 2 * k + y), side = Math.max(...rows.map(w => ctx.measureText(w).width)) / 2, box = [lx - side, ly - rows.length * 7, lx + side, ly + rows.length * 7];
    if (r.code !== picked && taken.some(b => box[0] < b[2] && b[0] < box[2] && box[1] < b[3] && b[1] < box[3])) continue;
    taken.push(box);
    rows.forEach((w, i) => { const py = ly + (i - (rows.length - 1) / 2) * 14; ctx.strokeStyle = "#fffc"; ctx.fillStyle = INK; ctx.strokeText(w, lx, py); ctx.fillText(w, lx, py) });
  }
  ctx.restore();
}
function tapNuts(px, py) {
  const x = (px - at.x) / at.k, y = (py - at.y) / at.k;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  picked = regions().find(r => ctx.isPointInPath(r.path, x, y))?.code || null;
  sheet = null; redraw();
}

// Stripes over what is disputed: on the globe and the world map, and where India, Pakistan or China is open
function stripes() {
  if (!(open.code === WORLD || ["IN", "PK", "CN"].includes(country(open).code)) || sight.insets.length) return;
  const area = new Path2D(), ends = [];
  for (const ring of DISPUTED) { ring.forEach((c, i) => { const q = sight.project(c); ends.push(q); i ? area.lineTo(...q) : area.moveTo(...q) }); area.closePath() }
  const [x0, y0, x1, y1] = boxOf(ends), {k} = at, step = Math.max(6 / k, (x1 - x0) / 400), high = y1 - y0;
  ctx.save(); ctx.clip(area);
  for (const [colour, wide, shift] of [["#fff", .380, 0], [INK, .220, .380]]) {
    ctx.strokeStyle = colour; ctx.lineWidth = step * wide; ctx.beginPath();
    for (let x = x0 - high + step * shift; x < x1; x += step) { ctx.moveTo(x, y1); ctx.lineTo(x + high, y0) }
    ctx.stroke();
  }
  ctx.restore();
  ctx.setLineDash([3 / k, 2 / k]); ctx.strokeStyle = INK; ctx.lineWidth = .8 / k; ctx.stroke(area); ctx.setLineDash([]);
}
// On the timeline, the lands that fly one flag are painted as one: what two of them share is no border then
function unified(lands) {
  const alike = new Map(), rest = [];
  for (const [p, s] of lands) {
    const flag = p.code.endsWith("~") && !p.state && p.world && TREE.wears[p.code];
    if (flag) (alike.get(flag) || alike.set(flag, []).get(flag)).push([p, s]); else rest.push([p, s]);
  }
  for (const [flag, members] of alike) {
    if (members.length < 2) { rest.push(...members); continue }
    const code = `${flag}*${members.map(([p]) => p.code.slice(0, -1)).join("")}~`;
    if (!(code in TREE.flags)) { TREE.wears[code] = flag; TREE.flags[code] = TREE.flags[flag]; if (apart.has(flag)) apart.add(code) }
    // the rules for a land are those of the largest of them: Russia's flag is bent with the globe in the Soviet Union too
    const size = ([, s]) => (s.box[2] - s.box[0]) * (s.box[3] - s.box[1]), [main] = [...members].sort((a, b) => size(b) - size(a))[0];
    const whole_ = {code, like: main.code.slice(0, -1), up: "", name: "", kids: [], land: members.map(([p]) => p.world)};
    rest.push([whole_, whole(whole_)]);
  }
  return rest;
}
function* paint({under, borders, around, lands, small, arms, few, least, r}) {
  const dim = night(), {x, y, k} = at, sea = dim ? "#1c2a33" : "#dbe7ee", land = dim ? "#39424a" : "#f4f0e4", coast = dim ? "#5f7683" : "#93aab6", line = (path, w, c = INK) => { ctx.strokeStyle = c; ctx.lineWidth = w / k; ctx.stroke(path) };
  if (sight.key === WORLD || sight.key === PAST) {  // the edge of the world
    const rim = sight.rim ||= (() => { const p = new Path2D(), q = []; for (let a = -90; a <= 90; a += 2) q.push(equalEarth([180, a])); for (let a = 90; a >= -90; a -= 2) q.push(equalEarth([-180, a])); q.forEach((c, i) => i ? p.lineTo(...c) : p.moveTo(...c)); p.closePath(); return p })();
    ctx.fillStyle = dim ? "#22343f" : "#cddfe9"; ctx.fill(rim);
  }
  // what is around, then what lies below the open parts
  if (open.code === PAST) {  // the coasts alone: the borders inside are those of today
    for (const [, s] of around) { line(s.outline, 1.800, coast); yield }
    for (const [, s] of around) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, 1, land); yield }
  } else for (const [, s] of around) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .7, coast); yield }
  for (const p of under) for (const part of p.up || (sight.project.flat && p.code === ICE) ? [] : [...p.world ? [p.world] : [], ...(files.get(fileOf(p))?.land || [])]) { if (sight.insets.length && part === p.world) continue; const s = shapeOf(part); if (s.box) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .5, coast) } yield }
  for (const i of sight.insets) { ctx.fillStyle = sea; ctx.strokeStyle = coast; ctx.lineWidth = 1 / k; ctx.beginPath(); ctx.roundRect(i.frame[0], i.frame[1], i.frame[2] - i.frame[0], i.frame[3] - i.frame[1], 5); ctx.fill(); ctx.stroke() }
  if (sight.insets.length) for (const [p, s] of around) if (fileOf(p) === sight.key) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .7, coast) }
  for (const p of under) if (p.up && p.part?.polygons.length && flagged(p)) { ctx.globalAlpha = .28; wear(p, whole(p)); ctx.globalAlpha = 1; yield }
  const ice = sight.project.flat ? lands.filter(([p]) => country(p).code === ICE) : [];
  if (ice.length) { yield* paintIce(ice, 1.200); lands = lands.filter(q => !ice.includes(q)); borders = borders.filter(p => p.code !== ICE) }
  if (open.code === PAST && !all) lands = unified(lands);
  for (const [p, s] of lands) {
    if (p.part?.cloth) dress(p, s);
    else if (flagged(p)) { const tone = across(s.box) < 7 && toneOf(p.code); if (tone) { ctx.fillStyle = tone; ctx.fill(s.path) } else wear(p, s) }
    else { ctx.fillStyle = p.up ? tint(p) : land; ctx.fill(s.path) }
    yield;
  }
  const thick = Math.min(1.600, Math.max(.8, k / (home?.k || k)));
  for (const [, s] of lands) { line(s.outline, (borders.length ? .5 : .8) * thick * Math.min(1, across(s.box) / 9)); yield }
  for (const p of borders) { line(whole(p).outline, (open.view ? .900 : p.up ? 1.300 : 1.900) * thick); yield }
  if (open.code !== PAST && !country(open).now) { stripes(); yield }
  // Arms last, the small ones above the large: every town shows its own, even if they are larger than its land
  for (const [p, s] of arms) {
    const near = p.part.file.sheet ? 1 : 2, image = armsOn(p.part.file.sheet || `arms/${p.up}.webp`), [CW, CH] = [CELL[0] * near, CELL[1] * near], columns = near > 1 ? 5 : COLUMNS, high = Math.max(s.room * 1.800, (few ? least : Math.min(least, Math.max(7, s.room * 2.400 * k))) / k), wide = high * CELL[0] / CELL[1];
    if (high * k > 4 && image?.complete && image.naturalWidth) ctx.drawImage(image, p.part.cell % columns * CW, Math.floor(p.part.cell / columns) * CH, CW, CH, s.mid[0] - wide / 2, s.mid[1] - high / 2, wide, high);
    yield;
  }
  for (const [, s] of small) { ctx.beginPath(); ctx.arc(...s.mid, r / k, 0, 7); ctx.fillStyle = "#ffcb1f"; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = .9 / k; ctx.stroke() }  // a country too small to see: a dot
  // Names, for what has no flag
  const taken = [];
  for (const [p, s] of lands) {
    if (flagged(p) || p.part?.cloth || !s.mid) continue;
    ctx.save(); ctx.setTransform(ratio, 0, 0, ratio, ratio * spare[0], ratio * spare[1]); ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineWidth = 4; ctx.font = '13px "Flags Revamp",system-ui,sans-serif';
    const wide = p.wide ||= ctx.measureText(p.name).width, words = p.name.split(" "), two = wide > s.room * 2.600 * k && words.length > 1, half = Math.ceil(words.length / 2);
    const rows = two ? [words.slice(0, half).join(" "), words.slice(half).join(" ")] : [p.name], long = wide / (two ? 2 : 1) > s.room * 3.600 * k + 14 ? 1e4 : Math.max(...rows.map(t => ctx.measureText(t).width));
    const side = long / 2, [lx, ly] = [s.mid[0] * k + x, s.mid[1] * k + y], label = [lx - side, ly - rows.length * 8, lx + side, ly + rows.length * 8];
    if (long <= s.room * 3.600 * k + 14 && !taken.some(b => label[0] < b[2] && b[0] < label[2] && label[1] < b[3] && b[1] < label[3])) {
      taken.push(label);
      rows.forEach((t, i) => { const py = ly + (i - (rows.length - 1) / 2) * 15; ctx.strokeStyle = "#fff9"; ctx.fillStyle = INK; ctx.strokeText(t, lx, py); ctx.fillText(t, lx, py) });
    }
    ctx.restore(); yield;
  }
  if (nutsShown()) yield* paintNuts();
}

// ---- The globe: the whole world is painted once on a skin, and the graphics chip lays that on a ball, however it is turned
const ball = {lon: 8, lat: 24, size: 1, spin: [0, 0], stale: true, gl: null, skin: null, job: null, drawn: [], marks: [], on: true};
try { ball.on = localStorage.getItem("flat map") !== "yes" } catch {}
const round = p => p.code === WORLD || p.code === PAST, onWorld = p => p.world || p.now?.world;
const globe = () => ball.on && round(open) && !!ballReady();
const SEA = {day: [[.80, .875, .915], [.86, .905, .935]], night: [[.133, .204, .247], [.11, .165, .2]]};
function ballReady() {
  if (ball.gl != null) return ball.gl;
  const c = document.createElement("canvas"); c.id = "ball"; c.setAttribute("aria-hidden", "true");
  const gl = c.getContext("webgl2", {alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: "low-power"});
  if (!gl) return ball.gl = false;
  const shader = (type, text) => { const q = gl.createShader(type); gl.shaderSource(q, `#version 300 es\nprecision highp float;${text}`); gl.compileShader(q); return q }, program = gl.createProgram();
  gl.attachShader(program, shader(gl.VERTEX_SHADER, "void main(){gl_Position=vec4(vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.,0.,1.);}"));
  gl.attachShader(program, shader(gl.FRAGMENT_SHADER, `uniform vec3 at;uniform vec2 turn;uniform vec3 sea;uniform vec3 sky;uniform sampler2D skin;uniform sampler2D ice;uniform sampler2D near;uniform vec4 box;out vec4 colour;
    void main(){vec2 p=(gl_FragCoord.xy-at.xy)/at.z;float q=dot(p,p),r=sqrt(q),edge=1.5/at.z;if(r>1.12){colour=vec4(0);return;}
    float z=sqrt(max(0.,1.-q)),s=sin(turn.y),c=cos(turn.y),lat=asin(clamp(p.y*c+z*s,-1.,1.)),lon=turn.x+atan(p.x,z*c-p.y*s);
    lon-=6.2831853*floor((lon+3.14159265)/6.2831853);vec2 u=vec2((lon+3.14159265)/6.4926248,(1.5707963-lat)/3.14159265);
    float around=6.2831853/6.4926248;vec2 a=dFdx(u),b=dFdy(u);a.x-=around*round(a.x/around);b.x-=around*round(b.x/around);
    vec4 t=textureGrad(skin,u,a,b);if(lon<-2.9){vec4 e=textureGrad(skin,u+vec2(around,0),a,b);t=e+t*(1.-e.a);}
    float ln=lon<box.x?lon+6.2831853:lon;if(box.z>box.x&&ln<=box.z&&lat>=box.y&&lat<=box.w)t=textureLod(near,vec2((ln-box.x)/(box.z-box.x),(box.w-lat)/(box.w-box.y)),0.);
    vec2 w=vec2(sin(lon),-cos(lon))*sin((lat+1.5707963)/2.)/.5176381+.5;vec4 cap=lat<-1.0471976?texture(ice,w):vec4(0);t=cap+t*(1.-cap.a);
    vec3 land=(sea*(1.-t.a)+t.rgb)*(.80+.20*pow(z,.6));float on=1.-smoothstep(1.-edge,1.,r),glow=(1.-on)*pow(max(0.,1.-(r-1.)/.12),3.)*.5;
    colour=vec4(land*on+sky*glow,on+glow);}`));
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return ball.gl = false;
  gl.useProgram(program); gl.bindVertexArray(gl.createVertexArray());
  ball.at = Object.fromEntries(["at", "turn", "sea", "sky", "box"].map(n => [n, gl.getUniformLocation(program, n)]));
  const sharp = gl.getExtension("EXT_texture_filter_anisotropic");
  for (const [n, name] of [[2, "near"], [1, "ice"], [0, "skin"]]) {
    gl.activeTexture(gl.TEXTURE0 + n); gl.uniform1i(gl.getUniformLocation(program, name), n);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, n === 2 ? gl.LINEAR : gl.LINEAR_MIPMAP_LINEAR);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4)); gl.generateMipmap(gl.TEXTURE_2D);
    if (sharp) gl.texParameterf(gl.TEXTURE_2D, sharp.TEXTURE_MAX_ANISOTROPY_EXT, 4);
  }
  ball.wide = Math.min(LITTLE ? 2048 : 4096, gl.getParameter(gl.MAX_TEXTURE_SIZE));
  c.addEventListener("webglcontextlost", () => { ball.gl = false; c.remove(); $("map").classList.remove("globe"); redraw() });
  canvas.before(c); ball.canvas = c;
  return ball.gl = gl;
}
const onSkin = f => {  // everything that paints a map paints the skin as well
  const was = [ctx, at, sight, ratio, width, height, spare[0], spare[1], home], k = ball.wide / (372 * RAD * R);
  ctx = ball.skin; at = {k, x: 180 * RAD * R * k, y: 90 * RAD * R * k}; sight = ball.sight; ratio = 1; width = ball.wide; height = Math.round(ball.wide * 180 / 372); spare[0] = spare[1] = 0; home = {k, x: 0, y: 0};
  try { return f(k) } finally { [ctx, at, sight, ratio, width, height, spare[0], spare[1], home] = was }
};
// Close up, the skin is too coarse. What is in view, and some way around it, is painted once more at the screen's own
// size and laid over the skin: again and again while the globe is dragged or pinched, a little at a time
const sharpen = () => { ball.near = ball.fine = ball.seen = null };
function paintFine(ms) {
  const [, , r] = ballFrame();
  if (r * ratio < ball.wide / (372 * RAD) * 1.300) { sharpen(); return false }
  closer();
  const key = `${ball.lon.toFixed(2)} ${ball.lat.toFixed(2)} ${ball.size.toFixed(3)} ${width} ${height}`;
  if (ball.seen === key) return false;
  // What is being painted is finished even if the globe has moved on, unless the view has left it
  const seenFrom = b => b && ((ball.lon - b[0]) % 360 + 360) % 360 <= b[2] - b[0] && ball.lat >= b[1] && ball.lat <= b[3];
  if (ball.fine && !(seenFrom(ball.fine.box) && ball.size < ball.fine.size * 1.600 && ball.size > ball.fine.size / 1.600)) ball.fine = null;
  if (!ball.fine) {
    const middle = ((ball.lon + 540) % 360 + 360) % 360 - 180;
    let west = 0, east = 0, south = ball.lat, north = ball.lat;
    for (let i = 0; i <= 24; i++) for (let j = 0; j <= 24; j++) {
      const q = under(width * i / 24, height * j / 24); if (!q) continue;
      const d = ((q[0] - middle + 540) % 360 + 360) % 360 - 180;
      west = Math.min(west, d); east = Math.max(east, d); south = Math.min(south, q[1]); north = Math.max(north, q[1]);
    }
    let x0 = middle + west, x1 = middle + east;
    if (x0 < -180 && x1 + 360 <= 192) { x0 += 360; x1 += 360 }
    const aside = (x1 - x0) * .150, along = (north - south) * .150;  // to spare, for a finger that goes on
    x0 = Math.max(-180, x0 - aside); x1 = Math.min(192, x1 + aside); south = Math.max(-90, south - along); north = Math.min(90, north + along);
    let k = r / R, wide = (x1 - x0) * RAD * R * k, high = (north - south) * RAD * R * k;
    const shrink = Math.min(1, Math.sqrt((LITTLE ? 2e6 : 5e6) / (wide * high * ratio * ratio)), ball.wide / (wide * ratio), ball.wide / (high * ratio));
    k *= shrink; wide *= shrink; high *= shrink;
    const c = document.createElement("canvas"); c.width = Math.ceil(wide * ratio); c.height = Math.ceil(high * ratio);
    ball.fine = {key, size: ball.size, k, wide: c.width / ratio, high: c.height / ratio, pen: c.getContext("2d"), box: [x0, north - c.height / ratio / k / R / RAD, x0 + c.width / ratio / k / R / RAD, north]};
    onFine(() => { const p = plan(); ball.fine.job = paint({...p, small: []}) });
  }
  const moving = fingers.size || ball.spin.some(v => v) || performance.now() - stirred < 140, until = performance.now() + (moving ? 6 : ms);
  let end = false;
  onFine(() => { ctx.setTransform(at.k * ratio, 0, 0, at.k * ratio, at.x * ratio, at.y * ratio); ctx.lineJoin = "round"; ctx.imageSmoothingQuality = "high"; while (!end && performance.now() < until) end = ball.fine.job.next().done });
  if (!end) return true;
  const {gl} = ball; gl.activeTexture(gl.TEXTURE2); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
  let laid = true;
  try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, ball.fine.pen.canvas) } catch { laid = false }  // opened as a file: the arms may not be read back
  gl.activeTexture(gl.TEXTURE0); ball.fine.pen.canvas.width = 1;
  ball.seen = ball.fine.key; ball.near = laid ? ball.fine.box : null; ball.fine = null;
  show();
  return ball.seen !== key;
}
const onFine = f => {
  const was = [ctx, at, sight, width, height, spare[0], spare[1], home], {k, wide, high, pen, box} = ball.fine;
  ctx = pen; at = {k, x: -box[0] * RAD * R * k, y: box[3] * RAD * R * k}; sight = ball.sight; width = wide; height = high; spare[0] = spare[1] = 0; home = {k, x: 0, y: 0};
  try { return f() } finally { [ctx, at, sight, width, height, spare[0], spare[1], home] = was }
};
function paintBall(ms) {
  if (ball.stale || ball.view !== open.code) {
    ball.view = open.code; sharpen();
    const c = ball.skin?.canvas || document.createElement("canvas"); c.width = ball.wide; c.height = Math.round(ball.wide * 180 / 372);
    ball.stale = false; ball.skin = c.getContext("2d"); ball.sight = {key: "globe", project: sheetOf, insets: [], made: ball.sight?.made || new Map()}; ball.shown = 0;
    onSkin(() => { const p = plan(); ball.drawn = drawn; ball.marks = p.small; ball.job = paint({...p, small: []}) });
  }
  if (!ball.job) return false;
  const until = performance.now() + ms;
  let end = false;
  onSkin(k => { ctx.setTransform(k, 0, 0, k, at.x, at.y); ctx.lineJoin = "round"; ctx.imageSmoothingQuality = "high"; while (!end && performance.now() < until) end = ball.job.next().done });
  if (end || performance.now() - ball.shown > (ball.whole ? 1e9 : 700)) {
    const {gl} = ball; gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, ball.skin.canvas); gl.generateMipmap(gl.TEXTURE_2D); ball.shown = performance.now();
  }
  if (end) { ball.job = null; ball.whole = true; ball.skin.canvas.width = 1 }  // its memory is free again
  return !end;
}
const ballFrame = () => { const up = top(), r = Math.min(width - 24, height - up - 12) / 2; return [width / 2, (height + up) / 2 - (ball.size - 1) * up / 2 * Math.min(1, ball.size - 1), r * ball.size] };
// Antarctica would be torn on the skin, where the pole is a line: it is painted as seen from below, on a cap of its own down from 60 degrees south
let below = null;
function* paintIce(lands, thick) {
  const size = ball.wide / 4, scale = size / (4 * R * Math.sin(15 * RAD)), c = document.createElement("canvas"), pen = c.getContext("2d");
  c.width = c.height = size; below ||= {key: "ice", project: POLE, insets: [], made: new Map()};
  const step = f => {
    const was = [ctx, at, sight, width, height];
    ctx = pen; at = {k: scale, x: size / 2, y: size / 2}; sight = below; width = height = size; ctx.setTransform(scale, 0, 0, scale, at.x, at.y); ctx.lineJoin = "round"; ctx.imageSmoothingQuality = "high";
    try { f() } finally { [ctx, at, sight, width, height] = was }
  };
  for (const [p] of lands) { step(() => { const s = whole(p); if (s.box) if (flagged(p)) wear(p, s); else { ctx.fillStyle = tint(p); ctx.fill(s.path) } }); yield }
  step(() => { ctx.strokeStyle = INK; ctx.lineWidth = thick / scale; for (const [p] of lands) ctx.stroke(whole(p).outline) });
  const {gl} = ball; gl.activeTexture(gl.TEXTURE1); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.generateMipmap(gl.TEXTURE_2D); gl.activeTexture(gl.TEXTURE0);
  c.width = 1;
}
const facing = ([lon, lat]) => {  // from degrees to the screen, and how near
  const [cx, cy, r] = ballFrame(), l = (lon - ball.lon) * RAD, s = Math.sin(lat * RAD), c = Math.cos(lat * RAD), s0 = Math.sin(ball.lat * RAD), c0 = Math.cos(ball.lat * RAD);
  return [cx + r * c * Math.sin(l), cy - r * (c0 * s - s0 * c * Math.cos(l)), s0 * s + c0 * c * Math.cos(l)];
};
const under = (px, py) => {  // from the screen to degrees
  const [cx, cy, r] = ballFrame(), x = (px - cx) / r, y = (cy - py) / r, q = x * x + y * y; if (q > 1) return null;
  const z = Math.sqrt(1 - q), s = Math.sin(ball.lat * RAD), c = Math.cos(ball.lat * RAD);
  return [((ball.lon + Math.atan2(x, z * c - y * s) / RAD + 540) % 360 + 360) % 360 - 180, Math.asin(Math.max(-1, Math.min(1, y * c + z * s))) / RAD];
};
function hitBall(px, py) {
  const from = p => { const [x, y, z] = facing(onWorld(p).mid); return z > .100 ? Math.hypot(x - px, y - py) : 99 };
  const near = ball.marks.map(([p]) => [from(p), p]).sort((a, b) => a[0] - b[0])[0], q = under(px, py);
  let land = null;
  if (q) {
    const [x, y] = sheetOf(q);
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    land = ball.drawn.findLast(([, s]) => [x, x + ROUND].some(x => x >= s.box[0] && x <= s.box[2] && y >= s.box[1] && y <= s.box[3] && ctx.isPointInPath(s.path, x, y)))?.[0] || null;
  }
  // The dot of a country too small to see takes a tap beside it, but not from a land that is tapped well off the dot or nearer its own middle
  if (near?.[0] < 11 && !(land && land !== near[1] && (near[0] > 5 || from(land) < near[0]))) return near[1];
  return land;
}
function turnBall() {
  const {gl} = ball, dim = night(), {canvas: c} = ball, now = performance.now();
  $("map").classList.add("globe"); sheet = job = null;
  if (c.width !== canvas.width || c.height !== canvas.height) { c.width = canvas.width; c.height = canvas.height }
  if (!fingers.size && Math.hypot(...ball.spin) > .020) { ball.lon += ball.spin[0]; ball.lat = Math.max(-85, Math.min(85, ball.lat + ball.spin[1])); ball.spin = ball.spin.map(v => v * .940); stirred = now } else if (!fingers.size) ball.spin = [0, 0];
  const more = paintBall(now - stirred < 140 ? 5 : 22), [cx, cy, r] = ballFrame(), sea = SEA[dim ? "night" : "day"];
  // While the flags are painted out of sight the picture stays as it is: a weak graphics chip takes longer over the globe than the flags do
  const same = [ball.lon, ball.lat, ball.size, c.width, c.height, dim, over?.code, chosen?.code, ball.shown, ball.near, open.code].join();
  if (more && same === ball.drew) return show();
  ball.drew = same;
  gl.viewport(0, 0, c.width, c.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
  gl.uniform3f(ball.at.at, cx * ratio, c.height - cy * ratio, r * ratio); gl.uniform2f(ball.at.turn, ball.lon * RAD, ball.lat * RAD); gl.uniform3f(ball.at.sea, ...sea[0]); gl.uniform3f(ball.at.sky, ...(dim ? [.35, .5, .6] : [1, 1, 1]));
  gl.uniform4f(ball.at.box, ...(ball.near ? ball.near.map(v => v * RAD) : [0, 0, 0, 0]));
  gl.drawArrays(gl.TRIANGLES, 0, 3);
  face.setTransform(1, 0, 0, 1, 0, 0); face.clearRect(0, 0, canvas.width, canvas.height); face.setTransform(ratio, 0, 0, ratio, 0, 0); face.lineJoin = "round";
  const dot = Math.min(4.500, 2.200 * ball.size);
  for (const [p] of ball.marks) { const [x, y, z] = facing(onWorld(p).mid); if (z < .100) continue; face.beginPath(); face.arc(x, y, dot, 0, 7); face.fillStyle = "#ffcb1f"; face.fill(); face.strokeStyle = INK; face.lineWidth = .9; face.stroke() }
  for (const p of [over, chosen]) if (p && onWorld(p) && !p.scattered) {
    face.beginPath();
    for (const i of new Set(onWorld(p).polygons.flat(2).map(i => i < 0 ? ~i : i))) { let pen = false; for (const q of onWorld(p).file.lines[i]) { const [x, y, z] = facing(q); if (z < 0) { pen = false; continue } if (pen) face.lineTo(x, y); else face.moveTo(x, y); pen = true } }
    const w = p === chosen ? 3.500 : 1.500; face.strokeStyle = INK; face.lineWidth = w * 2.200; face.stroke(); face.strokeStyle = "#fff"; face.lineWidth = w; face.stroke();
  }
  const finer = !more && !ball.stale && paintFine(14);
  if (more || finer || ball.stale || ball.spin.some(v => v)) show();
}
function rollTo([lon, lat], size = ball.size) {
  cancelAnimationFrame(flight); ball.spin = [0, 0];
  const was = [ball.lon, ball.lat, ball.size], by = ((lon - was[0] + 540) % 360 + 360) % 360 - 180, start = performance.now();
  const step = now => { const s = still.matches ? 1 : Math.min(1, Math.max(0, (now - start) / 500)), e = 1 - (1 - s) ** 3; ball.lon = was[0] + by * e; ball.lat = was[1] + (Math.max(-85, Math.min(85, lat)) - was[1]) * e; ball.size = was[2] + (size - was[2]) * e; stirred = now; show(); if (s < 1) flight = requestAnimationFrame(step) };
  flight = requestAnimationFrame(step);
}
const SIZES = [.600, 10], swell = v => Math.min(SIZES[1], Math.max(SIZES[0], v));

// ---- Moving
const limits = () => [home.k * .6, Math.max(home.k * 120, 20)];
const keep = v => {
  const [lo, hi] = limits(), k = Math.min(hi, Math.max(lo, v.k)), b = home.reach, f = k / v.k;
  v = {x: width / 2 - (width / 2 - v.x) * f, y: height / 2 - (height / 2 - v.y) * f};
  const hold = (a, z, size, p) => (z - a) * k < size * .9 ? Math.min(size * .9 - z * k + size * .3, Math.max(size * .1 - a * k - size * .3, p)) : Math.min(size * .6 - a * k, Math.max(size * .4 - z * k, p));
  return {k, x: hold(b[0], b[2], width, v.x), y: hold(b[1], b[3], height, v.y)};
};
const go = v => { at = keep(v); stirred = performance.now(); show() };
const zoom = (by, px = width / 2, py = height / 2, was = at) => { const [lo, hi] = limits(), k = Math.min(hi, Math.max(lo, was.k * by)), f = k / was.k; return {k, x: px - (px - was.x) * f, y: py - (py - was.y) * f} };
function fly(to) {
  cancelAnimationFrame(flight); moved = true;
  const was = at, start = performance.now(), end = keep(to);
  if (still.matches) return go(end);
  const step = now => { const s = Math.min(1, Math.max(0, (now - start) / 400)), e = 1 - (1 - s) ** 3, k = was.k * (end.k / was.k) ** e;
    const c = (a, b, size) => { const p = (size / 2 - a) / was.k, q = (size / 2 - b) / end.k; return size / 2 - (p + (q - p) * e) * k };
    at = s < 1 ? {k, x: c(was.x, end.x, width), y: c(was.y, end.y, height)} : end; stirred = performance.now(); show(); if (s < 1) flight = requestAnimationFrame(step) };
  flight = requestAnimationFrame(step);
}
const mainBox = p => {  // what fills the map when a place is open
  if (p.code === WORLD || p.code === PAST) return edgeOf([-180, -58, 180, 84], equalEarth);
  if (p.view) return edgeOf(TREE.views[p.code], sight.project);
  const s = whole(p);
  if (p.scattered || TREE.lands[p.code]) return s.box;  // Alghero is far from the rest
  if (sight.insets.length && !p.up) return join([...sight.insets.map(i => i.frame), s.box]);
  const large = s.groups.map(g => [g, (g.box[2] - g.box[0]) * (g.box[3] - g.box[1])]).sort((a, b) => b[1] - a[1]);
  const most = large.filter(([, a]) => a > large[0][1] * .015 || large.length < 3).slice(0, p.code === "US" ? 2 : 6).reduce((b, [g]) => join([b, g.box]), large[0][0].box), size = b => (b[2] - b[0]) * (b[3] - b[1]);
  if (inner(p) && size(large[0][0].box) * 10 < size(s.box)) return large[0][0].box;  // Funchal, without the Selvagens far to its south
  return p.up || (p.kids.length > 0 && p.kids.length < 6) || size(s.box) < size(most) * 1.500 ? s.box : most;  // few parts: all of them, as in Fiji
};
function resize() {
  const {clientWidth: w, clientHeight: h} = $("map");
  if (!w || !h || !sight) return;
  const mid = [(width / 2 - at.x) / at.k, (height / 2 - at.y) / at.k], first = !width;
  width = w; height = h; spare[0] = Math.round(w * (w < 700 ? .300 : .120)); spare[1] = Math.round(h * (w < 700 ? .250 : .120)); ratio = Math.min(LITTLE ? 1.500 : 2, devicePixelRatio || 1);
  canvas.width = Math.round(w * ratio); canvas.height = Math.round(h * ratio);
  home = {...home, ...fit(home.box)};
  at = moved && !first ? keep({k: at.k, x: w / 2 - mid[0] * at.k, y: h / 2 - mid[1] * at.k}) : {k: home.k, x: home.x, y: home.y};
  draw();
}

const since = spans => y => spans.reduce((flag, [from, then]) => y >= from ? then : flag, null);
let year = 1960;
// The years that the slider stops at: far apart where little is known, each one from 1500 on. There was no year 0
const YEARS = [[-3000, -1000, 50], [-1000, 1000, 10], [1000, 1500, 5], [1500, new Date().getFullYear() + 1, 1]].flatMap(([from, to, step]) => Array.from({length: (to - from) / step}, (_, i) => from + i * step || 1));
const dated = y => y < 0 ? T.bc.replace("{}", -y) : `${y}`;
function era(to) {
  year = to; $("year").textContent = dated(year);
  const stop = YEARS.findIndex(y => y >= year); $("when").value = stop < 0 ? YEARS.length - 1 : stop; $("when").setAttribute("aria-valuetext", dated(year));
  if (year < 1640 && !files.has("history-old")) { if (!waiting.has("history-old")) load("history-old").then(() => era(year), () => { $("say").textContent = T.offline }); return }
  const ruled = Object.entries(COLONIAL).filter(([, spans]) => spans.some(([a, b]) => year >= a && year <= b)).map(([c]) => places.get(`${c}~`));
  // Of the states, those of this year, the largest first, so that one inside another is on top of it
  for (const p of states) {
    const there = year >= p.state.first && year <= p.state.last, flag = there && since(p.state.spans)(year);
    delete TREE.wears[p.code]; delete TREE.flags[p.code]; apart.delete(p.code);
    if (flag) { TREE.wears[p.code] = flag; TREE.flags[p.code] = TREE.flags[flag]; if (apart.has(flag)) apart.add(p.code) }
    p.gone = !there;
  }
  views[PAST].kids = [...ruled, ...states.filter(p => !p.gone)];
  for (const c of pictures.values()) c.width = 0;
  pictures.clear(); held = 0;
  // the shapes are made anew, with the flags of the year; the lines on the map stay where they are
  const lines = made => new Map([...made || []].filter(([key]) => typeof key === "string" && !key.startsWith("whole ")));
  if (sight) sight.made = lines(sight.made);
  if (ball.sight) ball.sight.made = lines(ball.sight.made);
  if (open.code !== PAST) return;
  if (chosen?.gone) chosen = null;
  list(); card(chosen); mark(); redraw();
}
$("when").min = 0; $("when").max = YEARS.length - 1;
$("when").oninput = e => era(YEARS[e.target.value]);

// ---- Opening a place
let turn = 0;
async function enter(p, then) {
  const mine = ++turn, land = p.view ? null : country(p);
  try { await load("world"); if (p.code === PAST) { await load("world-fine"); await load("IN-past"); await load("history") } if (land && hasFile(land)) await load(fileOf(land)); if (inner(p)) await load(localOf(p)) } catch { if (mine === turn) $("say").textContent = T.offline; return false }
  if (mine !== turn) return false;
  const next = look(p), anchor = p.view ? null : land, was = sight && anchor && whole(anchor).box, old = at;
  if (p.view) from = p.code; else if (land.now || land.state) from = PAST; else if (from !== WORLD && !TREE.within[from].includes(land.code)) from = WORLD;
  if (p.code === PAST && open.code !== PAST) { ball.lon = 24; ball.lat = -4; ball.size = 1.150; ball.spin = [0, 0] } else if (p.code === WORLD && open.code === PAST) { ball.lon = 8; ball.lat = 24; ball.size = 1 }
  open = p; over = null;
  if (p.code === PAST) era(year);
  if (!sight || sight.key !== next.key) {
    sight = {...next, made: new Map()};
    if (was) {  // stay where the country was on the screen
      const now = whole(anchor).box, k = old.k * Math.max(was[2] - was[0], was[3] - was[1]) / Math.max(now[2] - now[0], now[3] - now[1]);
      at = {k, x: old.x + old.k * (was[0] + was[2]) / 2 - k * (now[0] + now[2]) / 2, y: old.y + old.k * (was[1] + was[3]) / 2 - k * (now[1] + now[3]) / 2};
    }
  }
  bars(); list();
  home = {box: mainBox(p)}; home.reach = join([home.box, ...(!p.view ? [whole(p).box] : p.code === WORLD ? [] : p.kids.map(k => k.part?.polygons.length && shapeOf(k.part).box).filter(Boolean))]);  // the Azores too
  home = {...home, ...fit(home.box)};
  $("map").dataset.open = p.code;
  if (then) then(); else if (width && was) fly(home); else { at = {k: home.k, x: home.x, y: home.y}; moved = false; resize() }
  if (all) unveil();
  return true;
}
let fetching = 0;
async function unveil() {  // the files of what shows its parts and is large enough on the screen, four at a time
  if (!all) return;
  const room = p => { const s = whole(p); return s.box && visible(s.box) ? across(s.box) : 0 };
  const need = (open.view ? open.kids.filter(p => parted(p) || patchy(p)).map(p => [p, room(p)]).filter(([, a]) => a > 9).sort((a, b) => b[1] - a[1]).map(([p]) => p) : [country(open)]).filter(hasFile).map(fileOf).filter(c => !files.has(c) && !waiting.has(c));
  if (/^(PT|XL|XB)[-.]/.test(open.code)) for (const c of new Set(open.kids.filter(inner).map(localOf))) if (!files.has(c) && !waiting.has(c)) need.push(c);
  const some = need.length;
  await Promise.all(Array.from({length: Math.max(0, 4 - fetching)}, async () => { fetching++; for (let c; all && (c = need.shift());) { await load(c).catch(() => {}); if (!globe()) redraw() } if (!--fetching && globe() && some) redraw() }));  // the globe is painted once, at the end
}
const settled = () => { if (!globe() && home && (!open.view || at.k > home.k * 2)) setTimeout(closer, LITTLE ? 3000 : 1000); if (all && !fetching) unveil() };
let menus = {};
const fold = () => { $("menu").hidden = true; for (const b of $("views").querySelectorAll("[data-menu]")) b.setAttribute("aria-expanded", false) };
function drop(b) {
  const shut = b.getAttribute("aria-expanded") === "true", menu = $("menu"), room = $("views"); fold();
  if (shut) return;
  menu.innerHTML = menus[b.dataset.menu].map(p => `<button data-open="${p.code}" aria-pressed="${p === open}">${esc(p.name)}</button>`).join("");
  menu.hidden = false; b.setAttribute("aria-expanded", true);
  menu.style.left = `${Math.max(12, Math.min(room.offsetLeft + b.offsetLeft - room.scrollLeft, menu.offsetParent.clientWidth - menu.offsetWidth - 12))}px`;
  menu.style.top = `${room.offsetTop + room.offsetHeight + 6}px`;
}
addEventListener("pointerdown", e => { if (!e.target.closest("#menu, [data-menu]")) fold() });
addEventListener("keydown", e => { if (e.key === "Escape") fold() });
function bars() {
  const steps = open.view ? [views[WORLD], ...(open.code === WORLD ? [] : [open])] : [views[WORLD], ...(from === WORLD ? [] : [views[from]]), ...path(open)];
  $("path").innerHTML = steps.map((p, i) => i < steps.length - 1 ? `<button data-open="${p.code}">${esc(p.name)}</button><span aria-hidden="true">›</span>` : `<b aria-current="location">${esc(p.name)}</b>`).join("");
  $("path").scrollLeft = 1e4;
  if (open.code !== "PT") nuts = 0;
  $("era").hidden = open.code !== PAST;
  $("views").hidden = !open.view && open.code !== "PT";
  // The world and the timeline have a tab of their own; the continents share one, and so do the lands that cross borders
  const tab = p => `<button data-open="${p.code}" aria-pressed="${p === open}">${esc(p.name)}</button>`;
  menus = {continents: order.filter(c => c !== WORLD && c !== PAST).map(c => views[c]), lands: Object.keys(TREE.lands).map(c => places.get(c))};
  const group = key => { const on = menus[key].find(p => p === open); return `<button data-menu="${key}" aria-haspopup="true" aria-expanded="false" aria-pressed="${!!on}">${esc(on ? on.name : T[key])} <span aria-hidden="true">▾</span></button>` };
  $("views").innerHTML = tab(views[WORLD]) + group("continents") + tab(views[PAST]) + group("lands");
  fold();
  if (TREE.lands[open.code]) $("views").hidden = false;
  if (open.code === "PT") $("views").innerHTML = ["I", "II", "III"].map((n, i) => `<button data-nuts="${i + 1}" aria-pressed="${nuts === i + 1}">NUTS ${n}</button>`).join("");
  const now = $("views").querySelector("[aria-pressed=true]"), room = $("views"); if (now) room.scrollLeft = now.offsetLeft + now.offsetWidth / 2 - room.clientWidth / 2;
  const more = open.kids.some(p => open.view || open.code === "PT" ? p.kids.length : count(p));
  $("all").hidden = !more; $("all").setAttribute("aria-pressed", all); $("form").hidden = !round(open) || !ballReady(); for (const b of $("form").children) b.setAttribute("aria-pressed", (b.dataset.z === "globe") === !!globe());
}

// ---- The card of a place
const fonts = new Map(), loaded = new Set(), font = code => {
  code = worn(code);
  const id = /^PT-\d{4}\w\w$/.test(code) ? code.slice(0, 7) : code.startsWith("PT-") ? code.slice(0, 5) : code.slice(0, 2);
  if (!fonts.has(id)) fonts.set(id, packed(`towns/${id}.woff2`).then(b => { const f = new FontFace(`Towns ${id}`, b || `url(towns/${id}.woff2)`); document.fonts.add(f); return f.load() }).then(() => { loaded.add(id); redraw() }, () => fonts.delete(id)));
  return `"Towns ${id}"`;
};
const when = date => { if (!Intl.DateTimeFormat.supportedLocalesOf(lang).length) return date.replace(/-/g, "/"); const parts = date.split("-").map(Number); return new Date(Date.UTC(parts[0], parts[1] - 1, parts[2])).toLocaleDateString(lang === "en" ? "en-GB" : lang, {day: "numeric", month: "long", year: "numeric", timeZone: "UTC"}) };
const inPortugal = p => p.code.startsWith("PT-") || p.code.startsWith("PT."), district = p => /^PT-(0\d|1[0-8])$/.test(p.code) && !p.name.startsWith("Distrito") ? T.district.replace("{}", p.name) : p.name;
function cite(p) {
  const [paper, number, series, date, extra] = p.part?.source || [];
  return p.part?.source === "later" ? T.later : p.part?.source ? T.published.replace("{}", `${paper}${number ? ` ${number}` : ""}${series ? `, ${series[0]}.ª série${series[1] ? ` ${series[1]}` : ""}` : ""}${extra ? `, ${extra}.º suplemento` : ""}, ${when(date)}`) : T.unpublished;
}
const claim = p => {  // what the part of Antarctica is, in law
  const by = {"AQ-XNO": "NO", "AQ-XAU": "AU", "AQ-XFR": "FR", "AQ-XNZ": "NZ", "AQ-XCL": "CL", "AQ-XAR": "AR", "AQ-XGB": "GB"}[p.code], flag = TREE.wears[p.code];
  if (!by) return T.unclaimed;
  return `${T.claimed.replace("{}", NAMES[by])} ${/CL|AR|GB/.test(by) ? `${T.overlap} ` : ""}${T.treaty}${flag && flag !== by ? ` ${T.flagOf.replace("{}", NAMES[flag])}` : ""}`;
};
function card(p) {
  $("town").hidden = !p; $("say").hidden = !!p;
  if (!p) return;
  const town = isTown(p), capital = p.part?.capital, bearer = capital || (p.state && TREE.wears[p.code]) || worn(p.code), flag = town && !!p.part?.cloth || capital || flagged(p), old = town && !inPortugal(p), up = path(p).slice(0, -1).reverse().map(district).join(", "), parts = count(p);
  const note = capital ? T.capital.replace("{}", places.get(capital).name) : town && flag ? (old ? T.historical + " " : "") + cite(p) : p.now ? T.ruled.replace("{}", p.year) : p.up === ICE ? claim(p) : /^XH-SD[ABC]$/.test(bearer) ? T.both : flag || TREE.lands[p.code] ? "" : T.flagless;
  // a few flags are here for their years in history alone, or stand for two that flew together, and are not given out
  const kept = /^XH-(DEN|SD[ABC])$/.test(bearer);
  const more = (p.now && TREE.more[p.now.code] || []).map(c => `<figure><i style='font-family:${font(c)}' aria-hidden="true">${tag(c.replace("-", ""))}</i><figcaption>${esc(T[c.slice(3)])}</figcaption><button data-copy="${c}">${T.copy}</button> <button data-save="${c}">${esc(PICTURE.SAVE)}</button></figure>`).join("");
  $("town").innerHTML = (flag ? `<i id="flag"${town || capital || apart.has(bearer) ? ` style='font-family:${font(bearer)}'` : ""} aria-hidden="true">${sequence(bearer)}</i>` : "") +
    `<h2>${esc(p.up ? district(p) : p.name)}</h2><div>${p.today || up ? `<p>${esc(p.today ? T.today.replace("{}", p.today) : "")}${p.today && up ? "<br>" : ""}${esc(up)}</p>` : ""}${note ? `<small>${esc(note)}</small>` : ""}</div>` +
    `<div class="do">${flag && !kept ? `<button data-copy="${bearer}">${T.copy}</button>` : ""}${flag && !kept ? `<button data-save="${bearer.replace("~", "")}" class="plain">${esc(PICTURE.SAVE)}</button>` : ""}${parts && open !== p ? `<button data-open="${p.code}" class="plain">${esc(T.open.replace("{}", parts))}</button>` : ""}${p.old ? `<button data-open="${p.old.code}" class="plain">${esc(T.before.replace("{}", p.old.year))}</button>` : p.now ? `<button data-open="${p.now.code}" class="plain">${esc(T.now)}</button>` : ""}</div><small id="note" role="status"></small>` +
    (more ? `<details class="more"><summary>${esc(T.colony)}</summary><div>${more}</div></details>` : "") + `<button id="close" aria-label="${T.close}">×</button>`;
  $("town").classList.toggle("bare", !flag);
  document.body.classList.remove("listing"); $("open").setAttribute("aria-expanded", false); $("open").textContent = T.list;
  if (p.code.length === 2 || p.code[2] === "-") load("facts").then(() => about(p), () => {});  // without it, the card does as before
  document.querySelector("aside").scrollTop = 0;
}
// Capital, people and area of a country or region, under its name
function about(p) {
  const one = facts.places[p.code], title = $("town").querySelector("h2");
  if (!one || chosen !== p || !title || $("town").querySelector(".facts")) return;
  const i = Math.max(0, facts.langs.indexOf(lang)), [capital, people, area] = facts.words[facts.langs[i]], number = n => n.toLocaleString(lang);
  const rows = [[capital, one.c?.[i]], [people, one.p && number(one.p[0]) + (one.p[1] ? ` (${one.p[1]})` : "")], [area, one.a && `${number(one.a)} km²`]];
  title.nextElementSibling.insertAdjacentHTML("beforeend", `<dl class="facts">${rows.filter(r => r[1]).map(([name, is]) => `<dt>${esc(name)}</dt><dd>${esc(is)}</dd>`).join("")}</dl>`);
}
const address = () => { try { history.replaceState(null, "", (chosen || open).code === WORLD ? location.pathname + location.search : `#${(chosen?.state ? open : chosen || open).code}`) } catch {} };
// Choose a place. One with parts opens; one that is not in what is open opens what it is part of.
async function choose(p, move = true) {
  chosen = p;
  if (p) {
    const target = (count(p) || TREE.lands[p.code]) ? p : p.up ? places.get(p.up) : open.view && open.kids.includes(p) ? open : open.view ? views[WORLD] : p;
    if (!files.has(p.up ? fileOf(p) : "world") || (target !== open && !(all && within(p, open)))) {
      const stay = target.up && !target.view && p !== target;
      if (!await enter(target, p !== target ? () => {} : null)) return;
      move ||= stay || p !== target;
    } else if (p === open) move = false;
    else if (all && open.view) move = true;  // from the world straight to the part
  }
  card(p); mark(); resize(); address();
  if (globe()) { if (p && onWorld(p) && move) rollTo(onWorld(p).mid, Math.max(ball.size, 1.800)); return show() }
  if (p && move && p !== open) { const size = b => (b[2] - b[0]) * (b[3] - b[1]), b = p.up ? whole(p).box : whole(p).groups.map(g => g.box).reduce((a, c) => size(c) > size(a) ? c : a, [0, 0, 0, 0]), w = Math.max(b[2] - b[0], 8 / Math.max(home.k, .02)), h = Math.max(b[3] - b[1], 8 / Math.max(home.k, .02)), x = (b[0] + b[2]) / 2, y = (b[1] + b[3]) / 2; fly(fit([x - w * 1.500, y - h * 1.500, x + w * 1.500, y + h * 1.500], 0)) }
}
const within = (p, q) => q.view ? q.kids.includes(country(p)) : path(p).includes(q);
const mark = () => { for (const b of $("list").querySelectorAll("[data-n]")) b.toggleAttribute("aria-current", chosen?.code === b.dataset.n) };

// ---- The list and the search
function row(p) { const capital = !isTown(p) && p.part?.capital, flag = capital || !isTown(p) && flagged(p), bearer = capital || p.code; return `<button data-n="${p.code}">${flag ? `<i${capital || apart.has(bearer) ? ` style='font-family:${font(bearer)}'` : ""} aria-hidden="true">${sequence(bearer)}</i>` : ""}<span>${esc(p.today ? `${district(p)} (${p.today})` : district(p))}</span>${count(p) ? `<small>${count(p)}</small>` : ""}</button>` }
function list() {
  const words = plain($("search").value.trim()).split(/\s+/).filter(Boolean), plainly = p => district(p).replace(/^(Distrito (de|da|do)|District of) /, ""), by = (a, b) => sort(plainly(a), plainly(b));
  $("clear").hidden = !$("search").value;
  if (narrow.matches && !document.body.classList.contains("listing")) { $("list").textContent = ""; return }  // a phone does not see it now
  if (words.length) {
    const found = [...places.values()].filter(p => !p.twin && words.every(w => ` ${p.plain}`.includes(` ${w}`)) || p.code.toLowerCase() === words.join("-"));
    const score = p => (p.plain.startsWith(words.join(" ")) ? 0 : 2) + (p.plain.split(" ")[0] === words[0] ? 0 : 1) + path(p).length / 10;
    found.sort((a, b) => score(a) - score(b) || by(a, b));
    $("list").innerHTML = found.slice(0, 80).map(p => row(p).replace("</span>", p.up ? ` <em>${esc(path(p).slice(0, -1).reverse().map(q => q.name).join(", "))}</em></span>` : "</span>")).join("") || `<p id="none">${T.none}</p>`;
  } else {
    const group = p => { const inner = p.kids.filter(q => q.kids.length), rest = p.kids.filter(q => !q.kids.length || !all); return [rest, all ? inner : []] };
    const html = p => { const [rest, inner] = group(p); return [...rest].sort(by).map(row).join("") + [...inner].sort(by).map(q => `<h3><button data-n="${q.code}">${esc(district(q))}</button></h3>${html(q)}`).join("") };
    const shown = open.view || open.kids.length ? open : open.up ? places.get(open.up) : views[from];
    // Portugal: the districts of the mainland, then the islands, which govern themselves
    const section = (name, kids) => `<h3>${esc(name)}</h3>${[...kids].sort(by).map(row).join("")}`;
    $("list").innerHTML = shown.code === "PT" && !all ? section(T.districts, shown.kids.filter(q => !APART.test(q.code))) + section(T.autonomous, shown.kids.filter(q => APART.test(q.code))) : html(shown);
  }
  mark();
}
const narrow = matchMedia("(max-width:760px)");
const listing = on => { document.body.classList.toggle("listing", on); $("open").setAttribute("aria-expanded", on); $("open").textContent = on ? T.hide : T.list; if (on) list(); resize() };

async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true } catch {}
  const area = document.createElement("textarea");
  area.value = text; area.style.cssText = "position:fixed;opacity:0"; document.body.append(area); area.select();
  let done = false;
  try { done = document.execCommand("copy") } catch {}
  area.remove();
  return done;
}

// ---- Fingers, mouse and keys
function hit(px, py) {
  if (globe()) return hitBall(px, py);
  if ([at, open, sight, all].some((v, i) => v !== planned[i])) plan();  // a tap before the new picture is ready
  const from = m => Math.hypot(m[0] * at.k + at.x - px, m[1] * at.k + at.y - py);
  const near = marks.map(([p, m, r]) => [from(m) - r, p, from(m)]).sort((a, b) => a[0] - b[0])[0];
  const x = (px - at.x) / at.k, y = (py - at.y) / at.k;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  const land = drawn.findLast(([, s]) => x >= s.box[0] && x <= s.box[2] && y >= s.box[1] && y <= s.box[3] && ctx.isPointInPath(s.path, x, y));
  // A dot or arms come first, but not where a small land has its own middle nearer
  if (near && near[0] < 0 && !(land && land[0] !== near[1] && !land[0].part?.cloth && land[1].mid && across(land[1].box) < 40 && from(land[1].mid) < near[2])) return near[1];
  return land ? land[0] : null;
}
const fingers = new Map();
let grip = null, travelled = 0;
const spot = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top] };
const hold = () => { const p = [...fingers.values()]; grip = p.length ? {at, ball: [ball.lon, ball.lat, ball.size], mid: p.length > 1 ? [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2] : p[0], wide: p.length > 1 ? Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) : 0} : null };
canvas.onpointerdown = e => { if (!home) return; cancelAnimationFrame(flight); ball.spin = [0, 0]; try { canvas.setPointerCapture(e.pointerId) } catch {} if (!fingers.size) travelled = 0; fingers.set(e.pointerId, spot(e)); if (fingers.size > 1) travelled = 99; hold() };
canvas.onpointermove = e => {
  const p = spot(e);
  if (!fingers.has(e.pointerId)) {
    if (e.pointerType === "touch" || !home) return;
    const t = hit(...p);
    if (t !== over) { over = t; canvas.classList.toggle("over", !!t); show() }
    $("tip").hidden = !t; if (t) { $("tip").textContent = t.today ? `${t.name} (${t.today})` : t.name; $("tip").style.left = `${p[0]}px`; $("tip").style.top = `${Math.max(48, p[1])}px` }
    return;
  }
  fingers.set(e.pointerId, p);
  const q = [...fingers.values()], mid = q.length > 1 ? [(q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2] : q[0];
  travelled = Math.max(travelled, Math.hypot(mid[0] - grip.mid[0], mid[1] - grip.mid[1]));
  if (travelled < 7) return;
  moved = true; canvas.classList.add("drag"); $("tip").hidden = true;
  const by = q.length > 1 && grip.wide ? Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) / grip.wide : 1;
  if (globe()) {
    const r = ballFrame()[2] * RAD, [lon, lat, size] = grip.ball, was = [ball.lon, ball.lat];
    ball.size = swell(size * by); ball.lon = lon - (mid[0] - grip.mid[0]) / r / Math.max(.400, Math.cos(lat * RAD)); ball.lat = Math.max(-85, Math.min(85, lat + (mid[1] - grip.mid[1]) / r));
    ball.spin = q.length > 1 ? [0, 0] : [ball.lon - was[0], ball.lat - was[1]].map((v, i) => .600 * Math.max(-6, Math.min(6, v)) + .400 * ball.spin[i]); stirred = performance.now(); ball.moved = stirred; return show();
  }
  const z = zoom(by, ...grip.mid, grip.at);
  go({k: z.k, x: z.x + mid[0] - grip.mid[0], y: z.y + mid[1] - grip.mid[1]});
};
canvas.onpointerup = canvas.onpointercancel = e => {
  if (!fingers.delete(e.pointerId)) return;
  hold(); canvas.classList.remove("drag"); if (globe()) { if (performance.now() - (ball.moved || 0) > 60) ball.spin = [0, 0]; show() }
  if (e.type === "pointerup" && !fingers.size && travelled < 7) { if (nutsShown()) return tapNuts(...spot(e)); const t = hit(...spot(e)); if (t || chosen) choose(t, false) }
};
canvas.onpointerleave = () => { if (over) { over = null; show() } $("tip").hidden = true };
canvas.addEventListener("wheel", e => { e.preventDefault(); if (!home) return; cancelAnimationFrame(flight); if (globe()) { ball.size = swell(ball.size * Math.exp(-e.deltaY * (e.deltaMode ? 30 : 1) * (e.ctrlKey ? .01 : .0018))); stirred = performance.now(); return show() } moved = true; go(zoom(Math.exp(-e.deltaY * (e.deltaMode ? 30 : 1) * (e.ctrlKey ? .01 : .0018)), ...spot(e))) }, {passive: false});
const back = () => { const p = open.view ? views[WORLD] : open.up ? places.get(open.up) : views[from]; if (p !== open) { chosen = null; card(null); enter(p).then(address) } };
canvas.onkeydown = e => {
  const by = {ArrowLeft: [80, 0], ArrowRight: [-80, 0], ArrowUp: [0, 80], ArrowDown: [0, -80]}[e.key];
  if (globe() && (by || /^[-+=]$/.test(e.key))) { if (by) rollTo([ball.lon - by[0] / 5 / ball.size, ball.lat + by[1] / 5 / ball.size]); else rollTo([ball.lon, ball.lat], swell(ball.size * (e.key === "-" ? 1 / 1.500 : 1.500))) }
  else if (by) { moved = true; go({...at, x: at.x + by[0], y: at.y + by[1]}) } else if (e.key === "+" || e.key === "=") fly(zoom(1.600)); else if (e.key === "-") fly(zoom(1 / 1.600)); else if (e.key === "Escape" || e.key === "Backspace") back(); else return;
  e.preventDefault();
};
$("form").onclick = e => { const z = e.target.closest("[data-z]")?.dataset.z; if (!z || (z === "globe") === !!globe()) return;
  ball.on = z === "globe"; try { localStorage.setItem("flat map", ball.on ? "no" : "yes") } catch {} if (ball.on) ball.stale = true; bars(); if (!globe()) { sheet = null; draw() } else show(); };
$("zoom").onclick = e => { const z = e.target.closest("[data-z]")?.dataset.z;

  if (globe()) return void (z && (z === "all" ? rollTo(open.code === PAST ? [30, 4] : [8, 24], 1) : rollTo([ball.lon, ball.lat], swell(ball.size * (z === "in" ? 1.600 : 1 / 1.600)))));
  if (z === "all") fly(home); else if (z) fly(zoom(z === "in" ? 1.800 : 1 / 1.800)) };
const opener = e => { const b = e.target.closest("[data-open]"); if (b) { const p = find(b.dataset.open); if (p.view) { chosen = null; card(null); enter(p).then(address) } else choose(p) } };
$("path").onclick = opener;
$("views").onclick = async e => {
  const m = e.target.closest("[data-menu]"); if (m) return drop(m);
  fold();
  const b = e.target.closest("[data-nuts]"); if (!b) return opener(e);
  const n = Number(b.dataset.nuts);
  if (!window.NUTS) try { await load("nuts") } catch { $("say").textContent = T.offline; return }
  nuts = nuts === n ? 0 : n; picked = null; chosen = null; card(null); bars(); sheet = null; redraw();  // the card makes way for the map
};
$("all").onclick = () => { all = !all; bars(); list(); if (!globe()) { sheet = null; redraw() } else if (!all) redraw(); if (all) { unveil(); if (!fetching) redraw() } };
$("menu").onclick = e => { fold(); opener(e) };
$("views").onscroll = fold;
$("list").onclick = e => { const b = e.target.closest("[data-n]"); if (b) choose(places.get(b.dataset.n)) };
$("open").onclick = () => listing(!document.body.classList.contains("listing"));
$("search").oninput = () => { if (!files.has("parishes")) load("parishes").then(() => { if ($("search").value) list() }, () => {}); list(); if (!document.body.classList.contains("listing")) listing(true) };
$("search").onkeydown = e => { const first = $("list").querySelector("[data-n]"); if (e.key === "Enter" && first && $("search").value.trim()) { choose(places.get(first.dataset.n)); $("search").blur() } };
$("clear").onclick = () => { $("search").value = ""; list(); $("search").focus() };
$("town").onclick = async e => {
  if (e.target.id === "close") return choose(null);
  opener(e);
  const saved = e.target.dataset.save;
  if (saved) { const now = $("town").querySelector(".picture"); if (now) now.remove(); else (e.target.closest(".do") || e.target).after(PICTURE.panel(saved.length === 2 && e.target.closest("#town") && chosen?.now ? "PT" : saved, chosen?.name || saved)); return }
  const code = e.target.dataset.copy;
  if (code) { const done = await copy(sequence(code)); $("note").textContent = done ? `${T.copied}. ${code.length > 6 || apart.has(code) ? T.note.replace("{}", apart.has(code) ? "Flags Revamp Regions" : /^PT-\d{4}\w\w$/.test(code) ? "Flags Revamp Parishes" : code.startsWith("PT-") ? "Flags Revamp Towns" : "Flags Revamp Overseas Towns") : ""}` : T.failed }
};
dark.onchange = redraw; narrow.onchange = list;
new MutationObserver(redraw).observe(document.documentElement, {attributeFilter: ["data-theme"]});
new ResizeObserver(resize).observe($("map"));
const there = () => { const h = decodeURIComponent(location.hash.slice(1)); return h.toLowerCase() === "europe" ? views[150] : find(h) || find(h.toUpperCase()) || places.get(`PT-${h}`) || null };
const start = async () => { if (/^#((PT-)?\d{4}\w\w|X[LB]\.\d{5})$/i.test(location.hash)) await load("parishes").catch(() => {}); const p = there(); if (p && !p.view) { await enter(count(p) ? p : p.up ? places.get(p.up) : views[WORLD], count(p) ? null : () => { at = {k: home.k, x: home.x, y: home.y} }); await choose(p) } else await enter(p || views[WORLD]) };
globalThis.MAPS = {places, views, choose, roll: rollTo, spot: p => { if (globe()) return facing(onWorld(p).mid); const m = whole(p).mid; return [m[0] * at.k + at.x, m[1] * at.k + at.y] }, check: (code, steps = 26) => { const p = places.get(code), out = []; for (const g of whole(p).groups) if (g.laid?.placed) for (const [n, x, y, w, h] of g.laid.placed) { let on = 0; for (let i = 0; i < steps; i++) for (let j = 0; j < steps; j++) on += g.laid.inside(x + (i / (steps - 1) - .500) * w, y + (j / (steps - 1) - .500) * h); out.push([n, Math.round(100 * on / steps ** 2), Math.round(1000 * w * h / ((g.box[2] - g.box[0]) * (g.box[3] - g.box[1]))) / 1000]) } return out }, state: () => ({open: open.code, chosen: chosen?.code, all, shown: drawn.map(([p]) => p.code), at, still: !asked && !job && !(globe() && ball.job), globe: globe() && [ball.lon, ball.lat, ball.size]}), hit};  // for the tests
addEventListener("hashchange", start);
start(); wantFonts();
}
