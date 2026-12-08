"""Merge the beginner content in build/extra/ into patterns.json and write the site's data/ files.

Run after build.py:
    python build/build.py patterns.json
    python build/assemble.py
It is safe to run repeatedly. It refuses to write if anything fails a check.
"""
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = os.path.join(ROOT, "build", "extra")
DATA = os.path.join(ROOT, "data")

NODE_KINDS = {"start", "end", "bad-end", "node", "hub", "gate", "pool", "state", "player-a", "player-b", "knowledge"}
EDGE_KINDS = {"choice", "flow", "return", "loop", "optional", "gate", "state-write", "state-read", "cross-player", "select", "search"}
GROUP_KINDS = {"act", "player-a", "player-b", "pool", "loop"}
COST_LEVELS = {"low", "medium", "high", "very-high"}
COST_GROWTH = {"flat", "linear", "branching", "exponential", "pool"}
CARD_FIELDS = ("plain", "alsoCalled", "tags", "cost", "keepSmall", "sample")

problems = []


def load(name, default=None):
    path = os.path.join(EXTRA, name)
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check_diagram(where, d, min_nodes=3, max_nodes=16):
    if not d:
        return
    nodes = d.get("nodes", [])
    if not min_nodes <= len(nodes) <= max_nodes:
        problems.append(f"{where}: {len(nodes)} nodes")
    ids = [n["id"] for n in nodes]
    if len(set(ids)) != len(ids):
        problems.append(f"{where}: duplicate node ids")
    for n in nodes:
        if n["kind"] not in NODE_KINDS:
            problems.append(f"{where}: node kind {n['kind']}")
        if not (10 <= n["x"] <= 190 and 10 <= n["y"] <= 110):
            problems.append(f"{where}: node {n['id']} outside the drawing box")
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) < 14:
                problems.append(f"{where}: nodes {a['id']},{b['id']} closer than 14")
    for e in d.get("edges", []):
        if e["from"] not in ids or e["to"] not in ids:
            problems.append(f"{where}: edge {e['from']}->{e['to']} points at a missing node")
        if e["kind"] not in EDGE_KINDS:
            problems.append(f"{where}: edge kind {e['kind']}")
    for g in d.get("groups", []):
        if g["kind"] not in GROUP_KINDS:
            problems.append(f"{where}: group kind {g['kind']}")
        if g["x"] < 0 or g["y"] < 0 or g["x"] + g["w"] > 200 or g["y"] + g["h"] > 120:
            problems.append(f"{where}: group outside the drawing box")
    used = {e["from"] for e in d.get("edges", [])} | {e["to"] for e in d.get("edges", [])}
    for n in ids:
        if n not in used:
            problems.append(f"{where}: node {n} is not connected")


def check_card(pid, card, diagram):
    if "cost" in card:
        c = card["cost"]
        if c.get("level") not in COST_LEVELS:
            problems.append(f"{pid}: cost level {c.get('level')}")
        if c.get("growth") not in COST_GROWTH:
            problems.append(f"{pid}: cost growth {c.get('growth')}")
    s = card.get("sample")
    if s and diagram:
        nids = {n["id"] for n in diagram["nodes"]}
        eids = {e["from"] + ">" + e["to"] for e in diagram["edges"]}
        missing = nids - set(s.get("nodes", {}))
        if missing:
            problems.append(f"{pid}: sample has no text for nodes {sorted(missing)}")
        extra = set(s.get("nodes", {})) - nids
        if extra:
            problems.append(f"{pid}: sample text for unknown nodes {sorted(extra)}")
        bad_edges = set(s.get("edges", {})) - eids
        if bad_edges:
            problems.append(f"{pid}: sample labels for unknown edges {sorted(bad_edges)}")
        path = s.get("path", [])
        for a, b in zip(path, path[1:]):
            if a + ">" + b not in eids:
                problems.append(f"{pid}: sample path step {a}>{b} is not an edge")


def main():
    with open(os.path.join(ROOT, "patterns.json"), encoding="utf-8") as f:
        db = json.load(f)
    families = {f["id"] for f in db["families"]}
    axis_values = {a["id"]: set(a["values"]) for a in db["axes"]}

    # 1. New patterns (from world traditions) join the database.
    newp = load("new_patterns.json", {"sources": [], "patterns": []})
    src_ids = {s["id"] for s in db["sources"]}
    for s in newp.get("sources", []):
        if s["id"] not in src_ids:
            db["sources"].append({k: s.get(k) for k in ("id", "author", "title", "year", "url")})
            src_ids.add(s["id"])
    existing = {p["id"] for p in db["patterns"]}
    db["patterns"] = [p for p in db["patterns"] if not p.get("origin")]  # re-add cleanly on every run
    existing = {p["id"] for p in db["patterns"]}
    for p in newp.get("patterns", []):
        if p["id"] in existing:
            problems.append(f"new pattern {p['id']} duplicates an existing id")
            continue
        db["patterns"].append(p)
    ids = {p["id"] for p in db["patterns"]}

    # 2. Beginner fields from the card files.
    cards = {}
    for name in sorted(os.listdir(EXTRA)):
        if name.startswith("cards_") and name.endswith(".json"):
            for pid, card in load(name).items():
                if pid not in ids:
                    problems.append(f"{name}: unknown pattern {pid}")
                cards[pid] = card
    local = load("local_names.json", {})
    more = load("examples_more.json", {})
    for k in list(local) + list(more):
        if k not in ids:
            problems.append(f"local names / examples: unknown pattern {k}")

    for p in db["patterns"]:
        pid = p["id"]
        card = cards.get(pid, {})
        for f in CARD_FIELDS:
            if f in card:
                p[f] = card[f]
        if pid in local:
            p["localNames"] = local[pid]
        if pid in more:
            p["examplesMore"] = more[pid]
        if p["family"] not in families:
            problems.append(f"{pid}: family {p['family']}")
        for a, v in p.get("axes", {}).items():
            if a not in axis_values or v not in axis_values[a]:
                problems.append(f"{pid}: axis {a}={v}")
        for r in p.get("relatedIds", []):
            if r not in ids:
                problems.append(f"{pid}: related {r} missing")
        for n in p.get("namedBy", []):
            if n["source"] not in src_ids:
                problems.append(f"{pid}: source {n['source']} missing")
        check_diagram(pid, p.get("diagram"), 5)
        check_card(pid, p, p.get("diagram"))
        if "plain" not in p:
            problems.append(f"{pid}: no plain-language sentence")

    # 2b. Point moves that fix drawing problems (written by build/diagram_fix.js).
    fixes = load("diagram_fixes.json", {})

    def apply_fixes(key, d):
        for nid, (x, y) in fixes.get(key, {}).items():
            n = next((m for m in (d or {}).get("nodes", []) if m["id"] == nid), None)
            if n is None:
                problems.append(f"diagram fix {key}: unknown point {nid}")
            else:
                n["x"], n["y"] = x, y

    for p in db["patterns"]:
        apply_fixes("pattern:" + p["id"], p.get("diagram"))
        check_diagram(p["id"] + " (after fixes)", p.get("diagram"), 5)

    # 3. Page data.
    out = {}
    glossary = load("glossary.json", [])
    for g in glossary:
        for pid in g.get("seePatterns", []):
            if pid not in ids:
                problems.append(f"glossary {g['id']}: unknown pattern {pid}")
    gids = {g["id"] for g in glossary}
    for g in glossary:
        for s in g.get("seeTerms", []):
            if s not in gids:
                problems.append(f"glossary {g['id']}: unknown term {s}")
    out["glossary.json"] = glossary

    primer = load("primer.json")
    if primer:
        for part in primer.get("parts", []):
            apply_fixes("primer:" + part["id"], part.get("diagram"))
            check_diagram("primer " + part["id"], part.get("diagram"), 2, 10)
        for w in (primer.get("ways") or {}).get("items", []):
            apply_fixes("primer:way-" + w["id"], w.get("diagram"))
            check_diagram("primer way " + w["id"], w.get("diagram"), 2, 10)
            for pid in w.get("see", []):
                if pid not in ids:
                    problems.append(f"primer way {w['id']}: unknown pattern {pid}")
        for f in primer.get("firstSteps", []):
            if f["pattern"] not in ids:
                problems.append(f"primer: unknown pattern {f['pattern']}")
        out["primer.json"] = primer

    works = load("works.json", [])
    # works_add_*.json add entries; one with an existing id replaces that entry.
    for name in sorted(os.listdir(EXTRA)):
        if name.startswith("works_add_") and name.endswith(".json"):
            for w in load(name, []):
                idx = next((i for i, x in enumerate(works) if x["id"] == w["id"]), None)
                if idx is None:
                    works.append(w)
                else:
                    works[idx] = w
    for w in works:
        check_diagram("work " + w["id"], w.get("diagram"), 4)
        for s in w.get("shapes", []):
            if s["pattern"] not in ids:
                problems.append(f"work {w['id']}: unknown pattern {s['pattern']}")
    for w in works:
        apply_fixes("work:" + w["id"], w.get("diagram"))
        check_diagram("work " + w["id"] + " (after fixes)", w.get("diagram"), 4)
    out["works.json"] = works

    recipes = load("recipes.json")
    if recipes:
        # Mappings for patterns added after the recipes were written (recipes_extra.json survives rebuilding recipes.json).
        rx = load("recipes_extra.json", {})
        recipes.setdefault("patternRecipes", {}).update(rx.get("patternRecipes", {}))
        recipes.setdefault("patternNotes", {}).update(rx.get("patternNotes", {}))
        for pid in ids:
            if pid not in recipes["patternRecipes"]:
                problems.append(f"recipes: pattern {pid} is not built by any recipe")
        rids = {r["id"] for r in recipes["recipes"]}
        for pid, rs in recipes.get("patternRecipes", {}).items():
            if pid not in ids:
                problems.append(f"recipes: unknown pattern {pid}")
            for r in rs:
                if r not in rids:
                    problems.append(f"recipes: {pid} uses unknown recipe {r}")
        out["recipes.json"] = recipes

    reading = load("sources_extra.json")
    if reading:
        # data/reading.json is written by build/reading.py; here the old source checks only upgrade pattern evidence.
        for up in reading.get("upgrades", []):
            p = next((x for x in db["patterns"] if x["id"] == up["pattern"]), None)
            if not p:
                problems.append(f"upgrade: unknown pattern {up['pattern']}")
                continue
            for s in reading.get("newSources", []):
                if s["id"] not in src_ids:
                    db["sources"].append({k: s.get(k) for k in ("id", "author", "title", "year", "url")})
                    src_ids.add(s["id"])
            terms = {(n["source"], n["term"]) for n in p["namedBy"]}
            for n in up.get("namedBy", []):
                if n["source"] not in src_ids:
                    problems.append(f"upgrade {p['id']}: source {n['source']} missing")
                elif (n["source"], n["term"]) not in terms:
                    p["namedBy"].append(n)
            order = ["unverified", "partly-sourced", "sourced"]
            if order.index(up["newConfidence"]) > order.index(p["confidence"]):
                p["confidence"] = up["newConfidence"]

    traditions = load("traditions.json")
    if traditions:
        for it in traditions.get("items", []):
            apply_fixes("tradition:" + it["id"], it.get("diagram"))
            check_diagram("tradition " + it["id"], it.get("diagram"), 3)
            for c in it.get("closest", []):
                if c not in ids:
                    problems.append(f"tradition {it['id']}: unknown pattern {c}")
        out["traditions.json"] = traditions

    if problems:
        print("PROBLEMS:")
        for pr in problems[:60]:
            print("  ", pr)
        if len(problems) > 60:
            print(f"   ... and {len(problems) - 60} more")
        if "--draft" not in sys.argv:
            sys.exit(1)
        print("--draft: writing anyway")

    with open(os.path.join(ROOT, "patterns.json"), "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.makedirs(DATA, exist_ok=True)
    for name, obj in out.items():
        with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=1, ensure_ascii=False)
            f.write("\n")
    print(f"patterns: {len(db['patterns'])}, sources: {len(db['sources'])}, data files: {sorted(out)}")


if __name__ == "__main__":
    main()
