"""Write patterns.csv (one row per pattern) from patterns.json.

Usage: python build/export_csv.py patterns.json patterns.csv
"""
import csv
import json
import sys


def main(src_path: str, out_path: str) -> None:
    with open(src_path, encoding="utf-8") as f:
        d = json.load(f)
    families = {f["id"]: f["name"] for f in d["families"]}
    sources = {s["id"]: s for s in d["sources"]}
    axes = [a["id"] for a in d["axes"]]
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["id", "name", "aliases", "family", "scale", "confidence", "summary", "structure",
                    "stateUse", "experience", "strengths", "weaknesses", "examples", "namedBy",
                    "related", "twoPlayerNotes"] + axes)
        for p in d["patterns"]:
            examples = " | ".join(e["title"] + (" - " + e["note"] if e.get("note") else "") for e in p["examples"])
            named = " | ".join(n["term"] + " (" + sources.get(n["source"], {}).get("author", n["source"]) + ")"
                               for n in p["namedBy"])
            w.writerow([p["id"], p["name"], "; ".join(p["aliases"]), families[p["family"]], p["scale"],
                        p["confidence"], p["summary"], p["structure"], p["stateUse"], p["experience"],
                        " | ".join(p["strengths"]), " | ".join(p["weaknesses"]), examples, named,
                        "; ".join(p["relatedIds"]), p.get("twoPlayerNotes", "")]
                       + [p["axes"].get(a, "") for a in axes])
    print("wrote", out_path, len(d["patterns"]), "rows")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
