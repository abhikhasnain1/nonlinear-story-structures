"""Translation helper.

    python build/i18n.py extract      writes build/i18n/source.core.json and source.stories.json (English text to translate)
    python build/i18n.py merge        combines build/i18n/<lang>.core.json + <lang>.stories-1.json + <lang>.stories-2.json into
                                      i18n/<lang>.json (interface) and data/i18n/<lang>.json (content)
    python build/i18n.py check        lists missing or extra keys in each translation

Keys mirror what assets/app.js looks up with t() (interface) and tc(kind, id, field) (content).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
I18N = os.path.join(ROOT, "build", "i18n")
LANGS = ["es", "zh-Hans", "hi", "bn"]


def read(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


# Interface strings added with the home page; translated in the "home" part, not "core".
HOME_UI = ["Light", "Dark", "Match device", "Colour theme", "traditions", "languages", "Home", "Field Guide", "Pattern gallery", "Pause", "Play"]


def home_part():
    H = read(os.path.join(ROOT, "data", "home.json"), {})
    out = {"hero": dict(H["hero"])}
    for sec in ("why", "path", "what"):
        if sec in H:
            out[sec] = {k: H[sec][k] for k in ("title", "intro") if H[sec].get(k)}
    for it in H["why"]["items"]:
        out["why-" + it["id"]] = {"title": it["title"], "text": it["text"]}
    for it in H["what"]["items"]:
        out["what-" + it["id"]] = {"title": it["title"], "text": it["text"]}
    for st in H.get("path", {}).get("steps", []):
        out["step-" + st["id"]] = {"title": st["title"], "text": st["text"]}
    for sec in ("who", "honesty", "help"):
        if sec in H:
            out[sec] = dict(H[sec])
    return {"ui": {k: k for k in HOME_UI}, "home": out}


def ui_strings():
    src = open(os.path.join(ROOT, "assets", "app.js"), encoding="utf-8").read()
    found = re.findall(r'\bt\("((?:[^"\\]|\\.)*)"', src)
    # strings passed through t() indirectly (quiz, nav, glossary groups, scale names, growth names)
    found += re.findall(r'\["[a-z-]+", "#/[a-z]*", "([^"]+)"\]', src)
    found += re.findall(r'q: "([^"]+)"', src)
    g = re.search(r"const GROWTH_TEXT = \{(.*?)\};", src, re.S)
    if g:
        found += re.findall(r':\s*"([^"]+)"', g.group(1))
    found += re.findall(r'\["[a-z-]+", "([^"#][^"]*)"\]', src)
    found += ["macro", "meso", "micro", "flat", "linear", "branching", "exponential", "pool",
              "beginner", "intermediate", "academic", "essay", "talk", "paper", "book", "docs", "wiki", "article", "forum"]
    found = [s for s in found if s not in HOME_UI]
    out = {}
    for s in found:
        s = s.encode().decode("unicode_escape") if "\\" in s else s
        out[s] = s
    return out


def extract():
    db = read(os.path.join(ROOT, "patterns.json"))
    gl = read(os.path.join(ROOT, "data", "glossary.json"), [])
    pr = read(os.path.join(ROOT, "data", "primer.json"), {})
    works = read(os.path.join(ROOT, "data", "works.json"), [])
    trad = read(os.path.join(ROOT, "data", "traditions.json"), {})
    cfg = read(os.path.join(ROOT, "data", "config.json"), {})
    core = {"ui": ui_strings(), "patterns": {}, "glossary": {}, "primer": {}, "families": {}, "axes": {}, "about": {}}
    for p in db["patterns"]:
        e = {"name": p["name"], "plain": p.get("plain", p["summary"])}
        if p.get("cost"):
            e["costNote"] = p["cost"]["note"]
        if p.get("keepSmall"):
            e["keepSmall"] = p["keepSmall"]
        core["patterns"][p["id"]] = e
    for g in gl:
        core["glossary"][g["id"]] = {"term": g["term"], "short": g["short"], "long": g["long"]}
    if pr:
        core["primer"]["page"] = {k: pr[k] for k in ("intro", "families", "axes", "scale", "evidence") if k in pr}
        for part in pr.get("parts", []):
            core["primer"]["part-" + part["id"]] = {"name": part["name"], "plain": part["plain"], "example": part["example"], "caption": (part.get("diagram") or {}).get("caption", "")}
        if pr.get("ways"):
            core["primer"]["ways"] = {k: pr["ways"][k] for k in ("title", "intro", "note")}
            for w in pr["ways"]["items"]:
                core["primer"]["way-" + w["id"]] = {"name": w["name"], "plain": w["plain"], "example": w["example"], "caption": (w.get("diagram") or {}).get("caption", "")}
        for i, s in enumerate(pr.get("howToRead", [])):
            core["primer"]["read-" + str(i)] = {"text": s}
        for f in pr.get("firstSteps", []):
            core["primer"]["first-" + f["pattern"]] = {"why": f["why"]}
    for f in db["families"]:
        core["families"][f["id"]] = {"name": f["name"], "description": f["description"]}
    for a in db["axes"]:
        core["axes"][a["id"]] = {"name": a["name"]}
    for s in (cfg.get("about") or {}).get("sections", []):
        core["about"][s["id"]] = {"title": s["title"], "paragraphs": s["paragraphs"]}

    stories = {"samples": {}, "works": {}, "traditions": {}, "scenes": {}}
    for p in db["patterns"]:
        s = p.get("sample")
        if not s:
            continue
        e = {"title": s["title"], "setting": s["setting"]}
        for k, v in s.get("nodes", {}).items():
            e["node:" + k] = v
        for k, v in s.get("edges", {}).items():
            if v:
                e["edge:" + k] = v
        stories["samples"][p["id"]] = e
    for w in works:
        stories["works"][w["id"]] = {"plain": w["plain"], "lesson": w.get("lesson", "")}
        if w.get("lessons"):
            stories["works"][w["id"]]["lessons"] = w["lessons"]
    if trad:
        stories["traditions"]["page"] = {"intro": trad.get("intro", "")}
        for it in trad.get("items", []):
            stories["traditions"][it["id"]] = {k: it[k] for k in ("plain", "borrow", "cautions") if it.get(k)}
        for sc in trad.get("scenes", []):
            stories["scenes"][sc["id"]] = {"plain": sc["plain"]}
    write(os.path.join(I18N, "source.core.json"), core)
    write(os.path.join(I18N, "source.home.json"), home_part())
    extra = extra_part(db, works, trad, pr, set(core["ui"]))
    write(os.path.join(I18N, "source.extra.json"), extra)
    write(os.path.join(I18N, "source.names.json"), names_part(set(core["ui"]) | set(extra["ui"]) | set(HOME_UI)))
    write(os.path.join(I18N, "source.recipes.json"), recipes_part())
    ids = list(stories["samples"])
    half = len(ids) // 2
    write(os.path.join(I18N, "source.stories-1.json"), {"samples": {k: stories["samples"][k] for k in ids[:half]}})
    rest = dict(stories)
    rest["samples"] = {k: stories["samples"][k] for k in ids[half:]}
    write(os.path.join(I18N, "source.stories-2.json"), rest)
    old = os.path.join(I18N, "source.stories.json")
    if os.path.exists(old):
        os.remove(old)
    words = lambda o: sum(len(str(v).split()) for v in walk(o))
    print("core words:", words(core), " stories words:", words(stories))


def names_part(have_ui):
    """Names the interface passes through t() from data files: reading-list taxonomy, world regions, documentation
    link labels, and the regions and kinds of connection on Oslo's field map. (Oslo's own ideas and notes stay English.)"""
    ui = {}
    def add(x):
        if x and isinstance(x, str) and x not in have_ui:
            ui[x] = x
    tax = read(os.path.join(ROOT, "data", "reading_taxonomy.json"), {})
    for key in ("areas", "kinds", "perspectives", "access", "levels", "prominence"):
        for x in tax.get(key, []):
            add(x.get("name"))
            for sk in x.get("subkinds", []):
                add(sk.get("name"))
    src = open(os.path.join(ROOT, "assets", "app.js"), encoding="utf-8").read()
    m = re.search(r"const REGION_NAMES = \{(.*?)\};", src)
    if m:
        for v in re.findall(r':\s*"([^"]+)"', m.group(1)):
            add(v)
    rec = read(os.path.join(ROOT, "data", "recipes.json"), {})
    for tl in rec.get("tools", []):
        for d in tl.get("docs", []):
            add(d.get("label"))
    fm = read(os.path.join(ROOT, "data", "fieldmap.json"), {})
    for x in fm.get("regions", []) + fm.get("relations", []):
        add(x.get("name"))
    return {"ui": ui}


def recipes_part():
    """Build it: what each tool is, and each recipe's name, purpose and per-tool notes. Code stays as written."""
    rec = read(os.path.join(ROOT, "data", "recipes.json"), {})
    tools = {t["id"]: {"note": t["note"]} for t in rec.get("tools", []) if t.get("note")}
    recipes = {}
    for r in rec.get("recipes", []):
        e = {"name": r["name"], "what": r["what"]}
        for tool, note in (r.get("notes") or {}).items():
            if note:
                e["note:" + tool] = note
        recipes[r["id"]] = e
    notes = {k: {"text": v} for k, v in (rec.get("patternNotes") or {}).items()}
    return {"tools": tools, "recipes": recipes, "patternNotes": notes}


def extra_part(db, works, trad, pr, have_ui):
    """Short diagram text, tags, axis values and credits (added after the first translation round)."""
    ui = {}

    def add(x):
        if x and isinstance(x, str) and x not in have_ui:
            ui[x] = x

    def labels(d):
        for n in (d or {}).get("nodes", []):
            add(n.get("label"))
        for g in (d or {}).get("groups", []):
            add(g.get("label"))

    for a in db["axes"]:
        for v in a["values"]:
            add(v)
    pats = {}
    for p in db["patterns"]:
        labels(p.get("diagram"))
        for a in p.get("alsoCalled", []):
            add(a.get("by"))
        e = {}
        if (p.get("diagram") or {}).get("caption"):
            e["caption"] = p["diagram"]["caption"]
        if p.get("tags"):
            e["tags"] = p["tags"]
        if e:
            pats[p["id"]] = e
    wk = {}
    for w in works:
        labels(w.get("diagram"))
        e = {"caption": (w.get("diagram") or {}).get("caption", "")}
        for sh in w.get("shapes", []):
            e["role:" + sh["pattern"]] = sh["role"]
        wk[w["id"]] = e
    td, sc = {}, {}
    for it in (trad or {}).get("items", []):
        if it.get("diagram"):
            labels(it["diagram"])
            if it["diagram"].get("caption"):
                td[it["id"]] = {"caption": it["diagram"]["caption"]}
    for x in (trad or {}).get("scenes", []):
        e = {}
        for w in x.get("works", []):
            if w.get("note"):
                e["work:" + w["title"]] = w["note"]
        for r in x.get("terms", []):
            e["term:" + r["term"]] = r["meaning"]
        if e:
            sc[x["id"]] = e
    for part in (pr or {}).get("parts", []):
        labels(part.get("diagram"))
    return {"ui": ui, "patterns": pats, "works": wk, "traditions": td, "scenes": sc}


def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    else:
        yield o


def keys(o, prefix=""):
    out = set()
    if isinstance(o, dict):
        for k, v in o.items():
            out |= keys(v, prefix + "/" + k) if isinstance(v, dict) else {prefix + "/" + k}
    return out


PARTS = ("core", "stories-1", "stories-2", "extra", "home", "names", "recipes")


def deep_merge(a, b):
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(a.get(k), dict):
            deep_merge(a[k], v)
        else:
            a[k] = v
    return a


def check():
    for lang in LANGS:
        for name in PARTS:
            src = read(os.path.join(I18N, f"source.{name}.json"))
            tr = read(os.path.join(I18N, f"{lang}.{name}.json"))
            if tr is None:
                print(f"{lang}.{name}: missing")
                continue
            miss, extra = keys(src) - keys(tr), keys(tr) - keys(src)
            print(f"{lang}.{name}: {len(miss)} missing, {len(extra)} extra" + (f" e.g. {sorted(miss)[:4]}" if miss else ""))


def merge():
    for lang in LANGS:
        content = {}
        for name in PARTS:
            deep_merge(content, read(os.path.join(I18N, f"{lang}.{name}.json"), {}))
        write(os.path.join(ROOT, "i18n", f"{lang}.json"), content.pop("ui", {}))
        write(os.path.join(ROOT, "data", "i18n", f"{lang}.json"), content)
        print("merged", lang)


def _get(d, path):
    for k in path:
        d = d[k]
    return d


def _set(d, path, v):
    for k in path[:-1]:
        d = d.setdefault(k, {})
    d[path[-1]] = v


def _paths(o, prefix=()):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _paths(v, prefix + (k,)) if isinstance(v, dict) else [prefix + (k,)]


def missing():
    """Write build/i18n/missing.<lang>.json: only the English text each translation lacks, or whose English changed."""
    for lang in LANGS:
        todo = {}
        for name in PARTS:
            src = read(os.path.join(I18N, f"source.{name}.json"), {})
            tr = read(os.path.join(I18N, f"{lang}.{name}.json"), {})
            stamp = read(os.path.join(I18N, f"stamp.{name}.json"), {})
            tp = set(_paths(tr))
            for path in _paths(src):
                key = "/".join(path)
                changed = key in stamp and stamp[key] != _get(src, path)
                if path not in tp or changed:
                    _set(todo.setdefault(name, {}), path, _get(src, path))
        write(os.path.join(I18N, f"missing.{lang}.json"), todo)
        print(lang, sum(len(list(_paths(v))) for v in todo.values()), "strings to translate")


def fill():
    """Merge build/i18n/missing.<lang>.json (now translated) into the part files, drop keys the source no longer has,
    and record the English each translation was made from (stamp files) so later edits are noticed."""
    for lang in LANGS:
        done = read(os.path.join(I18N, f"missing.{lang}.json"), {})
        for name in PARTS:
            src = read(os.path.join(I18N, f"source.{name}.json"), {})
            path_tr = os.path.join(I18N, f"{lang}.{name}.json")
            tr = read(path_tr, {})
            for path in _paths(done.get(name, {})):
                _set(tr, path, _get(done[name], path))
            keep = set(_paths(src))
            clean = {}
            for path in _paths(tr):
                if path in keep:
                    _set(clean, path, _get(tr, path))
            write(path_tr, clean)
        print("filled", lang)
    for name in PARTS:
        src = read(os.path.join(I18N, f"source.{name}.json"), {})
        write(os.path.join(I18N, f"stamp.{name}.json"), {"/".join(p): _get(src, p) for p in _paths(src)})


if __name__ == "__main__":
    {"extract": extract, "merge": merge, "check": check, "missing": missing, "fill": fill}[sys.argv[1]]()
