"""Check Oslo's notebook (data/oslo/stream.json), the field map (data/fieldmap.json) and the public text about Oslo.

    python build/oslo_check.py

Fails if a notebook entry has a bad date, type or confidence, empty or overlong text, or a link to an id that does not
exist; if a field-map idea or connection is malformed or points to something that does not exist; or if public text
names the company or model behind Oslo, or the guide's owner (see docs/oslo/decisions.md 1-2).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = {"read", "noticed", "connected", "corrected", "saved", "question", "plan"}
CONF = {"high", "medium", "low"}
LINK_CONF = {None, "sure", "fairly-sure", "not-sure"}
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
FORBIDDEN = re.compile(r"\b(claude|anthropic|chatgpt|openai|gpt-\d|llm-generated|abhik|hasnain)\b", re.I)


def load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


MAP_COLORS = {"--violet", "--aurora", "--sky", "--coral", "--sunlit", "--lilac", "--moss", "--k-community",
              "--k-archive", "--k-tool", "--k-podcast", "--k-book"}
IDEA_CONF = {None, "sure", "fairly-sure", "not-sure"}


def check_fieldmap(fm, ids, depth):
    """Oslo's field map: regions and kinds of connection Oslo defines, ideas built from close reading, and connections.

    Every live idea must rest on at least one source Oslo has read in full (depth "read"). A connection must name the
    sources it rests on, including one Oslo has read, or be marked not-sure.
    """
    out = []
    def forbidden(where, *texts):
        for text in texts:
            if text and FORBIDDEN.search(text):
                out.append(f"{where}: names something decisions.md keeps off the site")
    def read(sid):
        return depth.get(sid) in ("read", "surveyed")
    regions = set()
    for r in fm.get("regions", []):
        where = f"field map region {r.get('id')}"
        if not re.fullmatch(r"[a-z0-9-]+", str(r.get("id", ""))) or r["id"] in regions or not r.get("name"):
            out.append(f"{where}: needs a unique id and a name")
        if r.get("color") is not None and r["color"] not in MAP_COLORS:
            out.append(f"{where}: color must be one of {', '.join(sorted(MAP_COLORS))}")
        regions.add(r.get("id"))
        forbidden(where, r.get("name"), r.get("about"))
    rels = set()
    for r in fm.get("relations", []):
        if not re.fullmatch(r"[a-z0-9-]+", str(r.get("id", ""))) or r["id"] in rels or not r.get("name"):
            out.append(f"field map relation {r.get('id')}: needs a unique id and a name")
        rels.add(r.get("id"))
    all_ids, live = set(), set()
    ideas = fm.get("ideas", [])
    for i in ideas:
        where = f"field map idea {i.get('id')}"
        if not re.fullmatch(r"[a-z0-9-]+", str(i.get("id", ""))) or i["id"] in all_ids:
            out.append(f"{where}: id missing, malformed or repeated")
        all_ids.add(i.get("id"))
        if not i.get("retired"):
            live.add(i.get("id"))
    used_regions = set()
    for i in ideas:
        where = f"field map idea {i.get('id')}"
        if not DATE.fullmatch(str(i.get("added", ""))):
            out.append(f"{where}: needs added (YYYY-MM-DD)")
        if i.get("revised") is not None and not DATE.fullmatch(str(i["revised"])):
            out.append(f"{where}: revised must be YYYY-MM-DD")
        if i.get("retired"):
            rb = i.get("replacedBy")
            if rb is not None and rb not in live:
                out.append(f"{where}: replacedBy must be a live idea")
            continue
        used_regions.add(i.get("region"))
        if i.get("region") not in regions:
            out.append(f"{where}: unknown region {i.get('region')}")
        if not i.get("label") or len(i["label"]) > 48:
            out.append(f"{where}: label missing or longer than 48 characters")
        if not i.get("summary") or len(i["summary"]) > 400:
            out.append(f"{where}: summary missing or longer than 400 characters")
        if len(i.get("open") or "") > 300:
            out.append(f"{where}: open question longer than 300 characters")
        if i.get("year") is not None and not isinstance(i["year"], int):
            out.append(f"{where}: year must be a whole number")
        if i.get("confidence") not in IDEA_CONF:
            out.append(f"{where}: confidence must be sure, fairly-sure or not-sure")
        if not any(read(x) for x in i.get("sources", [])):
            out.append(f"{where}: must cite at least one source Oslo has read in full (depth read)")
        for field, kind in (("sources", "source"), ("patterns", "pattern"), ("glossary", "glossary"), ("works", "work"), ("traditions", "tradition")):
            for x in i.get(field, []):
                if x not in ids[kind]:
                    out.append(f"{where}: unknown {kind} {x}")
        forbidden(where, i.get("label"), i.get("summary"), i.get("open"))
    for r in regions - used_regions:
        out.append(f"field map region {r}: has no ideas; remove it or give it some")
    pairs = set()
    for n, link in enumerate(fm.get("links", []), 1):
        where = f"field map connection {n} ({link.get('from')} -> {link.get('to')})"
        if link.get("from") not in live or link.get("to") not in live:
            out.append(f"{where}: both ends must be live ideas on the map")
        if link.get("from") == link.get("to"):
            out.append(f"{where}: an idea cannot connect to itself")
        pair = frozenset((link.get("from"), link.get("to")))
        if pair in pairs:
            out.append(f"{where}: these two ideas are already connected")
        pairs.add(pair)
        if link.get("rel") not in rels:
            out.append(f"{where}: unknown relation {link.get('rel')}")
        if link.get("confidence") not in LINK_CONF:
            out.append(f"{where}: confidence must be sure, fairly-sure or not-sure")
        if not link.get("note") or len(link["note"]) > 300:
            out.append(f"{where}: needs a note of at most 300 characters saying why")
        for x in link.get("sources", []):
            if x not in ids["source"]:
                out.append(f"{where}: unknown source {x}")
        if link.get("confidence") != "not-sure" and not any(read(x) for x in link.get("sources", [])):
            out.append(f"{where}: name a source Oslo has read that makes this connection, or mark it not-sure")
        if not DATE.fullmatch(str(link.get("added", ""))):
            out.append(f"{where}: needs added (YYYY-MM-DD)")
        forbidden(where, link.get("note"))
    for n, c in enumerate(fm.get("changes", []), 1):
        if not DATE.fullmatch(str(c.get("date", ""))) or not c.get("text") or len(c["text"]) > 300:
            out.append(f"field map change {n}: needs a date and a text of at most 300 characters")
        forbidden(f"field map change {n}", c.get("text"))
    return out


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
    fieldmap = load("data/fieldmap.json")
    ids["idea"] = {i["id"] for i in fieldmap.get("ideas", [])}
    depth = {x["id"]: x.get("depth") for x in load("data/reading.json")["sources"]}
    problems += check_fieldmap(fieldmap, ids, depth)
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
    print(f"{len(fieldmap.get('ideas', []))} field-map ideas and {len(fieldmap.get('links', []))} connections checked")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("  ", p)
        sys.exit(1)
    print("no problems")


if __name__ == "__main__":
    main()
