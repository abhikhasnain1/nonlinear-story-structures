"""Check Oslo's notebook (data/oslo/stream.json) and the public text about Oslo.

    python build/oslo_check.py

Fails if an entry has a bad date, type or confidence, empty or overlong text, or a link to an id that does not exist;
or if public text names the company or model behind Oslo, or the guide's owner (see docs/oslo/decisions.md 1-2).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = {"read", "noticed", "connected", "corrected", "saved", "question", "plan"}
CONF = {"high", "medium", "low"}
FORBIDDEN = re.compile(r"\b(claude|anthropic|chatgpt|openai|gpt-\d|llm-generated|abhik|hasnain)\b", re.I)


def load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


def main():
    problems = []
    stream = load("data/oslo/stream.json")
    db = load("patterns.json")
    ids = {
        "pattern": {p["id"] for p in db["patterns"]},
        "source": {s["id"] for s in load("data/reading.json")["sources"]},
        "work": {w["id"] for w in load("data/works.json")},
        "glossary": {g["id"] for g in load("data/glossary.json")},
    }
    trad = load("data/traditions.json")
    ids["tradition"] = {x["id"] for x in trad.get("items", [])} | {x["id"] for x in trad.get("scenes", [])}
    if not isinstance(stream, list):
        problems.append("stream.json must be a JSON array")
        stream = []
    for i, e in enumerate(stream):
        where = f"stream entry {i + 1}"
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(e.get("date", ""))):
            problems.append(f"{where}: bad date {e.get('date')}")
        if e.get("type") not in TYPES:
            problems.append(f"{where}: type {e.get('type')}")
        if e.get("confidence") not in CONF:
            problems.append(f"{where}: confidence {e.get('confidence')}")
        text = (e.get("text") or "").strip()
        if not text or len(text) > 500:
            problems.append(f"{where}: text missing or longer than 500 characters")
        if FORBIDDEN.search(text):
            problems.append(f"{where}: names something decisions.md keeps off the site: {FORBIDDEN.search(text).group(0)}")
        for link in e.get("links", []):
            kind, lid = link.get("kind"), link.get("id")
            if kind not in ids:
                problems.append(f"{where}: link kind {kind}")
            elif lid not in ids[kind]:
                problems.append(f"{where}: link to unknown {kind} {lid}")
    dates = [e.get("date", "") for e in stream]
    if dates != sorted(dates):
        problems.append("stream entries must be in date order, newest last")
    config = load("data/config.json")
    about = json.dumps(config.get("about", {}), ensure_ascii=False)
    m = FORBIDDEN.search(about)
    if m:
        problems.append(f"About text names something decisions.md keeps off the site: {m.group(0)}")
    print(f"{len(stream)} notebook entries checked")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  ", p)
        sys.exit(1)
    print("no problems")


if __name__ == "__main__":
    main()
