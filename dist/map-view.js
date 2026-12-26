// The map of map.html: the world, its countries, their parts and the towns in them. TREE (atlas/tree.js) has every place, NAMES their
// names and T the page's texts; the borders come from atlas/, one file for the world and one for each country with parts.
{
const $ = id => document.getElementById(id), canvas = $("canvas"), face = canvas.getContext("2d"), lang = document.documentElement.lang;
const esc = s => s.replace(/[&<>"']/g, c => `&#${c.charCodeAt()};`), plain = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[-’']/g, " ");
const still = matchMedia("(prefers-reduced-motion:reduce)"), dark = matchMedia("(prefers-color-scheme:dark)");
const {cell: CELL, columns: COLUMNS} = TREE, sort = new Intl.Collator(lang).compare, RAD = Math.PI / 180, R = 6371.007, WORLD = "001";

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
  places.set(old.code, old); now.old = old; TREE.flags[old.code] = TREE.flags.PT;  // the flag that flew there
}
TREE.within[PAST] = Object.keys(TREE.past).map(c => `${c}~`);
for (const p of places.values()) if (p.up) places.get(p.up).kids.push(p);
const order = [WORLD, "150", "002", "142", "019", "009", PAST];
const views = Object.fromEntries(order.map(code => [code, {code, up: "", view: true, name: NAMES[code] || T.past, kids: (TREE.within[code] || [...places.keys()].filter(c => !places.get(c).up && !places.get(c).now)).map(c => places.get(c))}]));
const find = code => places.get(code) || views[code];
const isTown = p => p.code.length > 6 && p.code[2] === "-";
const country = p => { while (p.up) p = places.get(p.up); return p };
const path = p => { const out = [p]; while (p.up) out.unshift(p = places.get(p.up)); return out };
const flagged = p => p.code in TREE.flags;
const apart = new Set(TREE.apart);  // flags in a font of their own, Flags Revamp Regions: a page fetches one country of it
const tag = text => "\u{1f3f4}" + [...text.toLowerCase()].map(c => String.fromCodePoint(0xE0000 + c.charCodeAt())).join("") + "\u{e007f}";
const sequence = code => code.endsWith("~") ? sequence("PT") : code.length === 2 ? [...code].map(c => String.fromCodePoint(0x1F1A5 + c.charCodeAt())).join("") : tag(code.replace("-", ""));

// ---- Borders: a file at a time, in degrees
const files = new Map(), waiting = new Map(), sheets = {};
globalThis.ATLAS = {got(name, data) {
  const lines = data.arcs.map(a => { let x = 0, y = 0; const out = []; for (let i = 0; i < a.length; i += 2) out.push([(x += a[i]) / data.per, (y += a[i + 1]) / data.per]); return out });
  const file = {name, lines, land: [], sheet: data.sheet};
  for (const [code, up, polygons, mid, cloth, cell, source, capital] of data.parts) {
    const part = {file, polygons, mid, fit: cell === undefined ? cloth : null, cloth: cell === undefined ? null : cloth, cell, source, capital};
    const p = places.get(code), around = places.get(up || name.replace("-past", "~"));
    if (code) { p[name === "world" ? "world" : "part"] = part; if (name === "world" && p.old) p.old.world = {...part, fit: null} } else { file.land.push(part); if (name !== "world") around.land.push(part) }
  }
  if (data.sheet && !sheets[data.sheet]) { const image = sheets[data.sheet] = new Image(); image.onload = () => redraw(); image.src = data.sheet }
  files.set(name, file);
}};
const load = name => {
  if (files.has(name)) return Promise.resolve();
  if (!waiting.has(name)) waiting.set(name, new Promise((done, failed) => {
    const s = document.createElement("script"); s.src = `atlas/${name}.js`; s.onload = done; s.onerror = () => { waiting.delete(name); s.remove(); failed(Error(name)) }; document.head.append(s);
  }));
  return waiting.get(name);
};
const fileOf = p => { const {now, code} = country(p); return now ? `${now.code}-past` : code }, hasFile = p => TREE.files.includes(fileOf(p));
const ready = p => (p.kids.length || p.land.length) && files.has(fileOf(p));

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
// Islands far away are moved closer, at the same scale: what part of the world, and where its middle goes (km from the middle of the map)
const INSETS = {
  PT: {middle: [-8, 39.560], boxes: [[[-31.450, 39.300, -30.950, 39.800], [-254, -80]], [[-28.950, 38.330, -26.950, 39.130], [-224, 72]], [[-25.950, 36.860, -24.720, 38], [-216, 208]], [[-17.350, 32.330, -16.200, 33.180], [-120, 340]], [[-16.150, 29.980, -15.780, 30.220], [0, 340]]]},
  ES: {middle: [-3.700, 40], boxes: [[[-18.400, 27.450, -13.250, 29.550], [-330, 640]]]},
};
let sight = null;  // how the map looks at the world now: its projection, the box to show, and what is made for it
const boxOf = points => points.reduce((b, [x, y]) => [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)], [1e9, 1e9, -1e9, -1e9]);
const join = boxes => boxOf(boxes.flatMap(b => [[b[0], b[1]], [b[2], b[3]]]));
const edgeOf = ([w, s, e, n], project) => boxOf(Array.from({length: 13}, (_, i) => i / 12).flatMap(t => [[w + (e - w) * t, s], [w + (e - w) * t, n], [w, s + (n - s) * t], [e, s + (n - s) * t]].map(project)).filter(Boolean));

function look(p) {
  const land = p.view ? null : fileOf(p), set = INSETS[land];
  if (p.code === WORLD) return {key: WORLD, project: equalEarth, insets: []};
  if (p.view) { const [w, s, e, n] = TREE.views[p.code]; return {key: p.code, project: lambert((w + e) / 2, (s + n) / 2), insets: []} }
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
  const {lines} = part.file, own = part.file.name === sight.key, groups = [], path = new Path2D(), outline = new Path2D();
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
    const box = boxOf(rings[0]), shape = new Path2D();
    for (const points of rings) for (const p of [path, shape]) { points.forEach(([x, y], k) => k ? p.lineTo(x, y) : p.moveTo(x, y)); p.closePath() }
    const outer = rings[0], step = Math.ceil(outer.length / 150), n = outer.length;
    const long = (box[2] - box[0] + box[3] - box[1]) / 30, apiece = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) > long;  // the corners of straight borders count too
    groups.push({box, shape, size: Math.hypot(box[2] - box[0], box[3] - box[1]), rings: [outer.filter((_, i) => i % step === 0 || apiece(outer[i], outer[(i + 1) % n]) || apiece(outer[i], outer[(i + n - 1) % n]))], area: Math.abs(outer.reduce((m, [x, y], i) => m + x * outer[(i + 1) % n][1] - outer[(i + 1) % n][0] * y, 0)) / 2});
  }
  // Islands join the nearest large land, or else each other; two large lands only if hardly any sea is between them
  groups.sort((a, b) => b.size - a.size);
  const most = groups[0]?.size || 0, apart = (a, b) => Math.hypot(Math.max(0, a[0] - b[2], b[0] - a[2]), Math.max(0, a[1] - b[3], b[1] - a[3])), found = groups.splice(0), large = q => q.size > most * .200;
  for (const g of found) {
    const near = groups.map(q => [apart(g.box, q.box), q]).filter(([far, q]) => far < (large(g) && large(q) ? .030 : .060) * most).sort((a, b) => a[0] - b[0])[0]?.[1];
    if (near) { near.shape.addPath(g.shape); near.rings.push(...g.rings); near.area += g.area; near.reach = join([near.reach || near.box, g.box]) } else groups.push(g);
  }
  for (const g of groups) if (g.reach) g.box = g.reach;
  const spot = q => { const inset = own && sight.insets.find(({box: b}) => q[0] >= b[0] && q[0] <= b[2] && q[1] >= b[1] && q[1] <= b[3]); return (inset || sight).project(q) };
  const shape = {path, groups, box: groups.length ? join(groups.map(g => g.box)) : null, mid: groups.length ? spot(part.mid) : null, room: part.mid[2], fit: groups.length && part.fit && spot(part.fit) ? [...spot(part.fit), part.fit[2]] : null};
  // Its outline has no line where the world's map is cut, at 180 degrees and at the south pole
  if (shape.box) for (const ring of part.polygons.flat()) for (const i of ring) uses(outline, part.file, i, own, spot);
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
  const path = new Path2D(), outline = new Path2D(), count = new Map(), own = parts[0].file.name === sight.key;
  for (const s of found) path.addPath(s.path);
  for (const q of parts) for (const i of q.polygons.flat(2)) count.set(i < 0 ? ~i : i, (count.get(i < 0 ? ~i : i) || 0) + 1);
  const spot = q => { const inset = own && sight.insets.find(({box: b}) => q[0] >= b[0] && q[0] <= b[2] && q[1] >= b[1] && q[1] <= b[3]); return (inset || sight).project(q) };
  for (const [i, n] of count) if (n === 1) uses(outline, parts[0].file, i, own, spot);
  const groups = [];
  for (const s of found) for (const g of s.groups) groups.push({box: g.box, shape: g.shape, rings: g.rings, area: g.area, size: Math.hypot(g.box[2] - g.box[0], g.box[3] - g.box[1])});
  const shape = {path, outline, groups: [], box: join(found.map(s => s.box)), mid: part?.mid[2] ? spot(part.mid) : null, room: part?.mid[2] || 0, fit: part?.fit && spot(part.fit) ? [...spot(part.fit), part.fit[2]] : null};
  // one flag for each group of islands
  const near = (a, b) => a[0] - 25 < b[2] && b[0] - 25 < a[2] && a[1] - 25 < b[3] && b[1] - 25 < a[3];
  for (const g of groups) {
    const mine = {shape: new Path2D(), box: g.box, rings: [...g.rings], area: g.area}; mine.shape.addPath(g.shape);
    for (let i; (i = shape.groups.findIndex(h => near(mine.box, h.box))) >= 0;) { const [h] = shape.groups.splice(i, 1); mine.shape.addPath(h.shape); mine.rings.push(...h.rings); mine.area += h.area; mine.box = join([mine.box, h.box]) }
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
  const box = ready(p) && whole(p).box, rooms = p.kids.map(q => (q.part?.mid[2] || 0) * at.k).sort((a, b) => a - b);
  if (box && visible(box) && (!open.view || rooms[rooms.length >> 1] > .300)) { if (p.part?.polygons.length || !p.part) out.under.push(p); p.kids.forEach(q => unfold(q, out)); out.over.push(p) } else out.shown.push(p);
}
// With everything shown, a country gives way to its parts only where most of these have a flag of their own
const parted = p => hasFile(p) && (p.parted ??= p.now != null || p.up.length > 0 || p.kids.filter(q => flagged(q) || q.part?.cloth || q.kids.length).length * 2 > p.kids.length);
function scene() {
  const out = {under: [], shown: [], over: [], muted: []};
  if (open.view) {
    const inside = new Set(open.kids);
    out.muted = open.code === WORLD ? [] : views[WORLD].kids.filter(p => !inside.has(p) && !(p.old && inside.has(p.old) && !p.old.scattered));
    for (const p of open.kids) all && parted(p) ? unfold(p, out) : out.shown.push(p);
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
  x.font = `${size}px ${apart.has(code) ? font(code) : '"Flags Revamp"'}`; x.fillStyle = "#000"; x.fillText(sequence(code), -x0 * size / 1000, y1 * size / 1000);
  if (apart.has(code) ? loaded.has(code.slice(0, 2)) : fontsReady) {
    pictures.set(key, c); held += c.width * c.height;
    for (const [k, old] of pictures) { if (held <= ROOM || old === c) break; held -= old.width * old.height; pictures.delete(k); old.width = 0 }
  }
  return c;
}
let fontsReady = false;
const wantFonts = async () => { await Promise.all([document.fonts.load('20px "Flags Revamp"', "\u{1f1f5}\u{1f1f9}"), document.fonts.load('20px "Flags Revamp"', tag("esct"))]).catch(() => {}); fontsReady = true; pictures.clear(); held = 0; redraw() };

// A flag is not stretched to its land: its cloth is woven anew in other proportions, and what is on it keeps its own (see flag_fit.py)
const designs = new Map(), pathOf = c => { const p = new Path2D(); for (let i = 0; i < c.length; i += 2) i ? p.lineTo(c[i], c[i + 1]) : p.moveTo(c[i], c[i + 1]); p.closePath(); return p };
function designOf(code) {
  if (designs.has(code)) return designs.get(code);
  const [size, kind, cloth, charges, main] = TREE.flags[code], sums = [0, 1].map(a => (cloth || []).flatMap(([, c]) => c.filter((_, i) => i % 2 === a)));
  const d = {W: size[2] - size[0], H: size[3] - size[1], kind: kind?.replace(/[+j]/, ""), jack: kind?.endsWith("j"), cross: kind?.endsWith("+"), cloth, main, stops: sums.map(v => [...new Set(v)].sort((a, b) => a - b).filter((x, i, all) => !i || x - all[i - 1] > 2)),
    charges: (charges || []).map(c => ({path: pathOf(c), box: boxOf(c.filter((_, i) => !(i % 2)).map((x, i) => [x, c[2 * i + 1]]))}))};
  if (code === "AU-VIC") { const [jack, ...signs] = d.charges, b = [0, 1, 2, 3].map(i => Math[i < 2 ? "min" : "max"](...signs.map(c => c.box[i]))); d.charges = [jack, {box: b, path: pathOf([b[0], b[1], b[2], b[1], b[2], b[3], b[0], b[3]])}] }  // the crown over the stars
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
    const x = fx((b[0] + b[2]) / 2), y = fy((b[1] + b[3]) / 2), w = (b[2] - b[0]) * u * .400, h = (b[3] - b[1]) * u * .400;
    if ((b[2] - b[0]) * (b[3] - b[1]) < .010 * d.W * d.H) return [0, 0, 1];
    const own = below(x, y), cost = (px, py, z) => Math.hypot(px - x, py - y) / Math.hypot(x1 - x0, y1 - y0) + (1 - z) * .500 + (g.jack && Math.abs(px - g.jack[0]) < g.jack[2] + w * z * 1.500 && Math.abs(py - g.jack[1]) < g.jack[3] + h * z * 1.500 ? .800 : 0) + placed.filter(([a, c, e]) => Math.hypot(px - a, py - c) < e + w * z * 1.250).length * .400 + [[0, 0], [-w, -h], [w, -h], [-w, h], [w, h], [0, -h * 1.150], [0, h * 1.150], [w * 1.150, 0], [-w * 1.150, 0]].filter(([a, c]) => !g.inside(px + a * z, py + c * z) || below(px + a * z, py + c * z) !== own).length * .250;
    let best = [cost(x, y, 1), 0, 0, 1];
    if (best[0]) for (const z of [1, .800, .620, .480]) for (let i = 1; i < 30; i++) for (let j = 1; j < 30; j++) { const px = x0 + (x1 - x0) * i / 30, py = y0 + (y1 - y0) * j / 30, c = cost(px, py, z); if (c < best[0] - .010) best = [c, px - x, py - y, z] }
    placed.push([x + best[1], y + best[2], w * best[3] * 1.250]);
    return best.slice(1);
  });
  ctx.restore();
  return moves;
}
const TURN = {CU: 20, NZ: -75, CL: 80, "US-HI": -20};  // degrees, for a flag that leans with a long land; all others stand upright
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
  if (!open.view || open.code === WORLD || !home) return null;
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
// The frame in which a flag is laid out. Across is along the parallels and down is along the meridians, so that the flag
// bends with the globe; it may also be turned. `go` leads from the frame to the map, `back` from the map to the frame
function lay(land, angle, cut) {
  if (land.laid?.cut === cut && land.laid.angle === angle) return land.laid;
  const b = cut || land.box, mid = [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2], {project} = sight, [lon, lat] = project.back?.(mid) || [0, 90], round = Math.abs(lat) < 78;
  const wide = R * RAD * Math.cos(lat * RAD), high = R * RAD, clamp = (v, m) => Math.max(-m, Math.min(m, v)), c = Math.cos(angle), s = Math.sin(angle);
  const go = (x, y) => { const u = (x - mid[0]) * c - (y - mid[1]) * s, v = (x - mid[0]) * s + (y - mid[1]) * c; return round ? project([lon + clamp(u / wide, 170), clamp(lat - v / high, 89.500)], true) : [mid[0] + u, mid[1] + v] };
  const back = q => {
    let u = q[0] - mid[0], v = q[1] - mid[1];
    if (round) { const [a, e] = project.back(q); u = ((a - lon + 540) % 360 - 180) * wide; v = (lat - e) * high }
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
  return land.laid = {cut, angle, go, back, box, cut0: cut ? boxOf(land.cut.seen.map(back)) : tail, inside: maskOf(rings, box)};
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
      small.fill(); const {data} = small.getImageData(0, 0, GRID, GRID); mask = new Uint8Array(GRID * GRID); for (let i = 0; i < mask.length; i++) mask[i] = data[i * 4 + 3] > 127 ? 1 : 0;
    }
    const i = Math.floor((x - x0) * kx), j = Math.floor((y - y0) * ky);
    return i >= 0 && j >= 0 && i < GRID && j < GRID && mask[j * GRID + i] === 1;
  };
}
// Flags whose parts belong together are laid over the land as they are, almost without stretching, so that what is most of all
// the flag (left, top, right, bottom, of 100) is on land. Beyond the flag its edges go on. Then: the part inside a frame
const LAID = {
  IR: [36, 30, 64, 70], BA: [12, 8, 96, 92], SI: [15, 8, 38, 70], PS: [0, 0, 52, 100], EH: [0, 0, 68, 100], KM: [0, 4, 46, 96], CV: [20, 24, 57, 100], BI: [22, 12, 78, 88],
  SZ: [12, 22, 88, 78], MW: [27, 0, 73, 66], GD: [0, 0, 100, 100], IO: [40, 6, 88, 94], DG: [40, 6, 88, 94], LK: [52, 16, 88, 84, 5, 9, 95, 91], ME: [30, 14, 70, 86, 4.500, 8, 95.500, 92], MV: [22, 20, 78, 80],
  "AU-NT": [4, 6, 88, 94], "AU-ACT": [4, 6, 92, 94], "CA-NL": [0, 0, 100, 100], "CA-PE": [6, 4, 90, 88, 0, 0, 92, 89], "CA-NS": [30, 20, 70, 80], "CA-NT": [28, 10, 72, 90], "US-CA": [6, 8, 94, 80], "US-AK": [10, 4, 90, 96],
  "US-MD": [10, 10, 90, 90], "US-NC": [2, 10, 36, 90], "US-RI": [16, 12, 84, 90, 5, 6, 95, 94], "US-WV": [22, 12, 78, 90, 8, 13, 92, 87], "US-WY": [22, 20, 78, 80, 10, 14, 90, 86], "US-FL": [28, 16, 72, 84],
  "BR-PE": [22, 8, 78, 92], "BR-ES": [18, 34, 82, 66], "BR-PI": [0, 0, 48, 55], "BR-RR": [24, 12, 76, 88], "BQ-SE": [18, 14, 82, 86, 4, 6, 96, 94], "GB-FLN": [6, 4, 94, 96], "GB-XCR": [6, 20, 94, 80], "GB-XCA": [0, 0, 80, 100],
  "GB-SRY": [0, 0, 100, 100], "GB-NBL": [0, 0, 100, 100], "PT-20": [0, 0, 76, 90], "PK-JK": [0, 0, 100, 100],
};
const COVER = new Set(["BA", "IO", "DG", "PS", "US-MD", "US-NC", "LK", "GB-NBL", "GB-SRY", "KM"]), PLAIN = new Set(["GD"]);  // cut sooner than going on beyond the edge; and those that go on in one colour
// Frames follow the coast: colour and width, in hundredths of the land's size, from the outside in
const FRAME = {NP: [["#003893", 3]], LK: [["#ffbe29", 5]], ME: [["#d3ae3b", 4.500]], "US-RI": [["#ffc20e", 3]], "US-WV": [["#003f73", 4.500]], "CA-PE": [["#ffffff", 2.500], ["#dd4a45", 2.500, 1]], "US-WY": [["#c10e2c", 5], ["#ffffff", 2.500]], "BQ-SE": [["#dc241f", 3.500]]};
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
  ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax)); ctx.translate(-fw / 2, -fh / 2);
  const n = Math.max(2, Math.round(image.height / 100));  // a little inside, where the colours are pure
  const xs = [[from[0] + n, 1, -far, far + e], [from[0], from[2], 0, fw], [from[0] + from[2] - n - 1, 1, fw - e, far]], ys = [[from[1] + n, 1, -far, far + e], [from[1], from[3], 0, fh], [from[1] + from[3] - n - 1, 1, fh - e, far]];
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
function wear(p, s) {
  const d = designOf(p.code), {W, H, main} = d;
  let largest = s.groups[0];
  for (const g of s.groups) if ((g.box[2] - g.box[0]) * (g.box[3] - g.box[1]) > (largest.box[2] - largest.box[0]) * (largest.box[3] - largest.box[1])) largest = g;
  let angle = (TURN[p.code] || 0) * Math.PI / 180;
  const part = largest && cutOf(largest);
  if (!angle && largest && (largest.upright == null || largest.of !== part))  // upright in the middle, and bent with the globe from there
    { const {go, box: a} = lay(largest, 0, null), b = part || a, q = go((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), e = go((b[0] + b[2]) / 2 + 1, (b[1] + b[3]) / 2); largest.upright = -Math.atan2(e[1] - q[1], e[0] - q[0]); largest.of = part }
  angle ||= largest?.upright || 0;
  for (const land of s.groups) {
    if (!visible(land.box)) continue;
    if (across(land.box) < 9 && toneOf(p.code)) { ctx.fillStyle = toneOf(p.code); ctx.fill(land.shape); continue }
    ctx.save(); ctx.clip(land.shape);
    const seen = cutOf(land), g = lay(land, angle, seen), cut = g.cut0, [x0, y0, x1, y1] = cut || g.box, w = x1 - x0, h = y1 - y0, sx = w / W, sy = h / H;
    if (LAID[p.code]) { overlay(p, d, land, g, cut || g.box, seen); if (FRAME[p.code]) frame(p, land, largest.box); ctx.restore(); continue }
    if (!d.cloth) {  // as it is, cut at the edges
      const b = seen || land.box, a = (b[2] - b[0]) / W, c = (b[3] - b[1]) / H, across = Math.max(a, c / 1.500), down = Math.max(c, a / 1.500);  // a little stretched sooner than cut
      ctx.drawImage(picture(p.code, H * down * at.k * ratio), b[0], (b[1] + b[3] - H * down) / 2, W * across, H * down); ctx.restore();
      continue;
    }
    let fx = v => x0 + v * sx, fy = v => y0 + v * sy, u = Math.min(sx, sy), rigid = null, loose = !main;
    if (main) {
      const mw = main[2] - main[0], mh = main[3] - main[1], mx = (main[0] + main[2]) / 2, my = (main[1] + main[3]) / 2, own = land === largest && s.fit && g.back(s.fit), home = own && (!cut || (own[0] > x0 && own[0] < x1 && own[1] > y0 && own[1] < y1)) && [...own, s.fit[2]];
      if (home && !cut && !g.middle) {  // the middle of the box, if there is about as much room: a square state
        const q = [(x0 + x1) / 2, (y0 + y1) / 2], e = Math.min(home[2] * .880, w * .420, h * .420);
        ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); g.middle = [...Array(12).keys()].every(k => g.inside(q[0] + e * Math.cos(k * Math.PI / 6), q[1] + e * Math.sin(k * Math.PI / 6))) ? q : home; ctx.restore();
      }
      if (home && g.middle) [home[0], home[1]] = g.middle;
      const [cx, cy, r] = home || [(x0 + x1) / 2, (y0 + y1) / 2, .4 * Math.min(h, w * mh / mw)];
      u = Math.min(r * 1.950 / mh, r * 2.250 / mw, d.kind === "plain" ? Math.max(sx, sy) : Math.sqrt(sx * sy) * 1.120);
      rigid = [mx, my, cx, cy];
      if (d.kind === "plain" && home && mw < .650 * W) {  // all of it on the land, letters too, near the middle, and smaller if it has to be
        g.whole ||= (() => {
          const m = [(x0 + x1) / 2, (y0 + y1) / 2]; let best = null;
          ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
          for (const z of sy > 1.400 * sx || sx > 1.400 * sy ? [1.700, 1.500, 1.300, 1.150, 1, .900, .800, .700, .600] : [1, .900, .800, .700, .600]) {  // larger on a long land: the eagle of Albania
            const a = mw * u * z * .520, b = mh * u * z * .520, edge = [[-1, -1], [1, -1], [1, 1], [-1, 1], [0, -1], [0, 1], [-1, 0], [1, 0], [-.500, -1], [.500, -1], [-.500, 1], [.500, 1], [.750, -1], [-.750, -1]];
            for (let i = 4; i <= 36; i++) for (let j = 4; j <= 36; j++) { const q = [x0 + w * i / 40, y0 + h * j / 40], far = Math.hypot(q[0] - m[0], q[1] - m[1]) / Math.hypot(w, h) + (1 - z) * .350; if ((!best || far < best[3]) && edge.every(([c, e]) => g.inside(q[0] + a * c, q[1] + b * e))) best = [...q, z, far] }
            if (best?.[3] < .100) break;
          }
          ctx.restore();
          return best || [cx, cy, 1];
        })();
        u *= g.whole[2]; rigid = [mx, my, g.whole[0], g.whole[1]];
      }
      if (d.kind === "plain" && Math.hypot(mx / W - .5, my / H - .5) > .140) {
        u = Math.sqrt(sx * sy) * .900;
        const spot = g.seat ||= seat(g, g.box, [x0 + mx * sx, y0 + my * sy], mw * u / 2, mh * u / 2);
        rigid = [mx, my, ...spot];
      }
      if (d.kind === "axis") {
        const stops = (c, half, m0, m1, end, a, b) => bend([[0, Math.min(a, c - half * 1.050)], [m0, c - half], [m1, c + half], [end, Math.max(b, c + half * 1.050)]]);
        fx = stops(cx, mw * u / 2, main[0], main[2], W, x0, x1); fy = stops(cy, mh * u / 2, main[1], main[3], H, y0, y1);
      } else {
        const wide = Math.max((cx - x0) / mx, (x1 - cx) / (W - mx)), high = Math.max((cy - y0) / my, (y1 - cy) / (H - my));
        if (d.kind === "free" && Math.max(wide / sx, high / sy) > 1.700) { rigid = [mx, my, fx(mx), fy(my)]; loose = true } else { fx = v => cx + (v - mx) * wide; fy = v => cy + (v - my) * high }
      }
    } else if (d.cross && d.kind === "axis") {  // in its own proportions around a crossing on the land; the fields go on to the edges
      const own = d.arms ||= d.stops.map((v, i) => { const inner = v.filter(q => q > 2 && q < [W, H][i] - 2 && (d.kind === "axis" || Math.abs(q / [W, H][i] - .5) < .200)); return inner.length ? [Math.min(...inner), Math.max(...inner)] : [[W, H][i] / 2, [W, H][i] / 2] });
      const mx = (own[0][0] + own[0][1]) / 2, my = (own[1][0] + own[1][1]) / 2, mean = Math.sqrt(sx * sy) * 1.150;
      const [cx, cy] = g.seat ||= seat(g, [x0, y0, x1, y1], [x0 + mx * sx, y0 + my * sy], H * mean * .150, H * mean * .150, .200);
      let r = 0;  // how far the land goes on around the crossing
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
      for (let k = 0; k < 8; k++) { let q = 0; const c = Math.cos(k * Math.PI / 4), n = Math.sin(k * Math.PI / 4), step = Math.hypot(w, h) / 100; while (q < 100 && g.inside(cx + c * q * step, cy + n * q * step)) q++; r += q * step / 8 }
      ctx.restore();
      u = Math.min(mean, 1.900 * r / H);
      const stops = (c, [a, b], m, end, from, to) => bend([[0, Math.min(from, c - (m - a) * u - 1)], ...(b > a ? [[a, c - (m - a) * u], [b, c + (b - m) * u]] : [[m, c]]), [end, Math.max(to, c + (b - m) * u + 1)]]);
      fx = stops(cx, own[0], mx, W, x0, x1); fy = stops(cy, own[1], my, H, y0, y1);
    } else if (d.kind === "free" && !cut) {  // slanted lines: what does not fit is cut off sooner than squeezed
      const own = d.cloth.at(-1)?.[1].filter((_, i) => !(i % 2)) || [], most = d.cross ? 3 : d.cloth.length === 2 && !d.charges.length && Math.min(...own) > 2 ? 9 : 1.500, tall = sy / sx > most ? sy / most : sx, flat = sx / sy > most ? sx / most : sy;
      d.hoist ??= d.cloth.some(([, c]) => { const px = c.filter((_, i) => !(i % 2)), py = c.filter((_, i) => i % 2); return Math.min(...px) < 2 && Math.max(...px) < W * .750 && Math.max(...py) - Math.min(...py) > H * .500 });
      const left = d.hoist ? x0 : (x0 + x1 - W * tall) / 2, up = (y0 + y1 - H * flat) / 2;
      fx = v => left + v * tall; fy = v => up + v * flat; u = Math.min(tall, flat) * .400 + Math.sqrt(tall * flat) * .600;
    }
    if (cut) { const [ex, ey] = [fx, fy]; fx = v => v < 1.500 ? Math.min(g.box[0], x0) : v > W - 1.500 ? Math.max(g.box[2], x1) : ex(v); fy = v => v < 1.500 ? Math.min(g.box[1], y0) : v > H - 1.500 ? Math.max(g.box[3], y1) : ey(v) }
    ctx.fillStyle = "#fff"; ctx.fill(land.shape);  // behind a flag with notches: Ohio
    for (const [colour, path] of g.cloth ||= clothOf(d, g, fx, fy)) { ctx.fillStyle = colour; ctx.fill(path) }
    if (loose && !g.moves && (d.jack || d.charges.length < 7) && across(land.box) > 22) g.moves = settle(d, g, fx, fy, u);
    if (rigid && g.moves) rigid = [rigid[0], rigid[1], rigid[2] + g.moves[0][0], rigid[3] + g.moves[0][1]];
    let image;
    for (const [n, {path, box: b}] of d.charges.entries()) {
      const mx = (b[0] + b[2]) / 2, my = (b[1] + b[3]) / 2, own = rigid && (d.kind === "plain" || (mx > main[0] && mx < main[2] && my > main[1] && my < main[3]));
      if (!d.jack && (b[3] - b[1] > .700 * H && b[2] - b[0] < .300 * W) || (b[2] - b[0] > .700 * W && b[3] - b[1] < .300 * H)) {  // along a side: as long as the cloth, bent with it
        const down = b[3] - b[1] > b[2] - b[0], from = b[down ? 1 : 0], span = b[down ? 3 : 2] - from, n = 12;
        image ||= picture(p.code, H * u * at.k * ratio);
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
      const size = (g.moves?.[n][2] || 1) * (own || !rigid ? u : Math.min(u, (fx(b[2]) - fx(b[0])) / (b[2] - b[0]), (fy(b[3]) - fy(b[1])) / (b[3] - b[1]))), [px, py] = own ? [rigid[2] + (mx - rigid[0]) * u, rigid[3] + (my - rigid[1]) * u] : [fx(mx) + (g.moves?.[n][0] || 0), fy(my) + (g.moves?.[n][1] || 0)];
      if (land === largest) (g.placed = n && g.placed || []).push([n, px, py, (b[2] - b[0]) * size, (b[3] - b[1]) * size]);
      if (Math.max(b[2] - b[0], b[3] - b[1]) * size * at.k < .8) continue;
      image ||= picture(p.code, H * u * at.k * ratio);
      const [ax, ay] = g.go(px, py), [bx, by] = g.go(px + 1, py);
      ctx.save(); ctx.translate(ax, ay); ctx.rotate(Math.atan2(by - ay, bx - ax)); ctx.scale(size, size); ctx.translate(-mx, -my); ctx.clip(path); ctx.drawImage(image, 0, 0, W, H); ctx.restore();
    }
    if (FRAME[p.code]) frame(p, land, largest.box);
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
const redraw = () => { stale = true; show() };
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
  begin(); work(30); put(); show();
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
function* paint({under, borders, around, lands, small, arms, few, least, r}) {
  const dim = night(), {x, y, k} = at, sea = dim ? "#1c2a33" : "#dbe7ee", land = dim ? "#39424a" : "#f4f0e4", coast = dim ? "#5f7683" : "#93aab6", line = (path, w, c = INK) => { ctx.strokeStyle = c; ctx.lineWidth = w / k; ctx.stroke(path) };
  if (sight.key === WORLD) {  // the edge of the world
    const rim = sight.rim ||= (() => { const p = new Path2D(), q = []; for (let a = -90; a <= 90; a += 2) q.push(equalEarth([180, a])); for (let a = 90; a >= -90; a -= 2) q.push(equalEarth([-180, a])); q.forEach((c, i) => i ? p.lineTo(...c) : p.moveTo(...c)); p.closePath(); return p })();
    ctx.fillStyle = dim ? "#22343f" : "#cddfe9"; ctx.fill(rim);
  }
  // what is around, then what lies below the open parts
  for (const [, s] of around) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .7, coast); yield }
  for (const p of under) for (const part of p.up ? [] : [p.world, ...(files.get(fileOf(p))?.land || [])]) { if (sight.insets.length && part === p.world) continue; const s = shapeOf(part); if (s.box) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .5, coast) } yield }
  for (const i of sight.insets) { ctx.fillStyle = sea; ctx.strokeStyle = coast; ctx.lineWidth = 1 / k; ctx.beginPath(); ctx.roundRect(i.frame[0], i.frame[1], i.frame[2] - i.frame[0], i.frame[3] - i.frame[1], 5); ctx.fill(); ctx.stroke() }
  if (sight.insets.length) for (const [p, s] of around) if (fileOf(p) === sight.key) { ctx.fillStyle = land; ctx.fill(s.path); line(s.outline, .7, coast) }
  for (const p of under) if (p.up && p.part?.polygons.length && flagged(p)) { ctx.globalAlpha = .28; wear(p, whole(p)); ctx.globalAlpha = 1; yield }
  for (const [p, s] of lands) {
    if (p.part?.cloth) dress(p, s);
    else if (flagged(p)) { const tone = across(s.box) < 7 && toneOf(p.code); if (tone) { ctx.fillStyle = tone; ctx.fill(s.path) } else wear(p, s) }
    else { ctx.fillStyle = p.up ? tint(p) : land; ctx.fill(s.path) }
    yield;
  }
  const thick = Math.min(1.600, Math.max(.8, k / (home?.k || k)));
  for (const [, s] of lands) { line(s.outline, (borders.length ? .5 : .8) * thick * Math.min(1, across(s.box) / 9)); yield }
  for (const p of borders) { line(whole(p).outline, (open.view ? .900 : p.up ? 1.300 : 1.900) * thick); yield }
  // Arms last, the small ones above the large: every town shows its own, even if they are larger than its land
  for (const [p, s] of arms) {
    const image = sheets[p.part.file.sheet], high = Math.max(s.room * 1.800, (few ? least : Math.min(least, Math.max(7, s.room * 2.400 * k))) / k), wide = high * CELL[0] / CELL[1];
    if (high * k > 4 && image?.complete && image.naturalWidth) ctx.drawImage(image, p.part.cell % COLUMNS * CELL[0], Math.floor(p.part.cell / COLUMNS) * CELL[1], ...CELL, s.mid[0] - wide / 2, s.mid[1] - high / 2, wide, high);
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
}

// ---- Moving
const limits = () => [home.k * .8, Math.max(home.k * 40, 6)];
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
  if (p.code === WORLD) return edgeOf([-180, -58, 180, 84], equalEarth);
  if (p.view) return edgeOf(TREE.views[p.code], sight.project);
  const s = whole(p);
  if (p.scattered) return s.box;
  if (sight.insets.length && !p.up) return join([...sight.insets.map(i => i.frame), s.box]);
  const large = s.groups.map(g => [g, (g.box[2] - g.box[0]) * (g.box[3] - g.box[1])]).sort((a, b) => b[1] - a[1]);
  const most = large.filter(([, a]) => a > large[0][1] * .015 || large.length < 3).slice(0, p.code === "US" ? 2 : 6).reduce((b, [g]) => join([b, g.box]), large[0][0].box), size = b => (b[2] - b[0]) * (b[3] - b[1]);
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

// ---- Opening a place
let turn = 0;
async function enter(p, then) {
  const mine = ++turn, land = p.view ? null : country(p);
  try { await load("world"); if (p.code === PAST) await load("IN-past"); if (land && hasFile(land)) await load(fileOf(land)) } catch { if (mine === turn) $("say").textContent = T.offline; return false }
  if (mine !== turn) return false;
  const next = look(p), anchor = p.view ? null : land, was = sight && anchor && whole(anchor).box, old = at;
  if (p.view) from = p.code; else if (land.now) from = PAST; else if (from !== WORLD && !TREE.within[from].includes(land.code)) from = WORLD;
  open = p; over = null;
  if (!sight || sight.key !== next.key) {
    sight = {...next, made: new Map()};
    if (was) {  // stay where the country was on the screen
      const now = whole(anchor).box, k = old.k * Math.max(was[2] - was[0], was[3] - was[1]) / Math.max(now[2] - now[0], now[3] - now[1]);
      at = {k, x: old.x + old.k * (was[0] + was[2]) / 2 - k * (now[0] + now[2]) / 2, y: old.y + old.k * (was[1] + was[3]) / 2 - k * (now[1] + now[3]) / 2};
    }
  }
  bars(); list();
  home = {box: mainBox(p)}; home.reach = p.view ? home.box : join([home.box, whole(p).box]);
  home = {...home, ...fit(home.box)};
  $("map").dataset.open = p.code;
  if (then) then(); else if (width && was) fly(home); else { at = {k: home.k, x: home.x, y: home.y}; moved = false; resize() }
  if (all) unveil();
  return true;
}
let fetching = 0;
async function unveil() {  // the files of what is large enough on the screen to show its parts, four at a time
  if (!all) return;
  const room = p => { const s = whole(p); return s.box && visible(s.box) ? across(s.box) : 0 };
  const need = (open.view ? open.kids.map(p => [p, room(p)]).filter(([, a]) => a > 9).sort((a, b) => b[1] - a[1]).map(([p]) => p) : [country(open)]).filter(hasFile).map(fileOf).filter(c => !files.has(c) && !waiting.has(c));
  await Promise.all(Array.from({length: Math.max(0, 4 - fetching)}, async () => { fetching++; for (let c; all && (c = need.shift());) { await load(c).catch(() => {}); redraw() } fetching-- }));
}
const settled = () => { if (all && !fetching) unveil() };
function bars() {
  const steps = open.view ? [views[WORLD], ...(open.code === WORLD ? [] : [open])] : [views[WORLD], ...(from === WORLD ? [] : [views[from]]), ...path(open)];
  $("path").innerHTML = steps.map((p, i) => i < steps.length - 1 ? `<button data-open="${p.code}">${esc(p.name)}</button><span aria-hidden="true">›</span>` : `<b aria-current="location">${esc(p.name)}</b>`).join("");
  $("path").scrollLeft = 1e4;
  $("views").hidden = !open.view;
  $("views").innerHTML = order.map(c => views[c]).map(v => `<button data-open="${v.code}" aria-pressed="${v === open}">${esc(v.name)}</button>`).join("");
  const now = $("views").querySelector("[aria-pressed=true]"), room = $("views"); if (now) room.scrollLeft = now.offsetLeft + now.offsetWidth / 2 - room.clientWidth / 2;
  const more = open.view ? open.kids.some(p => p.kids.length) : open.kids.some(p => p.kids.length);
  $("all").hidden = !more; $("all").setAttribute("aria-pressed", all);
}

// ---- The card of a place
const fonts = new Map(), loaded = new Set(), font = code => {
  const id = code.startsWith("PT-") ? code.slice(0, 5) : code.slice(0, 2);
  if (!fonts.has(id)) { const f = new FontFace(`Towns ${id}`, `url(towns/${id}.woff2)`); document.fonts.add(f); fonts.set(id, f.load().then(() => { loaded.add(id); redraw() }, () => fonts.delete(id))) }
  return `"Towns ${id}"`;
};
const when = date => { if (!Intl.DateTimeFormat.supportedLocalesOf(lang).length) return date.replace(/-/g, "/"); const parts = date.split("-").map(Number); return new Date(Date.UTC(parts[0], parts[1] - 1, parts[2])).toLocaleDateString(lang === "en" ? "en-GB" : lang, {day: "numeric", month: "long", year: "numeric", timeZone: "UTC"}) };
const inPortugal = p => p.code.startsWith("PT-") || p.code.startsWith("PT."), district = p => /^PT-(0\d|1[0-8])$/.test(p.code) ? T.district.replace("{}", p.name) : p.name;
function cite(p) {
  const [paper, number, series, date, extra] = p.part?.source || [];
  return p.part?.source === "later" ? T.later : p.part?.source ? T.published.replace("{}", `${paper}${number ? ` ${number}` : ""}${series ? `, ${series[0]}.ª série${series[1] ? ` ${series[1]}` : ""}` : ""}${extra ? `, ${extra}.º suplemento` : ""}, ${when(date)}`) : T.unpublished;
}
function card(p) {
  $("town").hidden = !p; $("say").hidden = !!p;
  if (!p) return;
  const town = isTown(p), capital = p.part?.capital, worn = capital || p.code, flag = town || capital || flagged(p), old = town && !inPortugal(p), up = path(p).slice(0, -1).reverse().map(district).join(", "), count = p.kids.length;
  const note = capital ? T.capital.replace("{}", places.get(capital).name) : town ? (old ? T.historical + " " : "") + cite(p) : p.now ? T.ruled.replace("{}", p.year) : flag ? "" : T.flagless;
  const more = (p.now && TREE.more[p.now.code] || []).map(c => `<figure><i style='font-family:${font(c)}' aria-hidden="true">${tag(c.replace("-", ""))}</i><figcaption>${esc(T[c.slice(3)])}</figcaption><button data-copy="${c}">${T.copy}</button></figure>`).join("");
  $("town").innerHTML = (flag ? `<i id="flag"${town || capital || apart.has(worn) ? ` style='font-family:${font(worn)}'` : ""} aria-hidden="true">${sequence(worn)}</i>` : "") +
    `<h2>${esc(p.up ? district(p) : p.name)}</h2><div>${p.today || up ? `<p>${esc(p.today ? T.today.replace("{}", p.today) : "")}${p.today && up ? "<br>" : ""}${esc(up)}</p>` : ""}${note ? `<small>${esc(note)}</small>` : ""}</div>` +
    `<div class="do">${flag ? `<button data-copy="${worn}">${T.copy}</button>` : ""}${count && open !== p ? `<button data-open="${p.code}" class="plain">${esc(T.open.replace("{}", count))}</button>` : ""}${p.old ? `<button data-open="${p.old.code}" class="plain">${esc(T.before.replace("{}", p.old.year))}</button>` : p.now ? `<button data-open="${p.now.code}" class="plain">${esc(T.now)}</button>` : ""}</div><small id="note" role="status"></small>` +
    (more ? `<details class="more"><summary>${esc(T.colony)}</summary><div>${more}</div></details>` : "") + `<button id="close" aria-label="${T.close}">×</button>`;
  $("town").classList.toggle("bare", !flag);
  document.body.classList.remove("listing"); $("open").setAttribute("aria-expanded", false); $("open").textContent = T.list;
  document.querySelector("aside").scrollTop = 0;
}
const address = () => { try { history.replaceState(null, "", (chosen || open).code === WORLD ? location.pathname + location.search : `#${(chosen || open).code}`) } catch {} };
// Choose a place. One with parts opens; one that is not in what is open opens what it is part of.
async function choose(p, move = true) {
  chosen = p;
  if (p) {
    const target = p.kids.length ? p : p.up ? places.get(p.up) : open.view && open.kids.includes(p) ? open : open.view ? views[WORLD] : p;
    if (!files.has(p.up ? fileOf(p) : "world") || (target !== open && !(all && within(p, open)))) {
      const stay = target.up && !target.view && p !== target;
      if (!await enter(target, p !== target ? () => {} : null)) return;
      move ||= stay || p !== target;
    } else if (p === open) move = false;
    else if (all && open.view) move = true;  // from the world straight to the part
  }
  card(p); mark(); resize(); address();
  if (p && move && p !== open) { const size = b => (b[2] - b[0]) * (b[3] - b[1]), b = p.up ? whole(p).box : whole(p).groups.map(g => g.box).reduce((a, c) => size(c) > size(a) ? c : a, [0, 0, 0, 0]), w = Math.max(b[2] - b[0], 8 / Math.max(home.k, .02)), h = Math.max(b[3] - b[1], 8 / Math.max(home.k, .02)), x = (b[0] + b[2]) / 2, y = (b[1] + b[3]) / 2; fly(fit([x - w * 1.500, y - h * 1.500, x + w * 1.500, y + h * 1.500], 0)) }
}
const within = (p, q) => q.view ? q.kids.includes(country(p)) : path(p).includes(q);
const mark = () => { for (const b of $("list").querySelectorAll("[data-n]")) b.toggleAttribute("aria-current", chosen?.code === b.dataset.n) };

// ---- The list and the search
function row(p) { const flag = !isTown(p) && flagged(p); return `<button data-n="${p.code}">${flag ? `<i${apart.has(p.code) ? ` style='font-family:${font(p.code)}'` : ""} aria-hidden="true">${sequence(p.code)}</i>` : ""}<span>${esc(p.today ? `${p.name} (${p.today})` : p.name)}</span>${p.kids.length ? `<small>${p.kids.length}</small>` : ""}</button>` }
function list() {
  const words = plain($("search").value.trim()).split(/\s+/).filter(Boolean), by = (a, b) => sort(a.name, b.name);
  $("clear").hidden = !$("search").value;
  if (narrow.matches && !document.body.classList.contains("listing")) { $("list").textContent = ""; return }  // a phone does not see it now
  if (words.length) {
    const found = [...places.values()].filter(p => words.every(w => ` ${p.plain}`.includes(` ${w}`)) || p.code.toLowerCase() === words.join("-"));
    const score = p => (p.plain.startsWith(words.join(" ")) ? 0 : 2) + (p.plain.split(" ")[0] === words[0] ? 0 : 1) + path(p).length / 10;
    found.sort((a, b) => score(a) - score(b) || by(a, b));
    $("list").innerHTML = found.slice(0, 80).map(p => row(p).replace("</span>", p.up ? ` <em>${esc(path(p).slice(0, -1).reverse().map(q => q.name).join(", "))}</em></span>` : "</span>")).join("") || `<p id="none">${T.none}</p>`;
  } else {
    const group = p => { const inner = p.kids.filter(q => q.kids.length), rest = p.kids.filter(q => !q.kids.length || !all); return [rest, all ? inner : []] };
    const html = p => { const [rest, inner] = group(p); return [...rest].sort(by).map(row).join("") + [...inner].sort(by).map(q => `<h3><button data-n="${q.code}">${esc(district(q))}</button></h3>${html(q)}`).join("") };
    const shown = open.view || open.kids.length ? open : open.up ? places.get(open.up) : views[from];
    $("list").innerHTML = html(shown);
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
const hold = () => { const p = [...fingers.values()]; grip = p.length ? {at, mid: p.length > 1 ? [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2] : p[0], wide: p.length > 1 ? Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) : 0} : null };
canvas.onpointerdown = e => { if (!home) return; cancelAnimationFrame(flight); try { canvas.setPointerCapture(e.pointerId) } catch {} if (!fingers.size) travelled = 0; fingers.set(e.pointerId, spot(e)); if (fingers.size > 1) travelled = 99; hold() };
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
  const by = q.length > 1 && grip.wide ? Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) / grip.wide : 1, z = zoom(by, ...grip.mid, grip.at);
  go({k: z.k, x: z.x + mid[0] - grip.mid[0], y: z.y + mid[1] - grip.mid[1]});
};
canvas.onpointerup = canvas.onpointercancel = e => {
  if (!fingers.delete(e.pointerId)) return;
  hold(); canvas.classList.remove("drag");
  if (e.type === "pointerup" && !fingers.size && travelled < 7) { const t = hit(...spot(e)); if (t || chosen) choose(t, false) }
};
canvas.onpointerleave = () => { if (over) { over = null; show() } $("tip").hidden = true };
canvas.addEventListener("wheel", e => { e.preventDefault(); if (!home) return; cancelAnimationFrame(flight); moved = true; go(zoom(Math.exp(-e.deltaY * (e.deltaMode ? 30 : 1) * (e.ctrlKey ? .01 : .0018)), ...spot(e))) }, {passive: false});
const back = () => { const p = open.view ? views[WORLD] : open.up ? places.get(open.up) : views[from]; if (p !== open) { chosen = null; card(null); enter(p).then(address) } };
canvas.onkeydown = e => {
  const by = {ArrowLeft: [80, 0], ArrowRight: [-80, 0], ArrowUp: [0, 80], ArrowDown: [0, -80]}[e.key];
  if (by) { moved = true; go({...at, x: at.x + by[0], y: at.y + by[1]}) } else if (e.key === "+" || e.key === "=") fly(zoom(1.600)); else if (e.key === "-") fly(zoom(1 / 1.600)); else if (e.key === "Escape" || e.key === "Backspace") back(); else return;
  e.preventDefault();
};
$("zoom").onclick = e => { const z = e.target.dataset.z; if (z === "all") fly(home); else if (z) fly(zoom(z === "in" ? 1.800 : 1 / 1.800)) };
const opener = e => { const b = e.target.closest("[data-open]"); if (b) { const p = find(b.dataset.open); if (p.view) { chosen = null; card(null); enter(p).then(address) } else choose(p) } };
$("path").onclick = $("views").onclick = opener;
$("all").onclick = () => { all = !all; bars(); list(); redraw(); if (all) unveil() };
$("list").onclick = e => { const b = e.target.closest("[data-n]"); if (b) choose(places.get(b.dataset.n)) };
$("open").onclick = () => listing(!document.body.classList.contains("listing"));
$("search").oninput = () => { list(); if (!document.body.classList.contains("listing")) listing(true) };
$("search").onkeydown = e => { const first = $("list").querySelector("[data-n]"); if (e.key === "Enter" && first && $("search").value.trim()) { choose(places.get(first.dataset.n)); $("search").blur() } };
$("clear").onclick = () => { $("search").value = ""; list(); $("search").focus() };
$("town").onclick = async e => {
  if (e.target.id === "close") return choose(null);
  opener(e);
  const code = e.target.dataset.copy;
  if (code) { const done = await copy(sequence(code)); $("note").textContent = done ? `${T.copied}. ${code.length > 6 || apart.has(code) ? T.note.replace("{}", apart.has(code) ? "Flags Revamp Regions" : code.startsWith("PT-") ? "Flags Revamp Towns" : "Flags Revamp Overseas Towns") : ""}` : T.failed }
};
dark.onchange = redraw; narrow.onchange = list;
new MutationObserver(redraw).observe(document.documentElement, {attributeFilter: ["data-theme"]});
new ResizeObserver(resize).observe($("map"));
const there = () => { const h = decodeURIComponent(location.hash.slice(1)); return h.toLowerCase() === "europe" ? views[150] : find(h) || find(h.toUpperCase()) || places.get(`PT-${h}`) || null };
const start = async () => { const p = there(); if (p && !p.view) { await enter(p.kids.length ? p : p.up ? places.get(p.up) : views[WORLD], p.kids.length ? null : () => { at = {k: home.k, x: home.x, y: home.y} }); await choose(p) } else await enter(p || views[WORLD]) };
globalThis.MAPS = {places, views, choose, spot: p => { const m = whole(p).mid; return [m[0] * at.k + at.x, m[1] * at.k + at.y] }, check: (code, steps = 26) => { const p = places.get(code), out = []; for (const g of whole(p).groups) if (g.laid?.placed) for (const [n, x, y, w, h] of g.laid.placed) { let on = 0; for (let i = 0; i < steps; i++) for (let j = 0; j < steps; j++) on += g.laid.inside(x + (i / (steps - 1) - .500) * w, y + (j / (steps - 1) - .500) * h); out.push([n, Math.round(100 * on / steps ** 2), Math.round(1000 * w * h / ((g.box[2] - g.box[0]) * (g.box[3] - g.box[1]))) / 1000]) } return out }, state: () => ({open: open.code, chosen: chosen?.code, all, shown: drawn.map(([p]) => p.code), at, still: !asked && !job}), hit};  // for the tests
addEventListener("hashchange", start);
start(); wantFonts();
}
