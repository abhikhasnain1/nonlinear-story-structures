"""Build the reading list (data/reading.json) from the classified source files.

    python build/reading.py            merge, de-duplicate, check, write data/reading.json and docs/reading-gaps.md

Inputs (build/extra/reading/):
  existing_classified.json   every source the patterns cite, classified (required; ids are kept)
  area_*.json                sources found by area
  area_*_gaps.md             what each area's research could not verify
Every value is checked against data/reading_taxonomy.json. Duplicates (same link, or same title and year) are merged,
keeping the first record and combining its areas and regions.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "extra", "reading")
RANK = {"landmark": 0, "key": 1, "useful": 2}


def load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def norm_url(u):
    u = (u or "").strip().lower()
    u = re.sub(r"^https?://(www\.)?", "", u)
    return u.rstrip("/")


def norm_title(t):
    return re.sub(r"[^a-z0-9\u0080-￿]+", " ", (t or "").lower()).strip()


def main():
    tax = load(os.path.join(ROOT, "data", "reading_taxonomy.json"))
    areas = {a["id"] for a in tax["areas"]}
    kinds = {k["id"]: {s["id"] for s in k["subkinds"]} for k in tax["kinds"]}
    persp = {p["id"] for p in tax["perspectives"]}
    access = {a["id"] for a in tax["access"]}
    levels = {l["id"] for l in tax["levels"]}
    prom = {p["id"] for p in tax["prominence"]}
    regions = set(tax["regions"])
    problems, dropped = [], []

    files = ([os.path.join(SRC, "existing_classified.json")] + sorted(glob.glob(os.path.join(SRC, "area_*.json")))
             + sorted(glob.glob(os.path.join(SRC, "oslo_*.json"))))
    by_url, by_title, out, ids = {}, {}, [], set()
    merged = 0
    for path in files:
        recs = load(path, [])
        for r in recs:
            where = f"{os.path.basename(path)}:{r.get('id')}"
            bad = []
            if r.get("kind") not in kinds:
                bad.append(f"kind {r.get('kind')}")
            elif r.get("subkind") not in kinds[r["kind"]]:
                bad.append(f"subkind {r.get('subkind')}")
            r["areas"] = [a for a in r.get("areas", []) if a in areas]
            if not r["areas"]:
                bad.append("no valid area")
            for field, allowed in (("perspective", persp), ("access", access), ("level", levels), ("prominence", prom)):
                if r.get(field) not in allowed:
                    bad.append(f"{field} {r.get(field)}")
            r["regions"] = [g for g in r.get("regions", []) or ["global"] if g in regions] or ["global"]
            if not r.get("title") or not r.get("url"):
                bad.append("missing title or url")
            if bad:
                (problems if path.endswith("existing_classified.json") else dropped).append(f"{where}: {', '.join(bad)}")
                if not path.endswith("existing_classified.json"):
                    continue
            # same link, or same title and same kind of source (years and editions often differ between finds)
            ku, kt = norm_url(r.get("url")), (norm_title(re.sub(r"\s*[\(\[].*$", "", r.get("title") or "")), r.get("kind"))
            # Sources the patterns already cite are all kept, even when two share a link; only new finds are merged.
            twin = None if path.endswith("existing_classified.json") else (by_url.get(ku) or by_title.get(kt))
            if twin:
                twin["areas"] = list(dict.fromkeys(twin["areas"] + r["areas"]))
                twin["regions"] = list(dict.fromkeys(twin["regions"] + r["regions"]))
                if RANK.get(r.get("prominence"), 2) < RANK.get(twin.get("prominence"), 2):
                    twin["prominence"] = r["prominence"]
                merged += 1
                continue
            rid = r["id"]
            n = 2
            while rid in ids:
                rid = f"{r['id']}-{n}"
                n += 1
            r["id"] = rid
            ids.add(rid)
            by_url[ku] = r
            by_title[kt] = r
            out.append(r)

    # every source a pattern cites must survive
    db = load(os.path.join(ROOT, "patterns.json"))
    cited = {n["source"] for p in db["patterns"] for n in p.get("namedBy", [])}
    missing = sorted(cited - ids)
    if missing:
        problems.append(f"sources cited by patterns but missing from the reading list: {missing}")

    # how deeply Oslo has read each source: read (in full, with reading notes), surveyed (a tool, database, forum or
    # whole blog that cannot be read in full: its documentation or about pages plus a sample), skimmed, or exists
    depth = load(os.path.join(SRC, "depth.json"), {})
    for r in out:
        r["depth"] = depth.get(r["id"], r.get("depth") or "exists")
        if r["depth"] not in ("read", "surveyed", "skimmed", "exists"):
            problems.append(f"{r['id']}: depth {r['depth']}")
    for k in depth:
        if k not in ids:
            problems.append(f"depth.json names unknown source {k}")
    out.sort(key=lambda r: (RANK.get(r["prominence"], 2), -(r.get("year") or 0), r["title"].lower()))
    print(f"{len(out)} sources ({merged} duplicates merged, {len(dropped)} dropped for bad values)")
    for d in dropped[:30]:
        print("  dropped", d)
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  ", p)
        if "--draft" not in sys.argv:
            sys.exit(1)
    with open(os.path.join(ROOT, "data", "reading.json"), "w", encoding="utf-8") as f:
        json.dump({"sources": out}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    gaps = sorted(glob.glob(os.path.join(SRC, "area_*_gaps.md")))
    if gaps:
        with open(os.path.join(ROOT, "docs", "reading-gaps.md"), "w", encoding="utf-8") as f:
            f.write("# Reading list: known gaps\n\nSources the research knew of but could not verify or reach. "
                    "The maintenance agent works through this list.\n\n")
            for g in gaps:
                f.write(f"\n## From {os.path.basename(g)}\n\n")
                f.write(open(g, encoding="utf-8").read().strip() + "\n")
    from collections import Counter
    print("by kind:", dict(Counter(r["kind"] for r in out)))
    print("by prominence:", dict(Counter(r["prominence"] for r in out)))
    print("by primary area:", dict(Counter(r["areas"][0] for r in out)))


if __name__ == "__main__":
    main()
