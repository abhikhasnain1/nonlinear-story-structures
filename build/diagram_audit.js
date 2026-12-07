// Audit every diagram on the site with the page's own renderer code (assets/diagram.js).
//   node build/diagram_audit.js              summary for English and every translation
//   node build/diagram_audit.js --all [lang] every problem, for English or one language
// Exits with code 1 if any problem is found, so it can run in checks.
const fs = require("fs");
const path = require("path");
const ROOT = path.join(__dirname, "..");
global.window = {};
eval(fs.readFileSync(path.join(ROOT, "assets", "diagram.js"), "utf8"));
const D = window.FGDiagram;
const read = p => JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf8"));

function diagrams() {
  const out = [];
  for (const p of read("patterns.json").patterns) out.push(["pattern " + p.id, p.diagram]);
  for (const w of read("data/works.json")) out.push(["work " + w.id, w.diagram]);
  for (const it of read("data/traditions.json").items || []) if (it.diagram) out.push(["tradition " + it.id, it.diagram]);
  for (const part of read("data/primer.json").parts || []) out.push(["primer " + part.id, part.diagram]);
  for (const w of (read("data/primer.json").ways || {}).items || []) out.push(["primer " + "way-" + w.id, w.diagram]);
  return out;
}

function run(lang) {
  const ui = lang ? read(`i18n/${lang}.json`) : {};
  const tx = s => ui[s] || s;
  const all = [];
  for (const [where, d] of diagrams()) for (const [kind, msg] of D.audit(d, tx)) all.push({ where, kind, msg });
  return all;
}

const args = process.argv.slice(2);
const langs = ["", "es", "zh-Hans", "hi", "bn"];
let total = 0;
if (args[0] === "--all") {
  const probs = run(args[1] || "");
  probs.forEach(p => console.log(`${p.where}: ${p.msg}`));
  total = probs.length;
} else {
  const count = diagrams().length;
  for (const lang of langs) {
    const probs = run(lang);
    total += probs.length;
    const kinds = {};
    probs.forEach(p => { kinds[p.kind] = (kinds[p.kind] || 0) + 1; });
    const where = new Set(probs.map(p => p.where));
    console.log(`${lang || "en"}: ${count} diagrams, ${probs.length} problems in ${where.size} diagrams ${JSON.stringify(kinds)}`);
  }
}
process.exit(total ? 1 : 0);
