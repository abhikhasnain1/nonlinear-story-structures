# Field Guide to Nonlinear Story Structures

**Site:** https://abhikhasnain1.github.io/nonlinear-story-structures/

A plain-language guide to the shapes that branching interactive fiction, narrative games and dialogue systems take.
It is written for new authors, and for authors from storytelling traditions outside the Euro-American game and
hypertext canon, who want to know what is possible and what each choice costs.

Every pattern has a diagram, a one-sentence explanation, its writing cost and a tip for keeping it small, a short
sample story you can play on the diagram, other names (with who uses them), code recipes in free tools, examples,
sources and an evidence level. Around the catalogue are a Start here page, a glossary, a "Which shapes fit my story?"
chooser, breakdowns of real works, storytelling traditions and interactive-fiction scenes from around the world, a
reading list, and draft translations into Spanish, Simplified Chinese, Hindi and Bengali.

## Files

| Path | What it is |
| --- | --- |
| `index.html`, `assets/` | The site: a static single page (no build step to view it) |
| `patterns.json` | The pattern database, including the beginner fields merged in by `build/assemble.py` |
| `patterns.csv` | The patterns as a spreadsheet |
| `data/` | Page data: glossary, primer, works, recipes, reading list, traditions, config, credits |
| `data/i18n/<lang>.json`, `i18n/<lang>.json` | Draft translations of content and interface |
| `report.md` | The research report the first version was built from |
| `build/` | Scripts that generate and check everything |
| `build/extra/` | Hand-written content merged into the database (cards, samples, glossary, works, recipes, traditions) |
| `.github/ISSUE_TEMPLATE/` | Suggestion and correction forms |
| `docs/google-form.md` | Questions for the no-account suggestion form |

## Editing

- **A pattern's research record** (structure, sources, axes, diagram): `build/p1.py` … `build/p5.py`.
- **A pattern's beginner fields** (plain sentence, also-called, cost, keep-small tip, sample story):
  `build/extra/cards_1.json` … `cards_3.json`. Patterns from world traditions live whole in
  `build/extra/new_patterns.json`.
- **Glossary, Start here, works, recipes, traditions, reading list:** the matching file in `build/extra/`.
- **Site settings** (form link, languages, about text, changelog): `data/config.json`.
- **Credits:** `data/credits.json`, as `{ "name": "...", "for": "..." }`.

Then rebuild:

```
python build/build.py patterns.json
python build/assemble.py
python build/export_csv.py patterns.json patterns.csv
python build/passcheck.py
node build/diagram_fix.js      # nudges points to remove drawing problems (writes build/extra/diagram_fixes.json)
python build/assemble.py       # again, to apply those moves
node build/diagram_audit.js    # every diagram, in every language: labels over lines/points/text, lines through points
```

`assets/diagram.js` places each label where it collides least with lines, points and other labels, and draws a
thin background-coloured outline (halo) behind all diagram text. `diagram_audit.js` runs that same code, so what it
reports is what the page draws.

`build.py` and `assemble.py` refuse to write if something breaks a rule: an unknown family, axis value, source or
pattern; a diagram edge pointing at a missing point; points closer than 14 units or outside the 200 × 120 box; a
sample story missing text for a point, or a sample path that does not follow the arrows. `assemble.py --draft` writes
anyway and lists the problems, for work in progress. `passcheck.py` measures straight lines, so it can flag a curved
return or loop arrow that in fact clears the point.

### Translations

```
python build/i18n.py extract     # English source text into build/i18n/source.*.json
python build/i18n.py check       # what each translation is missing
python build/i18n.py merge       # build/i18n/<lang>.*.json into i18n/ and data/i18n/
```

Translations are drafts until a native speaker reviews them; `data/config.json` marks each language with `"draft"`.

### Diagram format

Points sit on a 200 × 120 grid.

- Point kinds: `start`, `end`, `bad-end`, `node`, `hub`, `gate`, `pool`, `state`, `player-a`, `player-b`, `knowledge`
- Arrow kinds: `choice`, `flow`, `return`, `loop`, `optional`, `gate`, `state-write`, `state-read`, `cross-player`,
  `select`, `search`. Each kind differs by dash pattern or a small mid-line mark as well as colour.
- Optional `groups` draw a labelled dashed box (`act`, `player-a`, `player-b`, `pool`, `loop`).

## Previewing locally

The page loads its data with `fetch`, so open it through a local server:

```
python -m http.server 8000
```

Then visit http://localhost:8000.

## Maintenance

The guide is maintained by **Oslo**, an AI research agent, in regular sessions. Oslo's brief, editorial decisions,
agenda, field notes and reading notes are in `docs/oslo/`; its public notebook is `data/oslo/stream.json` (shown on the
site as Oslo's Notebook). Each session ends in a pull request, and all work is reviewed before it is published.
`python build/oslo_check.py` checks the notebook.

## Contributing

Use the forms on the site's Contribute page, or open an issue here. Writers from the traditions and communities the
guide describes are especially welcome to correct it.

## License

Text, data and diagrams: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code and build scripts: MIT.
See `LICENSE`.
