import json, math, sys, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
import common
from common import FAMILIES, AXES, SOURCES, PATTERNS, AXIS_VALUES, GROUP_KINDS

mods = [m for m in ["p1", "p2", "p3", "p4", "p5"] if os.path.exists(os.path.join(os.path.dirname(__file__), m + ".py"))]
for m in mods:
    importlib.import_module(m)

OUT = sys.argv[1] if len(sys.argv) > 1 else None
problems = []
ids = [p["id"] for p in PATTERNS]
dups = {i for i in ids if ids.count(i) > 1}
if dups:
    problems.append(f"duplicate ids {dups}")
idset = set(ids)
fam = {f[0] for f in FAMILIES}
src = {s[0] for s in SOURCES}
NK = {"start", "end", "bad-end", "node", "hub", "gate", "pool", "state", "player-a", "player-b", "knowledge"}
EK = {"choice", "flow", "return", "loop", "optional", "gate", "state-write", "state-read", "cross-player", "select", "search"}
for p in PATTERNS:
    pid = p["id"]
    if p["family"] not in fam: problems.append(f"{pid}: family {p['family']}")
    if p["scale"] not in ("micro", "meso", "macro"): problems.append(f"{pid}: scale")
    if p["confidence"] not in ("sourced", "partly-sourced", "unverified"): problems.append(f"{pid}: confidence")
    for r in p["relatedIds"]:
        if r not in idset: problems.append(f"{pid}: related {r} missing")
        if r == pid: problems.append(f"{pid}: self related")
    for n in p["namedBy"]:
        if n["source"] not in src: problems.append(f"{pid}: source {n['source']} missing")
    for a, v in p["axes"].items():
        if v not in AXIS_VALUES[a]: problems.append(f"{pid}: axis {a}={v}")
    if not p["namedBy"] and p["confidence"] != "unverified": problems.append(f"{pid}: no namedBy but not unverified")
    d = p["diagram"]
    nodes = d["nodes"]
    if not 5 <= len(nodes) <= 16: problems.append(f"{pid}: {len(nodes)} nodes")
    nids = [n["id"] for n in nodes]
    if len(set(nids)) != len(nids): problems.append(f"{pid}: dup node ids")
    for n in nodes:
        if n["kind"] not in NK: problems.append(f"{pid}: node kind {n['kind']}")
        if not (10 <= n["x"] <= 190 and 10 <= n["y"] <= 110): problems.append(f"{pid}: node {n['id']} out of bounds {n['x']},{n['y']}")
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            a, b = nodes[i], nodes[j]
            dd = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
            if dd < 14: problems.append(f"{pid}: nodes {a['id']},{b['id']} {dd:.1f} apart")
    for e in d["edges"]:
        if e["from"] not in nids or e["to"] not in nids: problems.append(f"{pid}: edge {e['from']}->{e['to']} bad ref")
        if e["kind"] not in EK: problems.append(f"{pid}: edge kind {e['kind']}")
    for g in d.get("groups", []):
        if g["kind"] not in GROUP_KINDS: problems.append(f"{pid}: group kind {g['kind']}")
        if g["x"] < 0 or g["y"] < 0 or g["x"] + g["w"] > 200 or g["y"] + g["h"] > 120: problems.append(f"{pid}: group {g['label']} out of box")
    used = {e["from"] for e in d["edges"]} | {e["to"] for e in d["edges"]}
    for n in nids:
        if n not in used: problems.append(f"{pid}: node {n} unconnected")

data = {
    "title": "Branching story structure patterns",
    "version": 1,
    "compiled": "2026-12-07",
    "families": [{"id": f[0], "name": f[1], "description": f[2]} for f in FAMILIES],
    "axes": [{"id": a[0], "name": a[2], "values": a[3], "description": a[4], "source": a[5]} for a in AXES],
    "sources": [{"id": s[0], "author": s[1], "title": s[2], "year": s[3], "url": s[4]} for s in SOURCES],
    "patterns": PATTERNS,
}
from collections import Counter
c = Counter(p["family"] for p in PATTERNS)
print("patterns:", len(PATTERNS))
for f in FAMILIES:
    print(f"  {f[0]}: {c.get(f[0], 0)}")
used_src = {n["source"] for p in PATTERNS for n in p["namedBy"]}
print("unused sources:", sorted(src - used_src))
print("PROBLEMS:" if problems else "no problems")
for pr in problems:
    print("  ", pr)
if OUT:
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("wrote", OUT)
