# Field Guide to Nonlinear Story Structures

A catalogue of the shapes that branching interactive fiction, narrative games and dialogue systems take: 156
patterns in 13 families, each drawn as a node diagram with its structure, how it uses state, examples, strengths,
weaknesses and the sources that name it.

The site is one static page. It reads every pattern from `patterns.json` and draws the diagrams in the browser, so
there is nothing to compile.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The site: layout, styles, and the code that draws each diagram |
| `patterns.json` | The database: families, classification axes, sources and every pattern record |
| `patterns.csv` | The same patterns as a spreadsheet (generated from `patterns.json`) |
| `report.md` | The research report the database was built from |
| `build/` | Python scripts that generate and check `patterns.json` |

## Editing a pattern

The pattern records are written in `build/p1.py` to `build/p5.py`; families, axes and sources are in
`build/common.py`. After a change, rebuild and check, then regenerate the CSV:

```
python build/build.py patterns.json
python build/passcheck.py
python build/export_csv.py patterns.json patterns.csv
```

`build.py` refuses to write if a record breaks a rule: unknown family, axis value or source, a diagram edge that
points at a missing node, nodes closer than 14 units or outside the 200 × 120 drawing box.

### Diagram format

Each pattern has a `diagram` with nodes placed on a 200 × 120 grid:

- Node kinds: `start`, `end`, `bad-end`, `node`, `hub`, `gate`, `pool`, `state`, `player-a`, `player-b`, `knowledge`
- Edge kinds: `choice`, `flow`, `return`, `loop`, `optional`, `gate`, `state-write`, `state-read`, `cross-player`,
  `select`, `search`
- Optional `groups` draw a dashed box with a label (`act`, `player-a`, `player-b`, `pool`, `loop`)

## Previewing locally

The page loads `patterns.json` with `fetch`, so open it through a local server rather than as a file:

```
python -m http.server 8000
```

Then visit http://localhost:8000.

## Evidence levels

Each pattern is marked `sourced` (a cited source names and describes it), `partly-sourced` (described from nearby
sources or a single game), or `unverified` (a recognisable shape that no source found so far names).
