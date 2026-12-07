// Nudge diagram points to remove drawing problems found by the audit (lines through points, crowded labels).
// Writes build/extra/diagram_fixes.json: { "<kind>:<id>": { "<node id>": [x, y] } }, which build/assemble.py applies.
//   node build/diagram_fix.js
// A move is kept only if it lowers the problem count summed over English and every translation, and it keeps the
// diagram rules: points inside 10..190 x 10..110, at least 14 apart, and inside the same box (group) as before.
const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
eval(fs.readFileSync(path.join(ROOT, "assets", "diagram.js"), "utf8"));
const D = window.FGDiagram;
const read = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf8"));
const OUT = path.join(ROOT, "build", "extra", "diagram_fixes.json");
const existing = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, "utf8")) : {};

const langs = ["es", "zh-Hans", "hi", "bn"].map(l => read(`i18n/${l}.json`));
const translators = [s => s, ...langs.map(ui => s => ui[s] || s)];

function diagrams() {
  const out = [];
  for (const p of read("patterns.json").patterns) out.push(["pattern:" + p.id, p.diagram]);
  for (const w of read("data/works.json")) out.push(["work:" + w.id, w.diagram]);
  for (const it of read("data/traditions.json").items || []) if (it.diagram) out.push(["tradition:" + it.id, it.diagram]);
  for (const part of read("data/primer.json").parts || []) out.push(["primer:" + part.id, part.diagram]);
  for (const w of (read("data/primer.json").ways || {}).items || []) out.push(["primer:" + "way-" + w.id, w.diagram]);
  return out;
}

function score(d) {
  let s = 0;
  for (const tx of translators) for (const [kind] of D.audit(d, tx)) s += kind === "line-through-point" ? 5 : 1;
  return s;
}

function groupOf(d, n) {
  return (d.groups || []).find(g => n.x >= g.x && n.x <= g.x + g.w && n.y >= g.y && n.y <= g.y + g.h) || null;
}

function valid(d, n, x, y, g) {
  if (x < 10 || x > 190 || y < 10 || y > 110) return false;
  if (g && !(x >= g.x + 4 && x <= g.x + g.w - 4 && y >= g.y + 4 && y <= g.y + g.h - 4)) return false;
  if (!g && (d.groups || []).some(o => x >= o.x && x <= o.x + o.w && y >= o.y && y <= o.y + o.h)) return false;
  return d.nodes.every(m => m === n || Math.hypot(m.x - x, m.y - y) >= 14);
}

const fixes = {};
let before = 0, after = 0, moved = 0;
for (const [key, d0] of diagrams()) {
  if (!d0 || !d0.nodes) continue;
  const d = JSON.parse(JSON.stringify(d0));
  let cur = score(d);
  before += cur;
  if (!cur) { after += 0; continue; }
  const home = Object.fromEntries(d.nodes.map(n => [n.id, groupOf(d, n)]));
  const steps = [];
  for (let dx = -15; dx <= 15; dx += 3) for (let dy = -15; dy <= 15; dy += 3) if (dx || dy) steps.push([dx, dy]);
  steps.sort((a, b) => Math.hypot(...a) - Math.hypot(...b));
  for (let iter = 0; iter < 25 && cur > 0; iter++) {
    let best = null;
    for (const n of d.nodes) {
      const ox = n.x, oy = n.y, g = home[n.id];
      for (const [dx, dy] of steps) {
        const x = ox + dx, y = oy + dy;
        if (!valid(d, n, x, y, g)) continue;
        n.x = x; n.y = y;
        const s = score(d) + Math.hypot(dx, dy) * 0.02;   // prefer small moves
        n.x = ox; n.y = oy;
        if (s < cur - 0.5 && (!best || s < best.s)) best = { n, x, y, s };
      }
    }
    if (!best) break;
    best.n.x = best.x; best.n.y = best.y;
    cur = score(d);
  }
  after += cur;
  const changes = {};
  d.nodes.forEach((n, i) => { const o = d0.nodes[i]; if (n.x !== o.x || n.y !== o.y) changes[n.id] = [n.x, n.y]; });
  if (Object.keys(changes).length) { fixes[key] = changes; moved += Object.keys(changes).length; }
}
// keep fixes for diagrams that are already clean because an earlier run fixed them (assemble applies them first)
const merged = Object.assign({}, existing);
for (const [k, v] of Object.entries(fixes)) merged[k] = Object.assign({}, merged[k] || {}, v);
fs.writeFileSync(OUT, JSON.stringify(merged, null, 1) + "\n");
console.log(`weighted problems: ${before} -> ${after}; moved ${moved} points in ${Object.keys(fixes).length} diagrams`);
