// Usage: node ink_test.js <inkpkg dir> <snippet dir>
// Compiles every .ink file and plays random paths through it.
const path = require('path');
const fs = require('fs');
const inkdir = process.argv[2];
const snipdir = process.argv[3];
const { Compiler } = require(path.join(inkdir, 'node_modules', 'inkjs', 'dist', 'ink-full.js'));
const results = {};
for (const f of fs.readdirSync(snipdir).filter(f => f.endsWith('.ink'))) {
  const id = f.replace(/\.ink$/, '');
  const src = fs.readFileSync(path.join(snipdir, f), 'utf8');
  const r = { compiled: false, runs: 0, endings: 0, errors: [], warnings: [] };
  try {
    const compiler = new Compiler(src);
    const story = compiler.Compile();
    r.warnings = (compiler.warnings || []).slice();
    if (compiler.errors && compiler.errors.length) throw new Error(compiler.errors.join('\n'));
    r.compiled = true;
    const json = story.ToJson();
    const { Story } = require(path.join(inkdir, 'node_modules', 'inkjs', 'dist', 'ink-full.js'));
    for (let run = 0; run < 25; run++) {
      const s = new Story(json);
      s.onError = (msg) => { throw new Error('runtime: ' + msg); };
      let steps = 0, text = '';
      while (steps < 200) {
        while (s.canContinue) text += s.Continue();
        if (s.currentChoices.length === 0) { r.endings++; break; }
        const i = (run === 0) ? 0 : Math.floor(Math.random() * s.currentChoices.length);
        s.ChooseChoiceIndex(i);
        steps++;
      }
      r.runs++;
      if (run === 0) r.sample = text.slice(0, 300);
    }
  } catch (e) {
    r.errors.push(String(e.message || e));
  }
  results[id] = r;
}
console.log(JSON.stringify(results, null, 1));
