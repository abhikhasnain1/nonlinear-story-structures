/* Field Guide to Nonlinear Story Structures — single-page app.
   Routes live in the hash (#/start, #/pattern/<id>, ...). All content comes from JSON files beside the page. */
(function () {
  "use strict";
  const D = window.FGDiagram;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const store = {
    get(k) { try { return localStorage.getItem("fg:" + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem("fg:" + k, v); } catch (e) { /* storage unavailable */ } }
  };

  const S = { // site data
    db: null, glossary: [], primer: null, works: [], recipes: null, reading: null, traditions: null,
    config: {}, credits: [], ui: {}, content: {}, lang: "en", termIndex: null
  };
  const LANG_FONTS = {
    hi: "family=Noto+Sans+Devanagari:wght@400;600;700",
    bn: "family=Noto+Sans+Bengali:wght@400;600;700",
    "zh-Hans": "family=Noto+Sans+SC:wght@400;600;700"
  };

  /* ---------- text helpers ---------- */
  function t(s, vars) {
    let out = (S.lang !== "en" && S.ui[s]) || s;
    if (vars) for (const k in vars) out = out.split("{" + k + "}").join(vars[k]);
    return out;
  }
  // translated content field, falling back to English
  function tc(kind, id, field, fallback) {
    const c = S.content[kind] && S.content[kind][id];
    return (c && c[field]) || fallback;
  }
  const famName = f => tc("families", f.id, "name", f.name);
  const famDesc = f => tc("families", f.id, "description", f.description);
  const patName = p => tc("patterns", p.id, "name", p.name);
  const patPlain = p => tc("patterns", p.id, "plain", p.plain || p.summary);
  const pById = id => S.db.patterns.find(p => p.id === id);
  const axisById = id => S.db.axes.find(a => a.id === id);
  const gById = id => S.glossary.find(g => g.id === id);
  const confLabel = c => ({ sourced: t("Sourced"), "partly-sourced": t("Partly sourced"), unverified: t("Unverified") }[c] || c);
  // What each growth value means for the writer, in plain words (patterns.json cost.growth).
  const GROWTH_TEXT = {
    flat: "the amount of writing stays about the same, however long the story gets.",
    linear: "each new scene or choice adds about the same amount of writing.",
    branching: "every branch adds its own scenes, so writing grows with each new branch.",
    exponential: "every choice doubles the number of scenes to write.",
    pool: "you add one piece at a time, and each piece can be used in many places."
  };
  const costLabel = c => ({ low: t("Low writing cost"), medium: t("Medium writing cost"), high: t("High writing cost"), "very-high": t("Very high writing cost") }[c] || c);

  // Wrap glossary terms found in plain English text in tooltip buttons (first use of each term only).
  function linkTerms(text, seen = new Set()) {
    if (!text) return "";
    if (S.lang !== "en" || !S.termIndex) return esc(text);
    const { re, map } = S.termIndex;
    let out = "", last = 0, m;
    re.lastIndex = 0;
    while ((m = re.exec(text))) {
      const id = map[m[0].toLowerCase()];
      if (!id || seen.has(id)) continue;
      seen.add(id);
      out += esc(text.slice(last, m.index)) + `<button type="button" class="term" data-term="${esc(id)}">${esc(m[0])}</button>`;
      last = m.index + m[0].length;
    }
    return out + esc(text.slice(last));
  }
  function buildTermIndex() {
    const map = {};
    for (const g of S.glossary) for (const m of g.match || []) if (m && m.length > 2) map[m.toLowerCase()] = g.id;
    const keys = Object.keys(map).sort((a, b) => b.length - a.length).map(k => k.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    if (!keys.length) return null;
    return { re: new RegExp("\\b(" + keys.join("|") + ")\\b", "gi"), map };
  }

  /* ---------- tooltips ---------- */
  let tipEl = null;
  function closeTip() { if (tipEl) { tipEl.remove(); tipEl = null; } }
  function openTip(btn) {
    closeTip();
    const g = gById(btn.dataset.term); if (!g) return;
    tipEl = document.createElement("div");
    tipEl.className = "tip"; tipEl.setAttribute("role", "dialog");
    tipEl.innerHTML = `<b>${esc(tc("glossary", g.id, "term", g.term))}</b><span>${esc(tc("glossary", g.id, "short", g.short))}</span><a href="#/glossary/${esc(g.id)}">${t("More in the glossary")}</a>`;
    document.body.appendChild(tipEl);
    const r = btn.getBoundingClientRect(), w = tipEl.offsetWidth;
    const left = Math.min(Math.max(16, r.left + window.scrollX), window.scrollX + document.documentElement.clientWidth - w - 16);
    tipEl.style.left = left + "px";
    tipEl.style.top = (r.bottom + window.scrollY + 6) + "px";
  }

  /* ---------- shared pieces ---------- */
  function diagramSvg(d, name, opts = {}) {
    return D.render(d, Object.assign({ label: t("Diagram of {name}", { name }), text: x => t(x) }, opts));
  }
  function describe(d, sample, caption) {
    if (!d) return "";
    const kindName = k => tc("glossary", "kind-" + k, "term", (gById("kind-" + k) || {}).term || k);
    const edgeName = k => tc("glossary", "edge-" + k, "term", (gById("edge-" + k) || {}).term || k);
    const name = n => (n.label ? t(n.label) + " " : "") + "(" + kindName(n.kind) + (sample && sample.nodes && sample.nodes[n.id] ? ": " + sample.nodes[n.id] : "") + ")";
    const nodes = Object.fromEntries(d.nodes.map(n => [n.id, n]));
    const items = d.edges.filter(e => nodes[e.from] && nodes[e.to]).map(e => `<li>${esc(e.from)} → ${esc(e.to)} — ${esc(edgeName(e.kind))}${sample && sample.edges && sample.edges[e.from + ">" + e.to] ? ": " + esc(sample.edges[e.from + ">" + e.to]) : ""}</li>`).join("");
    const nodeList = d.nodes.map(n => `<li><b>${esc(n.id)}</b>: ${esc(name(n))}</li>`).join("");
    return `<details class="desc"><summary>${t("Text description of the diagram")}</summary><p class="cap" style="margin-top:8px">${esc(caption || d.caption || "")}</p><p class="label" style="margin-top:8px">${t("Points")}</p><ol>${nodeList}</ol><p class="label" style="margin-top:8px">${t("Connections")}</p><ol>${items}</ol></details>`;
  }
  function legendHtml() {
    const L = D.legendItems();
    const gname = (pre, k) => tc("glossary", pre + k, "term", (gById(pre + k) || {}).term || k);
    return `<details class="legend-box" ${store.get("legend") === "closed" ? "" : "open"} id="legend-box"><summary>${t("How to read the diagrams")}</summary><div class="legend">` +
      L.nodes.map(n => `<div>${n.svg}<a href="#/glossary/kind-${n.kind}">${esc(gname("kind-", n.kind))}</a></div>`).join("") +
      L.edges.map(e => `<div>${e.svg}<a href="#/glossary/edge-${e.kind}">${esc(gname("edge-", e.kind))}</a></div>`).join("") + `</div></details>`;
  }
  const kebab = s => String(s).replace(/[A-Z]/g, m => "-" + m.toLowerCase());
  const badge = (cls, text) => `<span class="badge ${esc(cls)}">${esc(text)}</span>`;
  function patternCard(p, current) {
    return `<a class="card" href="#/pattern/${esc(p.id)}" data-id="${esc(p.id)}" aria-current="${current === p.id}">
      ${diagramSvg(p.diagram, patName(p))}
      <h3>${esc(patName(p))}</h3>
      <div><p class="sum">${esc(patPlain(p))}</p>
      <div class="meta">${badge(p.confidence, confLabel(p.confidence))}${p.cost ? badge("cost-" + p.cost.level, costLabel(p.cost.level)) : ""}<span class="label">${esc(t(p.scale))}</span></div></div></a>`;
  }
  function pill(href, text) { return `<a class="pill" href="${esc(href)}">${esc(text)}</a>`; }
  // Ideas on Oslo's field map that point to a pattern, glossary term, work, tradition or source (kind: patterns, glossary, works, traditions, sources).
  function mapIdeas(kind, id) {
    const ideas = ((S.fieldmap || {}).ideas || []).filter(i => !i.retired && (i[kind] || []).includes(id));
    return ideas.length ? `<div class="pills map-pills">${ideas.map(i => `<a class="pill map-pill" href="#/map/${esc(i.id)}">${esc(i.label)}</a>`).join("")}</div>` : "";
  }

  /* ---------- views ---------- */
  const filters = { family: "", q: "", conf: "", scale: "", cost: "" };
  function matches(p) {
    if (filters.family && p.family !== filters.family) return false;
    if (filters.conf && p.confidence !== filters.conf) return false;
    if (filters.scale && p.scale !== filters.scale) return false;
    if (filters.cost && (!p.cost || p.cost.level !== filters.cost)) return false;
    if (!filters.q) return true;
    const hay = [p.name, patName(p), p.summary, p.plain, p.structure, ...(p.aliases || []), ...((p.alsoCalled || []).map(a => a.name)), ...(p.tags || []),
      ...(p.examples || []).map(x => x.title), ...(p.examplesMore || []).map(x => x.title), ...(p.namedBy || []).map(x => x.term), ...(p.localNames || []).map(x => x.term)].join(" ").toLowerCase();
    return filters.q.toLowerCase().split(/\s+/).every(w => hay.includes(w));
  }

  function viewCatalogue(openId) {
    const db = S.db;
    const by = c => db.patterns.filter(p => p.confidence === c).length;
    const html = `
      <div class="page-head">
        <h1>${t("Patterns")}</h1>
        <p>${t("Every recurring shape found in branching interactive fiction, games and dialogue, drawn as a diagram. Each card explains the shape in plain words, says how much writing it takes as your story grows, lets you play a tiny sample story, and shows where the name comes from.")}</p>
        <div class="cta-row"><a class="btn" href="#/start">${t("New here? Start here")}</a><a class="btn ghost" href="#/choose">${t("Which shapes fit my story?")}</a><a class="btn ghost" href="#/glossary">${t("Glossary")}</a></div>
        <div class="stats"><span><b>${db.patterns.length}</b> ${t("patterns")}</span><span><b>${db.families.length}</b> <a href="#/glossary/family">${t("families")}</a></span><span><b>${db.axes.length}</b> <a href="#/glossary/classification-axis">${t("classification axes")}</a></span><span><b>${db.sources.length}</b> <a href="#/reading">${t("sources")}</a></span><span><b>${by("sourced")}</b> ${t("sourced")} · <b>${by("partly-sourced")}</b> ${t("partly")} · <b>${by("unverified")}</b> ${t("unverified")}</span></div>
      </div>
      <div class="controls" id="controls">
        <div class="row">
          <input type="search" id="q" placeholder="${esc(t("Search names, other names, games…"))}" aria-label="${esc(t("Search patterns"))}" value="${esc(filters.q)}">
          <select id="f-conf" aria-label="${esc(t("Filter by evidence"))}"><option value="">${t("Any evidence")}</option><option value="sourced">${t("Sourced")}</option><option value="partly-sourced">${t("Partly sourced")}</option><option value="unverified">${t("Unverified")}</option></select>
          <select id="f-scale" aria-label="${esc(t("Filter by scale"))}"><option value="">${t("Any scale")}</option><option value="macro">${t("Whole work (macro)")}</option><option value="meso">${t("Part of a work (meso)")}</option><option value="micro">${t("Building block (micro)")}</option></select>
          <select id="f-cost" aria-label="${esc(t("Filter by writing cost"))}"><option value="">${t("Any writing cost")}</option><option value="low">${t("Low writing cost")}</option><option value="medium">${t("Medium writing cost")}</option><option value="high">${t("High writing cost")}</option><option value="very-high">${t("Very high writing cost")}</option></select>
        </div>
        <div class="row" id="families" role="group" aria-label="${esc(t("Families"))}"></div>
      </div>
      ${legendHtml()}
      <div class="layout" id="layout"><div id="list"></div><aside class="sheet" id="sheet" hidden aria-live="polite"></aside></div>`;
    $("#view").innerHTML = html;
    $("#f-conf").value = filters.conf; $("#f-scale").value = filters.scale; $("#f-cost").value = filters.cost;
    renderFamilies(); renderList(openId);
    $("#q").addEventListener("input", e => { filters.q = e.target.value.trim(); renderList(openId); });
    $("#f-conf").addEventListener("change", e => { filters.conf = e.target.value; renderList(openId); });
    $("#f-scale").addEventListener("change", e => { filters.scale = e.target.value; renderList(openId); });
    $("#f-cost").addEventListener("change", e => { filters.cost = e.target.value; renderList(openId); });
    $("#legend-box").addEventListener("toggle", e => store.set("legend", e.target.open ? "open" : "closed"));
    if (openId) renderSheet(openId);
  }
  function renderFamilies() {
    const count = id => S.db.patterns.filter(p => p.family === id).length;
    $("#families").innerHTML = `<button class="chip" data-fam="" aria-pressed="${!filters.family}">${t("All")}<span class="n">${S.db.patterns.length}</span></button>` +
      S.db.families.map(f => `<button class="chip" data-fam="${esc(f.id)}" aria-pressed="${filters.family === f.id}">${esc(famName(f))}<span class="n">${count(f.id)}</span></button>`).join("");
  }
  function renderList(openId) {
    const fams = S.db.families.filter(f => !filters.family || f.id === filters.family);
    let html = "", shown = 0;
    for (const f of fams) {
      const ps = S.db.patterns.filter(p => p.family === f.id && matches(p));
      if (!ps.length) continue;
      shown += ps.length;
      html += `<section class="family" id="fam-${esc(f.id)}"><header><h2>${esc(famName(f))}</h2><p>${linkTerms(famDesc(f))}</p></header><div class="grid">${ps.map(p => patternCard(p, openId)).join("")}</div></section>`;
    }
    $("#list").innerHTML = shown ? html : `<p class="empty">${t("No pattern matches. Clear the search or pick another family.")}</p>`;
  }

  function renderSheet(id) {
    const p = pById(id), el = $("#sheet");
    if (!el) return;
    $$(".card").forEach(c => c.setAttribute("aria-current", c.dataset.id === id));
    if (!p) { el.hidden = true; $("#layout").classList.remove("open"); return; }
    const fam = S.db.families.find(f => f.id === p.family);
    const seen = new Set();
    const list = a => a && a.length ? `<ul>${a.map(x => `<li>${linkTerms(x, seen)}</li>`).join("")}</ul>` : "<p>—</p>";
    const named = (p.namedBy || []).map(n => {
      const rs = Array.isArray((S.reading || {}).sources) ? S.reading.sources.find(x => x.id === n.source) : null;
      const s = rs ? { author: (rs.authors || []).join(", "), title: rs.title, year: rs.year, url: rs.url } : S.db.sources.find(x => x.id === n.source);
      if (!s) return `<li><b>${esc(n.term)}</b></li>`;
      return `<li><b>${esc(n.term)}</b> — ${esc(s.author)}${s.year ? ", " + esc(s.year) : ""}, ${s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>` : esc(s.title)}</li>`;
    }).join("");
    const also = (p.alsoCalled && p.alsoCalled.length) ? p.alsoCalled : (p.aliases || []).map(a => ({ name: a, by: "" }));
    const recipeIds = (S.recipes && S.recipes.patternRecipes && S.recipes.patternRecipes[p.id]) || [];
    const recipes = recipeIds.map(r => (S.recipes.recipes || []).find(x => x.id === r)).filter(Boolean);
    const works = S.works.filter(w => (w.shapes || []).some(s => s.pattern === p.id));
    const sample = p.sample && p.sample.nodes ? p.sample : null;
    el.innerHTML = `
      <div class="top"><div><h2>${esc(patName(p))}</h2><p class="muted meta-line">${esc(fam ? famName(fam) : p.family)} · ${esc(t(p.scale))}</p></div><button class="close" id="close">${t("Close")}</button></div>
      <p class="plain">${esc(patPlain(p))}</p>
      <div class="actions"><a class="btn small ghost" href="#/compare/${esc(p.id)}/${esc((p.relatedIds || [])[0] || "")}">${t("Compare")}</a>${recipes.length ? `<a class="btn small ghost" href="#/build/${esc(recipes[0].id)}">${t("Build it")}</a>` : ""}<button class="btn small ghost" id="copy-link">${t("Copy link")}</button></div>
      ${also.length ? `<section><span class="label">${t("Also called")}</span><ul class="also">${also.map(a => `<li><b>${esc(a.name)}</b>${a.by ? ` — ${esc(t(a.by))}` : ""}</li>`).join("")}</ul></section>` : ""}
      ${p.localNames && p.localNames.length ? `<section><span class="label">${t("Names in other languages")}</span><ul class="also">${p.localNames.map(a => `<li><b lang="${esc(a.lang)}">${esc(a.term)}</b> — ${esc(a.language)}${a.note ? ", " + esc(a.note) : ""}</li>`).join("")}</ul></section>` : ""}
      ${p.tags && p.tags.length ? `<section><span class="label">${t("Features")}</span><div class="pills">${tc("patterns", p.id, "tags", p.tags).map(x => `<span class="pill">${esc(x)}</span>`).join("")}</div></section>` : ""}
      <div class="figure" id="fig">${diagramSvg(p.diagram, patName(p), { interactive: !!sample, nodeLabel: n => (sample && sample.nodes[n.id]) || n.id })}<p class="cap">${esc(tc("patterns", p.id, "caption", p.diagram && p.diagram.caption))}</p>${describe(p.diagram, sample, tc("patterns", p.id, "caption", ""))}</div>
      ${sample ? `<section><span class="label">${t("Sample story")}</span><h3>${esc(tc("samples", p.id, "title", sample.title))}</h3><p class="muted">${esc(tc("samples", p.id, "setting", sample.setting))}</p><div class="player" id="player"></div></section>` : ""}
      ${p.cost ? `<section><span class="label">${t("How much writing it takes")}</span><div class="costbox"><div>${badge("cost-" + p.cost.level, costLabel(p.cost.level))}</div>${GROWTH_TEXT[p.cost.growth] ? `<p><b>${t("As the story grows:")}</b> ${t(GROWTH_TEXT[p.cost.growth])}</p>` : ""}<p>${esc(tc("patterns", p.id, "costNote", p.cost.note))}</p>${p.keepSmall ? `<p><b>${t("Keep it small:")}</b> ${esc(tc("patterns", p.id, "keepSmall", p.keepSmall))}</p>` : ""}</div></section>` : ""}
      <section><span class="label">${t("Structure")}</span><p>${linkTerms(p.structure, seen)}</p></section>
      <section><span class="label">${t("State and memory")}</span><p>${linkTerms(p.stateUse, seen)}</p></section>
      <section><span class="label">${t("How it plays")}</span><p>${linkTerms(p.experience, seen)}</p></section>
      <section class="twoup"><div><span class="label">${t("Strengths")}</span>${list(p.strengths)}</div><div><span class="label">${t("Weaknesses")}</span>${list(p.weaknesses)}</div></section>
      ${p.twoPlayerNotes ? `<section><span class="label">${t("For two players")}</span><p>${linkTerms(p.twoPlayerNotes, seen)}</p></section>` : ""}
      ${recipes.length ? `<section><span class="label">${t("Build it in a free tool")}</span><div class="pills">${recipes.map(r => pill("#/build/" + r.id, tc("recipes", r.id, "name", r.name))).join("")}</div>${S.recipes.patternNotes && S.recipes.patternNotes[p.id] ? `<p>${esc(tc("patternNotes", p.id, "text", S.recipes.patternNotes[p.id]))}</p>` : ""}</section>` : ""}
      <section><span class="label">${t("Examples")}</span>${[...(p.examples || []), ...(p.examplesMore || [])].length ? `<ul>${[...(p.examples || []), ...(p.examplesMore || [])].map(x => `<li><b>${esc(x.title)}</b>${x.origin ? ` <span class="muted">(${esc(x.origin)})</span>` : ""}${x.note ? " — " + esc(x.note) : ""}</li>`).join("")}</ul>` : "<p>—</p>"}</section>
      ${p.origin && p.origin.work && S.works.find(x => x.id === p.origin.work) ? `<section><span class="label">${t("Comes from")}</span><p><a href="#/works/${esc(p.origin.work)}">${esc(S.works.find(x => x.id === p.origin.work).title)}</a></p></section>` : ""}
      ${p.origin && p.origin.tradition ? `<section><span class="label">${t("Comes from")}</span><p><a href="#/traditions/${esc(p.origin.tradition)}">${esc((((S.traditions || {}).items || []).find(x => x.id === p.origin.tradition) || {}).name || p.origin.tradition)}</a>${p.origin.region ? ` <span class="muted">(${esc(p.origin.region)})</span>` : ""}</p></section>` : ""}
      ${works.length ? `<section><span class="label">${t("Seen in these works")}</span><div class="pills">${works.map(w => pill("#/works/" + w.id, w.title)).join("")}</div></section>` : ""}
      ${mapIdeas("patterns", p.id) ? `<section><span class="label">${t("Ideas behind it, on Oslo's field map")}</span>${mapIdeas("patterns", p.id)}</section>` : ""}
      <section><span class="label">${t("Where the name comes from")}</span>${named ? `<ul>${named}</ul>` : `<p>${t("No published source found so far names this shape.")}</p>`}<p>${badge(p.confidence, confLabel(p.confidence))} <a href="#/glossary/${esc(p.confidence)}">${t("What this means")}</a></p></section>
      ${p.axes ? `<section><span class="label"><a href="#/glossary/classification-axis">${t("Classification")}</a></span><dl class="axes">${Object.entries(p.axes).map(([k, v]) => `<dt><a href="#/glossary/axis-${esc(kebab(k))}">${esc(tc("axes", k, "name", (axisById(k) || { name: k }).name))}</a></dt><dd>${esc(t(v))}</dd>`).join("")}</dl></section>` : ""}
      ${(p.relatedIds || []).length ? `<section><span class="label">${t("Related shapes")}</span><div class="pills">${p.relatedIds.map(r => pById(r) ? pill("#/pattern/" + r, patName(pById(r))) : "").join("")}</div></section>` : ""}`;
    el.hidden = false; $("#layout").classList.add("open");
    $("#close").onclick = () => { location.hash = "#/patterns"; };
    $("#copy-link").onclick = e => copyText(location.href, e.target);
    if (sample) mountPlayer(p, sample);
    if (window.matchMedia("(max-width: 1099px)").matches) el.scrollIntoView({ block: "start" });
    else el.scrollTop = 0;
  }

  /* ---------- sample story player ---------- */
  function mountPlayer(p, sample) {
    const box = $("#player"), fig = $("#fig svg");
    const edges = p.diagram.edges;
    const start = (sample.path && sample.path[0]) || (p.diagram.nodes.find(n => n.kind === "start") || p.diagram.nodes[0]).id;
    let hist = [start], timer = null;
    const label = (a, b) => tc("samples", p.id, "edge:" + a + ">" + b, (sample.edges || {})[a + ">" + b]);
    const passage = id => tc("samples", p.id, "node:" + id, sample.nodes[id]) || "";
    function paint() {
      const cur = hist[hist.length - 1], prev = hist[hist.length - 2];
      const trail = new Set(); for (let i = 1; i < hist.length; i++) trail.add(hist[i - 1] + ">" + hist[i]);
      $$(".node", fig).forEach(g => { const on = g.dataset.n === cur; const s = $(".n-shape", g); if (s) s.classList.toggle("is-current", on); g.classList.toggle("dim", !hist.includes(g.dataset.n) && !on); });
      $$(".edge", fig).forEach(g => { const on = trail.has(g.dataset.e); $("path", g).classList.toggle("is-trail", on); g.classList.toggle("dim", !on); });
      const outs = edges.filter(e => e.from === cur && e.to !== cur);
      const seenOut = new Set();
      const btns = outs.filter(e => !seenOut.has(e.to) && seenOut.add(e.to)).map(e => `<button class="btn small ghost" data-go="${esc(e.to)}">${esc(label(e.from, e.to) || t("Go to {n}", { n: e.to }))}</button>`).join("");
      box.innerHTML = `${prev ? `<p class="via">${esc(label(prev, cur) || "")}</p>` : ""}<p class="passage">${esc(passage(cur))}</p>
        <div class="ctrl">${btns || `<span class="muted">${t("The story ends here.")}</span>`}</div>
        <div class="ctrl"><button class="btn small ghost" data-act="back" ${hist.length < 2 ? "disabled" : ""}>${t("Back")}</button><button class="btn small ghost" data-act="restart">${t("Start again")}</button>${sample.path && sample.path.length > 1 ? `<button class="btn small ghost" data-act="auto">${timer ? t("Stop") : t("Play the suggested path")}</button>` : ""}<span class="step">${t("Step {n}", { n: hist.length })}</span></div>`;
    }
    function go(id) { hist.push(id); paint(); }
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    box.addEventListener("click", e => {
      const b = e.target.closest("button"); if (!b) return;
      if (b.dataset.go) { stop(); go(b.dataset.go); }
      else if (b.dataset.act === "back") { stop(); if (hist.length > 1) { hist.pop(); paint(); } }
      else if (b.dataset.act === "restart") { stop(); hist = [start]; paint(); }
      else if (b.dataset.act === "auto") {
        if (timer) { stop(); paint(); return; }
        hist = [sample.path[0]]; let i = 0;
        const slow = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 3200 : 2000;
        timer = setInterval(() => { i++; if (i >= sample.path.length) { stop(); paint(); return; } hist.push(sample.path[i]); paint(); }, slow);
        paint();
      }
    });
    fig.addEventListener("click", e => { const h = e.target.closest(".n-hit"); if (h) { stop(); go(h.dataset.n); } });
    fig.addEventListener("keydown", e => { const h = e.target.closest(".n-hit"); if (h && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); stop(); go(h.dataset.n); } });
    paint();
  }

  /* ---------- Home ---------- */
  function viewHome() {
    const H = S.home;
    if (!H) { viewCatalogue(); return; }
    const h = (sec, f, fb) => tc("home", sec, f, fb);
    const db = S.db;
    // Gallery: two sourced patterns from every family, split across two rows that drift in opposite directions.
    const picks = [];
    db.families.forEach(f => {
      const ps = db.patterns.filter(p => p.family === f.id);
      const best = [...ps.filter(p => p.confidence === "sourced"), ...ps.filter(p => p.confidence !== "sourced")];
      best.slice(0, 2).forEach(p => picks.push(p));
    });
    const half = Math.ceil(picks.length / 2);
    const tile = (p, copy) => `<a class="gallery-card" href="#/pattern/${esc(p.id)}"${copy ? ' aria-hidden="true" tabindex="-1"' : ""}>${diagramSvg(p.diagram, patName(p))}<span>${esc(patName(p))}</span></a>`;
    const row = (ps, reverse) => `<div class="gallery-row${reverse ? " reverse" : ""}">${ps.map(p => tile(p, false)).join("")}${ps.map(p => tile(p, true)).join("")}</div>`;
    const by = c => db.patterns.filter(p => p.confidence === c).length;
    $("#view").innerHTML = `
      <section class="home-hero">
        <h1>${t("Field Guide to Nonlinear Story Structures")}</h1>
        <p class="lead">${esc(h("hero", "lead", H.hero.lead))}</p>
        <div class="cta-row"><a class="btn big" href="#/start">${esc(h("hero", "cta", H.hero.cta))} →</a><a class="btn ghost big" href="#/patterns">${esc(h("hero", "secondary", H.hero.secondary))}</a></div>
        <div class="stats"><span><b>${db.patterns.length}</b> ${t("patterns")}</span><span><b>${db.families.length}</b> ${t("families")}</span><span><b>${((S.traditions || {}).items || []).length}</b> ${t("traditions")}</span><span><b>${(S.config.languages || []).length}</b> ${t("languages")}</span><span><b>${by("sourced")}</b> ${t("sourced")}</span></div>
      </section>
      <section class="gallery" id="gallery" aria-label="${esc(t("Pattern gallery"))}">
        ${row(picks.slice(0, half), false)}${row(picks.slice(half), true)}
        <button class="icon-btn gallery-pause" id="gallery-pause" type="button" aria-pressed="false" aria-label="${esc(t("Pause"))}" title="${esc(t("Pause"))}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg></button>
      </section>
      <section class="block"><h2>${esc(h("why", "title", H.why.title))}</h2>${H.why.intro ? `<p class="why-intro">${esc(h("why", "intro", H.why.intro))}</p>` : ""}
        <div class="why-grid">${H.why.items.map(it => `<article class="panel"><h3>${esc(h("why-" + it.id, "title", it.title))}</h3><p>${esc(h("why-" + it.id, "text", it.text))}</p></article>`).join("")}</div></section>
      <section class="block"><h2>${esc(h("what", "title", H.what.title))}</h2>${H.what.intro ? `<p class="why-intro">${esc(h("what", "intro", H.what.intro))}</p>` : ""}
        <div class="what-grid">${H.what.items.map(it => `<a class="panel link-panel" href="${esc(it.href)}"><h3>${esc(h("what-" + it.id, "title", it.title))}</h3><p>${esc(h("what-" + it.id, "text", it.text))}</p></a>`).join("")}</div></section>
      <section class="block home-help"><div class="prose"><h2>${esc(h("help", "title", H.help.title))}</h2><p>${esc(h("help", "text", H.help.text))}</p></div>
        <div class="cta-row"><a class="btn" href="#/start">${esc(h("hero", "cta", H.hero.cta))} →</a><a class="btn ghost" href="#/contribute">${esc(h("help", "cta", H.help.cta))}</a></div></section>`;
  }

  function wireGallery() {
    const g = $("#gallery"), b = $("#gallery-pause");
    if (!g || !b) return;
    const PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>';
    const PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>';
    const set = paused => {
      g.classList.toggle("paused", paused);
      b.setAttribute("aria-pressed", paused);
      b.innerHTML = paused ? PLAY : PAUSE;
      const label = paused ? t("Play") : t("Pause");
      b.setAttribute("aria-label", label); b.title = label;
      store.set("gallery-paused", paused ? "1" : "");
    };
    b.onclick = () => set(!g.classList.contains("paused"));
    set(store.get("gallery-paused") === "1");
  }

  /* ---------- Start here ---------- */
  function viewStart() {
    const pr = S.primer;
    if (!pr) { $("#view").innerHTML = `<p class="empty">${t("This page is being written.")}</p>`; return; }
    const tp = (f, fb) => tc("primer", "page", f, fb);
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("How branching stories are built")}</h1><p>${esc(tp("intro", pr.intro))}</p></div>
      <div class="section-gap">
        <section class="block" style="border:0"><h2>${t("Five parts make every shape")}</h2><p class="muted" style="max-width:78ch">${t("Every pattern in this guide is a different mix of the same five parts.")}</p></section>
        <div class="panel-grid">${pr.parts.map((x, i) => `<article class="panel"><h3>${i + 1}. ${esc(tc("primer", "part-" + x.id, "name", x.name))}</h3><div class="figure">${diagramSvg(x.diagram, x.name)}<p class="cap">${esc(tc("primer", "part-" + x.id, "caption", x.diagram && x.diagram.caption))}</p></div><p>${linkTerms(tc("primer", "part-" + x.id, "plain", x.plain))}</p><p class="muted"><b>${t("Example:")}</b> ${esc(tc("primer", "part-" + x.id, "example", x.example))}</p></article>`).join("")}</div>
        ${pr.ways ? `<section class="block" id="ways"><h2>${esc(tc("primer", "ways", "title", pr.ways.title))}</h2><div class="prose"><p>${esc(tc("primer", "ways", "intro", pr.ways.intro))}</p></div></section>
        <div class="panel-grid">${pr.ways.items.map(w => `<article class="panel" id="way-${esc(w.id)}"><h3>${esc(tc("primer", "way-" + w.id, "name", w.name))}</h3>${w.diagram ? `<div class="figure">${diagramSvg(w.diagram, w.name)}<p class="cap">${esc(tc("primer", "way-" + w.id, "caption", w.diagram.caption))}</p></div>` : ""}<p>${linkTerms(tc("primer", "way-" + w.id, "plain", w.plain))}</p><p class="muted"><b>${t("Example:")}</b> ${esc(tc("primer", "way-" + w.id, "example", w.example))}</p>${(w.see || []).length ? `<div class="pills">${w.see.map(p => pById(p) ? pill("#/pattern/" + p, patName(pById(p))) : "").join("")}</div>` : ""}</article>`).join("")}</div>
        <div class="prose"><p>${esc(tc("primer", "ways", "note", pr.ways.note))} <a href="#/glossary/storylet">${t("Storylet in the glossary")}</a></p></div>` : ""}
        <section class="block"><h2>${t("How to read a card")}</h2><ol class="prose" style="padding-left:24px">${(pr.howToRead || []).map((s, i) => `<li>${linkTerms(tc("primer", "read-" + i, "text", s))}</li>`).join("")}</ol></section>
        <section class="block"><h2>${t("Families")}</h2><div class="prose"><p>${linkTerms(tp("families", pr.families))}</p></div><div class="pills">${S.db.families.map(f => pill("#/patterns", famName(f))).join("")}</div></section>
        <section class="block"><h2>${t("Classification axes")}</h2><div class="prose"><p>${linkTerms(tp("axes", pr.axes))}</p></div><div class="pills">${S.db.axes.map(a => pill("#/glossary/axis-" + kebab(a.id), tc("axes", a.id, "name", a.name))).join("")}</div></section>
        <section class="block"><h2>${t("Scale: macro, meso, micro")}</h2><div class="prose"><p>${linkTerms(tp("scale", pr.scale))}</p></div></section>
        <section class="block"><h2>${t("How sure we are: evidence levels")}</h2><div class="prose"><p>${linkTerms(tp("evidence", pr.evidence))}</p></div></section>
        <section class="block"><h2>${t("Good shapes to look at first")}</h2><div class="grid">${(pr.firstSteps || []).map(f => { const p = pById(f.pattern); return p ? `<a class="card" href="#/pattern/${esc(p.id)}">${diagramSvg(p.diagram, patName(p))}<h3>${esc(patName(p))}</h3><p class="sum">${esc(tc("primer", "first-" + p.id, "why", f.why))}</p></a>` : ""; }).join("")}</div></section>
        <div class="cta-row"><a class="btn" href="#/choose">${t("Which shapes fit my story?")}</a><a class="btn ghost" href="#/patterns">${t("Browse all patterns")}</a><a class="btn ghost" href="#/build">${t("Build one in a free tool")}</a></div>
      </div>`;
  }

  /* ---------- Chooser ---------- */
  const QUIZ = [
    { id: "scope", q: "What are you designing?", opts: [["whole", "A whole story or game"], ["talk", "A conversation"], ["part", "A small part inside a scene"]] },
    { id: "players", q: "How many people play together?", opts: [["one", "One"], ["two", "Two or more"]] },
    { id: "budget", q: "How much can you write?", opts: [["small", "A short piece, alone"], ["medium", "A medium project"], ["large", "A large project, maybe with a team"]] },
    { id: "replay", q: "Should readers play more than once?", opts: [["yes", "Yes, each time should show something new"], ["no", "Once is enough"]] },
    { id: "trunk", q: "Should everyone share one main storyline?", opts: [["yes", "Yes"], ["partial", "Partly"], ["no", "No, each reader's story can be very different"]] },
    { id: "decider", q: "Who or what picks what comes next?", opts: [["player", "The reader picks a choice"], ["system", "The game picks scenes that fit the situation"], ["explore", "The reader explores or searches freely"]] },
    { id: "time", q: "Should time repeat or loop?", opts: [["yes", "Yes"], ["no", "No"]] },
    { id: "about", q: "What is your story mostly about?", opts: [["epistemic", "Finding out what happened"], ["dramatic", "Relationships between people"], ["epic", "Surviving or travelling through a world"]] }
  ];
  const quiz = {};
  function scorePattern(p) {
    const a = p.axes || {}, why = [];
    let s = 0;
    const add = (n, reason) => { s += n; if (n > 0 && reason) why.push(reason); };
    const cost = p.cost ? p.cost.level : "medium";
    if (quiz.scope === "whole") add(p.scale === "macro" ? 3 : -2, t("works as a whole structure"));
    if (quiz.scope === "talk") add(p.family === "dialogue" ? 5 : -3, t("made for conversations"));
    if (quiz.scope === "part") add(p.scale !== "macro" ? 3 : -2, t("a building block you can drop into a scene"));
    if (quiz.players === "one") add(!a.players || a.players === "one" ? 1 : -4, "");
    if (quiz.players === "two") add(a.players === "two" || a.players === "many" || p.family === "multiplayer" ? 6 : (p.twoPlayerNotes ? 1 : -1), t("built for more than one player"));
    if (quiz.budget === "small") add({ low: 3, medium: 1, high: -2, "very-high": -4 }[cost], cost === "low" ? t("cheap to write") : "");
    if (quiz.budget === "medium") add({ low: 2, medium: 2, high: 0, "very-high": -2 }[cost], cost !== "high" && cost !== "very-high" ? t("fits a medium budget") : "");
    if (quiz.budget === "large") add({ low: 0, medium: 1, high: 2, "very-high": 2 }[cost], cost === "high" || cost === "very-high" ? t("rewards a large budget") : "");
    if (quiz.replay === "yes") add((a.branching === "high" || a.branching === "medium" ? 2 : 0) + (["reset-loop", "growth-cycles"].includes(a.cycles) ? 1 : 0), t("gives replays something new"));
    if (quiz.replay === "no") add(a.branching === "none" || a.branching === "low" ? 2 : 0, t("satisfying in one reading"));
    if (quiz.trunk && a.trunk) add(a.trunk === quiz.trunk ? 2 : 0, t("matches how much storyline is shared"));
    if (quiz.decider === "player") add(["player-link", "player-pick-gated"].includes(a.selector) ? 2 : 0, t("the reader picks"));
    if (quiz.decider === "system") add(["salience", "weighted-random", "random", "drama-manager", "pathfinding", "simulation"].includes(a.selector) ? 4 : 0, t("the game picks fitting scenes"));
    if (quiz.decider === "explore") add((a.selector === "query" ? 3 : 0) + (a.reversibility === "free" ? 2 : 0) + (p.family === "networks-and-open" ? 1 : 0), t("free exploration"));
    if (quiz.time === "yes") add((["reset-loop", "growth-cycles", "cycles", "closure-cycle"].includes(a.cycles) ? 3 : 0) + (p.family === "loops-and-cycles" ? 2 : 0), t("time repeats"));
    if (quiz.time === "no") add(a.cycles === "acyclic" || !a.cycles ? 1 : -1, "");
    if (quiz.about) add((a.plotType === quiz.about ? 2 : 0) + (quiz.about === "epistemic" && p.family === "investigation" ? 2 : 0), { epistemic: t("good for mysteries"), dramatic: t("good for relationships"), epic: t("good for journeys") }[quiz.about]);
    return { p, s, why: why.filter(Boolean) };
  }
  function viewChoose() {
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Which shapes fit my story?")}</h1><p>${t("Describe the story you want to write, and see which shapes suit it. The guide suggests patterns that fit, and says why each one fits.")}</p></div>
      <div class="section-gap">
        <form class="quiz" id="quiz">${QUIZ.map(q => `<div class="q"><fieldset><legend>${t(q.q)}</legend><div class="opts">${q.opts.map(([v, l]) => `<label><input type="radio" name="${q.id}" value="${v}" ${quiz[q.id] === v ? "checked" : ""}> ${t(l)}</label>`).join("")}<label><input type="radio" name="${q.id}" value="" ${!quiz[q.id] ? "checked" : ""}> ${t("Not sure")}</label></div></fieldset></div>`).join("")}</form>
        <section class="block"><h2>${t("Suggestions")}</h2><div id="results"></div></section>
      </div>`;
    $("#quiz").addEventListener("submit", e => e.preventDefault());
    $("#quiz").addEventListener("change", e => { quiz[e.target.name] = e.target.value; showResults(); });
    showResults();
  }
  function showResults() {
    const answered = Object.values(quiz).filter(Boolean).length;
    if (!answered) { $("#results").innerHTML = `<p class="muted">${t("Answer a question to see suggestions.")}</p>`; return; }
    const ranked = S.db.patterns.map(scorePattern).sort((a, b) => b.s - a.s || ({ low: 0, medium: 1, high: 2, "very-high": 3 }[a.p.cost && a.p.cost.level] - { low: 0, medium: 1, high: 2, "very-high": 3 }[b.p.cost && b.p.cost.level])).slice(0, 12);
    $("#results").innerHTML = `<div class="grid">${ranked.map(r => `<a class="card" href="#/pattern/${esc(r.p.id)}">${diagramSvg(r.p.diagram, patName(r.p))}<h3>${esc(patName(r.p))}</h3><div><p class="sum">${esc(patPlain(r.p))}</p>${r.why.length ? `<p class="why">${t("Why:")} ${esc(r.why.join(" · "))}</p>` : ""}<div class="meta">${r.p.cost ? badge("cost-" + r.p.cost.level, costLabel(r.p.cost.level)) : ""}${badge(r.p.confidence, confLabel(r.p.confidence))}</div></div></a>`).join("")}</div>`;
  }

  /* ---------- Works ---------- */
  function viewWorks(id) {
    if (id) {
      const w = S.works.find(x => x.id === id);
      if (!w) { location.hash = "#/works"; return; }
      $("#view").innerHTML = `
        <div class="page-head"><h1>${esc(w.title)}</h1><p>${esc([w.creator, w.year, w.origin, w.medium].filter(Boolean).join(" · "))}</p><p><a href="#/works">← ${t("Real works")}</a></p></div>
        <div class="section-gap" style="max-width:1100px">
          <div class="figure">${diagramSvg(w.diagram, w.title)}<p class="cap">${esc(tc("works", w.id, "caption", w.diagram && w.diagram.caption))}</p>${describe(w.diagram, null, tc("works", w.id, "caption", ""))}</div>
          <div class="prose"><p>${linkTerms(tc("works", w.id, "plain", w.plain))}</p><p><b>${t("Lesson:")}</b> ${esc(tc("works", w.id, "lesson", w.lesson))}</p></div>
          ${(w.lessons || []).length ? `<section class="block"><h2>${t("What to learn from it")}</h2><ul class="prose" style="padding-left:24px">${tc("works", w.id, "lessons", w.lessons).map(l => `<li>${linkTerms(l)}</li>`).join("")}</ul></section>` : ""}
          ${mapIdeas("works", w.id) ? `<section class="block"><h2>${t("On Oslo's field map")}</h2>${mapIdeas("works", w.id)}</section>` : ""}
          <section class="block"><h2>${t("Shapes it combines")}</h2><div class="grid">${(w.shapes || []).map(s => { const p = pById(s.pattern); return p ? `<a class="card" href="#/pattern/${esc(p.id)}">${diagramSvg(p.diagram, patName(p))}<h3>${esc(patName(p))}</h3><p class="sum">${esc(tc("works", w.id, "role:" + s.pattern, s.role))}</p></a>` : ""; }).join("")}</div></section>
          <section class="block"><h2>${t("Sources")}</h2><ul>${(w.sources || []).map(s => `<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join("")}</ul><p>${badge(w.confidence, confLabel(w.confidence))}</p></section>
        </div>`;
      return;
    }
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("How real works combine shapes")}</h1><p>${t("Games, interactive fiction, books and storytelling traditions, broken down into the shapes they combine. Each one shows how a real work mixes several shapes, and what a new author can learn from it.")}</p></div>
      <div class="section-gap"><div class="panel-grid">${S.works.map(w => `<article class="panel"><h3><a href="#/works/${esc(w.id)}">${esc(w.title)}</a></h3><p class="muted meta-line">${esc([w.origin, w.year, w.medium].filter(Boolean).join(" · "))}</p><div class="figure"><a href="#/works/${esc(w.id)}" aria-label="${esc(w.title)}">${diagramSvg(w.diagram, w.title)}</a></div><p>${esc(tc("works", w.id, "plain", w.plain))}</p>${w.lesson ? `<p class="work-lesson"><b>${t("Lesson:")}</b> ${esc(tc("works", w.id, "lesson", w.lesson))}</p>` : ""}<div class="pills">${(w.shapes || []).map(s => pById(s.pattern) ? pill("#/pattern/" + s.pattern, patName(pById(s.pattern))) : "").join("")}</div></article>`).join("")}</div></div>`;
  }

  /* ---------- Build it ---------- */
  function viewBuild(rid) {
    const R = S.recipes;
    if (!R) { $("#view").innerHTML = `<p class="empty">${t("This page is being written.")}</p>`; return; }
    let tool = store.get("tool") || R.tools[0].id;
    if (!R.tools.some(x => x.id === tool)) tool = R.tools[0].id;
    const statusText = s => ({ tested: t("Tested"), "checked-against-docs": t("Checked against docs"), workaround: t("Workaround") }[s] || s);
    const users = id => Object.entries(R.patternRecipes || {}).filter(([, v]) => v.includes(id)).map(([k]) => k);
    function draw() {
      const tl = R.tools.find(x => x.id === tool);
      $("#recipes").innerHTML = R.recipes.map(r => {
        const code = (r.code || {})[tool];
        const st = (r.status || {})[tool];
        const used = users(r.id), SHOW = 12;
        return `<article class="panel" id="recipe-${esc(r.id)}"><h3>${esc(tc("recipes", r.id, "name", r.name))}</h3><p>${linkTerms(tc("recipes", r.id, "what", r.what))}</p>
          <div class="code-head"><span class="label">${(tl.docs || []).length ? `<a href="${esc(tl.docs[0].url)}" target="_blank" rel="noopener" title="${esc(t("Documentation"))}">${esc(tl.name)}</a>` : esc(tl.name)}</span>${st ? badge(st, statusText(st)) : ""}${code ? `<button class="btn small ghost" data-copy="${esc(r.id)}">${t("Copy code")}</button>` : ""}</div>
          ${code ? `<pre class="code" tabindex="0"><code>${esc(code)}</code></pre>` : `<p class="muted">${t("No recipe for this tool.")}</p>`}
          ${r.notes && r.notes[tool] ? `<p class="muted">${esc(tc("recipes", r.id, "note:" + tool, r.notes[tool]))}</p>` : ""}
          ${used.length ? `<div><span class="label">${t("Used to build {n} patterns", { n: used.length })}</span><div class="pills" style="margin-top:6px">${used.map((u, i) => pById(u) ? `<a class="pill" href="#/pattern/${esc(u)}"${i >= SHOW ? " hidden" : ""}>${esc(patName(pById(u)))}</a>` : "").join("")}</div>${used.length > SHOW ? `<button class="btn small ghost show-all" data-more="${esc(r.id)}" style="margin-top:8px">${t("Show all {n}", { n: used.length })}</button>` : ""}</div>` : ""}</article>`;
      }).join("");
      $$("#tooltabs button").forEach(b => b.setAttribute("aria-selected", b.dataset.tool === tool));
      const docs = tl.docs || [];
      $("#toolnote").innerHTML = `<strong>${esc(tl.name)}</strong>: ${esc(tc("tools", tl.id, "note", tl.note))}<span class="tool-links"><a href="${esc(tl.url)}" target="_blank" rel="noopener">${t("Website")}</a>${docs.map(d => `<a href="${esc(d.url)}" target="_blank" rel="noopener">${esc(t(d.label))}</a>`).join("")}</span>`;
    }
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Build these shapes in free tools")}</h1><p>${t("A pattern is a shape: how a story is arranged. A recipe is a technique: one small mechanism you write in a tool, such as offering a choice, returning to a hub or checking a flag. Most patterns combine two to four recipes, and these {r} recipes build most of the {p} patterns directly. A few patterns, such as drama managers, simulations and true two-device multiplayer, need programming or a game engine; for those, the recipes give the closest version these tools allow, and the pattern's card says what is missing. Each recipe lists the patterns it helps build, and each pattern card lists its recipes.", { r: R.recipes.length, p: S.db.patterns.length })}</p><p>${t("Badges say whether a recipe was run in the real tool or checked against its documentation.")}</p></div>
      <div class="section-gap">
        <details class="tool-list"><summary>${t("The tools, with links to their documentation")}</summary>
          <table><thead><tr><th>${t("Tool")}</th><th>${t("What it is")}</th><th>${t("Links")}</th></tr></thead><tbody>${R.tools.map(x => `<tr><td><strong>${esc(x.name)}</strong></td><td>${esc(tc("tools", x.id, "note", x.note))}</td><td><a href="${esc(x.url)}" target="_blank" rel="noopener">${t("Website")}</a>${(x.docs || []).map(d => `<br><a href="${esc(d.url)}" target="_blank" rel="noopener">${esc(t(d.label))}</a>`).join("")}</td></tr>`).join("")}</tbody></table></details>
        <div role="tablist" class="tabs" id="tooltabs" aria-label="${esc(t("Tool"))}">${R.tools.map(x => `<button role="tab" data-tool="${esc(x.id)}">${esc(x.name)}</button>`).join("")}</div>
        <p id="toolnote" class="muted"></p>
        <div class="panel-grid" id="recipes"></div>
      </div>`;
    $("#tooltabs").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; tool = b.dataset.tool; store.set("tool", tool); draw(); });
    $("#recipes").addEventListener("click", e => {
      const more = e.target.closest("[data-more]");
      if (more) {
        const pills = $$(".pill", more.parentElement);
        const open = more.dataset.open !== "1";
        pills.forEach((p, i) => { if (i >= 12) p.hidden = !open; });
        more.dataset.open = open ? "1" : "";
        more.textContent = open ? t("Show fewer") : t("Show all {n}", { n: pills.length });
      }
    });
    $("#recipes").addEventListener("click", e => { const b = e.target.closest("[data-copy]"); if (!b) return; const r = R.recipes.find(x => x.id === b.dataset.copy); copyText(r.code[tool], b); });
    draw();
    if (rid) { const el = $("#recipe-" + CSS.escape(rid)); if (el) { el.scrollIntoView({ block: "start" }); el.style.borderColor = "var(--ink)"; } }
  }

  /* ---------- Traditions ---------- */
  function viewTraditions(id) {
    const T = S.traditions;
    if (!T) { $("#view").innerHTML = `<div class="page-head"><h1>${t("Story traditions from around the world")}</h1><p>${t("This page is being researched.")}</p></div>`; return; }
    const item = x => `<article class="panel" id="trad-${esc(x.id)}"><h3>${esc(x.name)}${x.original ? ` <span lang="${esc(x.originalLang || "")}" class="muted" style="font-weight:400">${esc(x.original)}</span>` : ""}</h3><p class="muted meta-line">${esc([x.region, x.era].filter(Boolean).join(" · "))}</p>
      ${x.diagram ? `<div class="figure">${diagramSvg(x.diagram, x.name)}<p class="cap">${esc(tc("traditions", x.id, "caption", x.diagram.caption || ""))}</p></div>` : ""}
      <p>${linkTerms(tc("traditions", x.id, "plain", x.plain))}</p>
      ${x.borrow ? `<p><b>${t("What you can borrow:")}</b> ${esc(tc("traditions", x.id, "borrow", x.borrow))}</p>` : ""}
      ${x.cautions ? `<p class="muted"><b>${t("Care:")}</b> ${esc(tc("traditions", x.id, "cautions", x.cautions))}</p>` : ""}
      ${mapIdeas("traditions", x.id) ? `<p class="muted">${t("On Oslo's field map:")}</p>${mapIdeas("traditions", x.id)}` : ""}
      ${(x.closest || []).length ? `<div class="pills">${x.closest.map(c => pById(c) ? pill("#/pattern/" + c, patName(pById(c))) : "").join("")}</div>` : ""}
      <p>${badge(x.confidence || "sourced", confLabel(x.confidence || "sourced"))} ${x.review ? badge("unverified", t("Community review advised")) : ""} ${(x.sources || []).map(s => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(" · ")}</p></article>`;
    const scene = x => `<article class="panel" id="scene-${esc(x.id)}"><h3>${esc(x.language)}</h3>${x.region ? `<p class="muted meta-line">${esc(x.region)}</p>` : ""}<p>${linkTerms(tc("scenes", x.id, "plain", x.plain))}</p>
      ${(x.platforms || []).length ? `<p><b>${t("Tools and platforms:")}</b> ${esc(x.platforms.join(", "))}</p>` : ""}
      ${(x.communities || []).length ? `<p><b>${t("Communities:")}</b> ${esc(x.communities.join(", "))}</p>` : ""}
      ${(x.works || []).length ? `<ul>${x.works.map(w => `<li><b>${esc(w.title)}</b>${w.note ? " — " + esc(tc("scenes", x.id, "work:" + w.title, w.note)) : ""}</li>`).join("")}</ul>` : ""}
      ${(x.terms || []).length ? `<div class="table-wrap"><table class="diff"><tbody>${x.terms.map(r => `<tr><td lang="${esc(x.lang || "")}">${esc(r.term)}</td><th>${esc(tc("scenes", x.id, "term:" + r.term, r.meaning))}</th></tr>`).join("")}</tbody></table></div>` : ""}
      <p>${(x.sources || []).map(s => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>`).join(" · ")}</p></article>`;
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Story traditions from around the world")}</h1><p>${esc(tc("traditions", "page", "intro", T.intro))}</p></div>
      <div class="section-gap">
        <h2>${t("Older traditions with nonlinear shapes")}</h2><div class="panel-grid">${(T.items || []).map(item).join("")}</div>
        <h2>${t("Interactive fiction around the world")}</h2><div class="panel-grid">${(T.scenes || []).map(scene).join("")}</div>
      </div>`;
    if (id) { const el = document.getElementById("trad-" + id) || document.getElementById("scene-" + id); if (el) el.scrollIntoView(); }
  }

  /* ---------- Glossary ---------- */
  const GROUPS = [["basics", "The five parts"], ["site", "Using this guide"], ["evidence", "Evidence levels"], ["scale", "Scale"], ["families", "Families"], ["axes", "Classification axes"], ["node-kinds", "Diagram points"], ["edge-kinds", "Diagram arrows"], ["craft", "Craft terms"], ["systems", "Systems and research"], ["tools-and-genres", "Tools, forms and genres"]];
  function viewGlossary(id) {
    let mode = store.get("glossary-mode") || "az";
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Glossary")}</h1><p>${t("Important terms in interactive fiction, explained in plain words. Shaded words on pattern cards link here.")}</p>
        <div class="row"><input type="search" id="gq" placeholder="${esc(t("Search the glossary"))}" aria-label="${esc(t("Search the glossary"))}">
        <div class="tabs" role="tablist" id="gmode" aria-label="${esc(t("Order"))}"><button role="tab" data-mode="az">${t("A to Z")}</button><button role="tab" data-mode="topic">${t("By topic")}</button></div></div>
        <nav class="letters" id="letters" aria-label="${esc(t("Jump to letter"))}"></nav></div>
      <div id="gl"></div>`;
    const termOf = x => tc("glossary", x.id, "term", x.term);
    const collator = new Intl.Collator(S.lang === "zh-Hans" ? "zh-Hans-u-co-pinyin" : S.lang, { sensitivity: "base" });
    const latin = /^[A-Za-zÀ-ÿ]/;
    const article = x => `<article id="g-${esc(x.id)}"><h3>${esc(termOf(x))}</h3><div class="body"><p><b>${esc(tc("glossary", x.id, "short", x.short))}</b></p><p>${esc(tc("glossary", x.id, "long", x.long))}</p>
          ${(x.seePatterns || []).length ? `<div class="pills">${x.seePatterns.map(p => pById(p) ? pill("#/pattern/" + p, patName(pById(p))) : "").join("")}</div>` : ""}
          ${(x.seeTerms || []).length ? `<p class="muted">${t("See also:")} ${x.seeTerms.map(s => gById(s) ? `<a href="#/glossary/${esc(s)}">${esc(termOf(gById(s)))}</a>` : "").join(", ")}</p>` : ""}
          ${mapIdeas("glossary", x.id) ? `<p class="muted">${t("On Oslo's field map:")}</p>${mapIdeas("glossary", x.id)}` : ""}</div></article>`;
    // Search ranks results: exact name, then names starting with the query, then names containing it,
    // then other names for the term, then the short and long definitions.
    const rank = (x, q) => {
      const names = [termOf(x), x.term].map(s => s.toLowerCase());
      const other = (x.match || []).map(s => s.toLowerCase());
      if (names.some(n => n === q) || other.some(n => n === q)) return 0;
      if (names.some(n => n.startsWith(q))) return 1;
      if (names.some(n => n.split(/[\s(),/-]+/).some(w => w.startsWith(q)))) return 2;
      if (names.some(n => n.includes(q))) return 3;
      if (other.some(n => n.includes(q))) return 4;
      if ((tc("glossary", x.id, "short", x.short) + " " + x.short).toLowerCase().includes(q)) return 5;
      if ((tc("glossary", x.id, "long", x.long) + " " + x.long).toLowerCase().includes(q)) return 6;
      return -1;
    };
    const draw = q => {
      q = (q || "").trim().toLowerCase();
      const hit = x => !q || rank(x, q) >= 0;
      $$("#gmode button").forEach(b => b.setAttribute("aria-selected", b.dataset.mode === mode));
      let html = "", letters = [];
      if (q) {
        const items = S.glossary.map(x => ({ x, r: rank(x, q) })).filter(o => o.r >= 0)
          .sort((a, b) => a.r - b.r || termOf(a.x).length - termOf(b.x).length || collator.compare(termOf(a.x), termOf(b.x)))
          .map(o => o.x);
        html = items.length ? `<section class="section-gap"><p class="muted">${t("{n} results", { n: items.length })}</p><div class="gloss">${items.map(article).join("")}</div></section>` : "";
      } else if (mode === "topic") {
        html = GROUPS.map(([g, title]) => {
          const items = S.glossary.filter(x => x.group === g && hit(x));
          return items.length ? `<section class="section-gap"><h2>${t(title)}</h2><div class="gloss">${items.map(article).join("")}</div></section>` : "";
        }).join("");
      } else {
        const items = S.glossary.filter(hit).sort((a, b) => collator.compare(termOf(a), termOf(b)));
        const useLetters = items.length && items.every(x => latin.test(termOf(x)) || /^[0-9]/.test(termOf(x)));
        if (useLetters) {
          const groups = {};
          items.forEach(x => { const L = termOf(x).normalize("NFD")[0].toUpperCase(); (groups[L] = groups[L] || []).push(x); });
          letters = Object.keys(groups);
          html = letters.map(L => `<section class="section-gap" id="letter-${esc(L)}"><h2>${esc(L)}</h2><div class="gloss">${groups[L].map(article).join("")}</div></section>`).join("");
        } else {
          html = `<section class="section-gap"><div class="gloss">${items.map(article).join("")}</div></section>`;
        }
      }
      $("#letters").innerHTML = letters.map(L => `<a href="#/glossary" data-letter="${esc(L)}">${esc(L)}</a>`).join("");
      $("#letters").hidden = !letters.length;
      $("#gl").innerHTML = html || `<p class="empty">${t("No term matches.")}</p>`;
    };
    draw("");
    $("#gq").addEventListener("input", e => draw(e.target.value));
    $("#gmode").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; mode = b.dataset.mode; store.set("glossary-mode", mode); draw($("#gq").value); });
    $("#letters").addEventListener("click", e => { const a = e.target.closest("[data-letter]"); if (!a) return; e.preventDefault(); const el = document.getElementById("letter-" + a.dataset.letter); if (el) el.scrollIntoView({ block: "start" }); });
    if (id) { const el = document.getElementById("g-" + id); if (el) { el.scrollIntoView({ block: "start" }); el.style.background = "var(--aurora-soft)"; } }
  }

  /* ---------- Reading list ---------- */
  /* ---------- Reading list: a map of the field ----------
     Rows are areas of the field, the horizontal axis is the year, each dot is a source (colour = kind, size =
     prominence). Every filter changes both the map and the list. */
  const KIND_COLOR = { book: "var(--k-book)", paper: "var(--k-paper)", talk: "var(--k-talk)", podcast: "var(--k-podcast)", essay: "var(--k-essay)", article: "var(--k-article)", docs: "var(--k-docs)", wiki: "var(--k-wiki)", archive: "var(--k-archive)", community: "var(--k-community)", tool: "var(--k-tool)", work: "var(--k-work)" };
  const REGION_NAMES = { global: "Global", "north-america": "North America", europe: "Europe", "east-asia": "East Asia", "south-asia": "South Asia", "southeast-asia": "Southeast Asia", "middle-east-north-africa": "Middle East and North Africa", "sub-saharan-africa": "Sub-Saharan Africa", "latin-america": "Latin America", oceania: "Oceania" };
  const readState = { off: new Set(), areas: new Set(), access: "", level: "", prominence: "", language: "", region: "", depth: "", q: "", selected: "" };
  function viewReading(openId) {
    const R = (S.reading && S.reading.sources) || [];
    const T = S.readingTax;
    if (!T || !Array.isArray(R)) { $("#view").innerHTML = `<p class="empty">${t("This page is being written.")}</p>`; return; }
    try { const saved = JSON.parse(store.get("reading-off") || "[]"); saved.forEach(k => readState.off.add(k)); } catch (e) { /* ignore */ }
    const name = (list, id) => (list.find(x => x.id === id) || { name: id }).name;
    const kindOf = id => T.kinds.find(k => k.id === id) || { name: id, subkinds: [] };
    const used = id => S.db.patterns.filter(p => (p.namedBy || []).some(n => n.source === id)).length;
    const langs = [...new Set(R.map(r => r.language).filter(Boolean))].sort();
    const langName = c => { try { return new Intl.DisplayNames([S.lang === "zh-Hans" ? "zh" : S.lang], { type: "language" }).of(c); } catch (e) { return c; } };
    const opts = (list, label) => `<option value="">${esc(label)}</option>` + list.map(x => `<option value="${esc(x.id || x)}">${esc(x.name || x)}</option>`).join("");
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Reading list")}</h1>
        <p>${t("A map of the field: books, papers, talks, essays, documentation, archives and communities about nonlinear interactive storytelling. Each dot is a source, placed by area and year; its colour shows the kind of source, and bigger dots with a dark ring are landmarks of the field. Point at a dot to see what it is; click it to read more, or click an area to list its sources.")}</p>
        <p><a href="#/map">${t("For the ideas behind these sources and how they connect, see the Field map.")}</a></p>
        <div class="stats" id="rstats"></div></div>
      <section class="block" style="border:0">
        <div class="row"><input type="search" id="rq" placeholder="${esc(t("Search titles, authors, topics"))}" aria-label="${esc(t("Search the reading list"))}">
          <select id="racc">${opts(T.access, t("Any access"))}</select>
          <select id="rlev">${opts(T.levels, t("Any level"))}</select>
          <select id="rpro">${opts(T.prominence, t("Any prominence"))}</select>
          <select id="rlang">${opts(langs.map(c => ({ id: c, name: langName(c) })), t("Any language"))}</select>
          <select id="rreg">${opts(T.regions.map(g => ({ id: g, name: t(REGION_NAMES[g] || g) })), t("Any region"))}</select>
          <select id="rdepth">${opts([{ id: "read", name: t("Read closely by Oslo") }, { id: "surveyed", name: t("Surveyed by Oslo") }], t("Read or not"))}</select></div>
        <div class="kind-legend" id="rkinds" role="group" aria-label="${esc(t("Kinds of source"))}"></div>
        <details class="kind-detail"><summary>${t("Choose exactly which kinds to show")}</summary><div id="rsubkinds" class="subkinds"></div></details>
        <div class="row presets"><span class="muted">${t("Quick choices:")}</span>
          <button class="chip" data-preset="no-wiki">${t("Hide wikis")}</button><button class="chip" data-preset="no-video">${t("Hide videos and podcasts")}</button>
          <button class="chip" data-preset="no-blog">${t("Hide blog posts")}</button><button class="chip" data-preset="scholarly">${t("Only books and papers")}</button>
          <button class="chip" data-preset="all">${t("Show everything")}</button></div>
      </section>
      <div class="fieldmap-wrap" id="fmwrap"><div id="fieldmap"></div><div class="fm-tip" id="fmtip" hidden></div></div>
      <div id="rdetail"></div>
      <section class="block"><h2 id="rlisth"></h2><div id="rlist" class="gloss"></div></section>`;
    const subKey = (k, s) => k + "/" + s;
    function shown(r) {
      if (readState.off.has(r.kind) || readState.off.has(subKey(r.kind, r.subkind))) return false;
      if (readState.areas.size && !r.areas.some(a => readState.areas.has(a))) return false;
      if (readState.access && r.access !== readState.access) return false;
      if (readState.level && r.level !== readState.level) return false;
      if (readState.prominence && r.prominence !== readState.prominence) return false;
      if (readState.language && r.language !== readState.language) return false;
      if (readState.region && !(r.regions || []).includes(readState.region)) return false;
      if (readState.depth && r.depth !== readState.depth) return false;
      if (readState.q) {
        const hay = [r.title, ...(r.authors || []), r.about, ...r.areas.map(a => name(T.areas, a))].join(" ").toLowerCase();
        if (!readState.q.split(/\s+/).every(w => hay.includes(w))) return false;
      }
      return true;
    }
    function drawKinds() {
      const count = k => R.filter(r => r.kind === k).length;
      $("#rkinds").innerHTML = T.kinds.filter(k => count(k.id)).map(k => `<button class="kind-chip" data-kind="${esc(k.id)}" aria-pressed="${!readState.off.has(k.id)}"><span class="dot" style="background:${KIND_COLOR[k.id]}"></span>${esc(t(k.name))}<span class="n">${count(k.id)}</span></button>`).join("");
      $("#rsubkinds").innerHTML = T.kinds.filter(k => count(k.id)).map(k => `<fieldset><legend>${esc(t(k.name))}</legend>${k.subkinds.filter(sk => R.some(r => r.kind === k.id && r.subkind === sk.id)).map(sk => `<label><input type="checkbox" data-sub="${esc(subKey(k.id, sk.id))}" ${readState.off.has(k.id) || readState.off.has(subKey(k.id, sk.id)) ? "" : "checked"}> ${esc(t(sk.name))} <span class="muted">${R.filter(r => r.kind === k.id && r.subkind === sk.id).length}</span></label>`).join("")}</fieldset>`).join("");
    }
    function drawMap(rows) {
      const host = $("#fieldmap");
      const width = Math.max(900, host.clientWidth || 900);
      const left = 250, right = 16, top = 40, laneH = 11, pad = 9, maxLanes = 5;
      const years = rows.map(r => r.year).filter(Boolean);
      const y0 = 1980, y1 = Math.max(new Date().getFullYear(), ...years);
      const early = rows.some(r => r.year && r.year < y0);
      const earlyW = early ? 64 : 0, undW = 170, gap = 14;
      const plotX0 = left + earlyW + (early ? gap : 0), plotX1 = width - right - undW - gap;
      const zones = {
        early: [left + 6, left + earlyW - 6],
        plot: [plotX0, plotX1],
        und: [width - right - undW + 6, width - right - 6]
      };
      const xOfYear = yr => plotX0 + ((yr - y0) / Math.max(1, y1 - y0)) * (plotX1 - plotX0);
      const rad = r => ({ landmark: 5.6, key: 3.9, useful: 2.8 }[r.prominence] || 2.8);
      const order = { landmark: 0, key: 1, useful: 2 };
      let y = top;
      const bands = [], dots = [];
      T.areas.forEach((a, ai) => {
        // landmarks first so they get the best spots
        const inRow = rows.filter(r => r.areas[0] === a.id).sort((p, q) => order[p.prominence] - order[q.prominence] || (p.year || 9999) - (q.year || 9999));
        const placed = [];
        let lanesUsed = 1;
        inRow.forEach(r => {
          const rr = rad(r);
          const zone = !r.year ? zones.und : r.year < y0 ? zones.early : zones.plot;
          const want = !r.year ? zone[0] + rr : r.year < y0 ? (zone[0] + zone[1]) / 2 : xOfYear(r.year);
          let spot = null;
          for (let k = 0; k < 400 && !spot; k++) {
            const step = 2 * rr + 1.2, off = !r.year ? k * step : (k % 2 ? 1 : -1) * Math.ceil(k / 2) * step;
            const x = Math.min(zone[1] - rr, Math.max(zone[0] + rr, want + off));
            for (let lane = 0; lane < maxLanes; lane++) {
              const ly = lane * laneH;
              if (placed.every(p => Math.hypot(p.x - x, p.ly - ly) >= p.rr + rr + 1.2)) { spot = { x, ly, lane }; break; }
            }
          }
          if (!spot) spot = { x: want, ly: 0, lane: 0 };
          lanesUsed = Math.max(lanesUsed, spot.lane + 1);
          const d = { r, x: spot.x, ly: spot.ly, rr, ai };
          placed.push(d); dots.push(d);
        });
        const h = Math.max(30, pad * 2 + lanesUsed * laneH);
        bands.push({ a, y, h, n: inRow.length });
        dots.filter(d => d.ai === ai).forEach(d => { d.y = y + pad + laneH / 2 + d.ly; });
        y += h;
      });
      const H = y + 8;
      const ticks = [];
      for (let yr = Math.ceil(y0 / 5) * 5; yr <= y1; yr += 5) ticks.push(yr);
      const sel = readState.selected;
      const axisText = (x, txt, anchor = "middle") => `<text x="${x}" y="${top - 16}" font-size="11" text-anchor="${anchor}" fill="var(--muted)" font-family="var(--mono)">${esc(txt)}</text>`;
      host.innerHTML = `<svg class="fieldmap" viewBox="0 0 ${width} ${H}" width="${width}" height="${H}" role="img" aria-label="${esc(t("Map of the field: sources by area and year"))}">
        ${bands.map((b, i) => `<rect x="0" y="${b.y}" width="${width}" height="${b.h}" fill="${i % 2 ? "var(--bg)" : "var(--paper)"}"/>
          <text class="fm-area${readState.areas.has(b.a.id) ? " on" : ""}" data-area="${esc(b.a.id)}" x="12" y="${b.y + b.h / 2 + 5}" font-size="13" fill="var(--ink)">${esc(t(b.a.name))} <tspan fill="var(--muted)" font-weight="400">${b.n}</tspan></text>`).join("")}
        ${ticks.map(yr => `<line x1="${xOfYear(yr)}" x2="${xOfYear(yr)}" y1="${top - 8}" y2="${H - 8}" stroke="var(--line)" stroke-width="1"/>${axisText(xOfYear(yr), yr)}`).join("")}
        ${early ? `${axisText(left + earlyW / 2, t("earlier"))}<line x1="${left + earlyW + gap / 2}" x2="${left + earlyW + gap / 2}" y1="${top - 8}" y2="${H - 8}" stroke="var(--line-strong)" stroke-dasharray="3 3"/>` : ""}
        <line x1="${zones.und[0] - gap / 2 - 6}" x2="${zones.und[0] - gap / 2 - 6}" y1="${top - 8}" y2="${H - 8}" stroke="var(--line-strong)" stroke-dasharray="3 3"/>
        ${axisText((zones.und[0] + zones.und[1]) / 2, t("ongoing or undated"))}
        ${dots.map(d => `<circle class="fm-dot${d.r.id === sel ? " sel" : ""}" data-id="${esc(d.r.id)}" cx="${d.x.toFixed(1)}" cy="${d.y.toFixed(1)}" r="${d.rr}" fill="${KIND_COLOR[d.r.kind] || "var(--fg)"}" ${d.r.prominence === "landmark" ? 'stroke="var(--ink)" stroke-width="1.2"' : 'stroke="var(--bg)" stroke-width=".6"'} tabindex="0" role="button" aria-label="${esc(d.r.title)}"/>`).join("")}
      </svg>`;
    }
    function itemHtml(r) {
      const k = kindOf(r.kind), sk = (k.subkinds || []).find(s => s.id === r.subkind);
      const n = used(r.id);
      return `<article id="src-${esc(r.id)}"><div><h3 style="font-size:20px"><a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)}</a></h3><p class="muted">${esc((r.authors || []).join(", "))}${r.year ? ", " + esc(r.year) : ""}</p></div>
        <div class="body">${r.about ? `<p>${esc(r.about)}</p>` : ""}
        <div class="row"><span class="badge" style="color:${KIND_COLOR[r.kind]}">${esc(t(sk ? sk.name : k.name))}</span>${badge(r.access || "", t(name(T.access, r.access)))}${badge("cost-" + ({ landmark: "very-high", key: "medium", useful: "low" }[r.prominence]), t(name(T.prominence, r.prominence)))}<span class="label">${esc(t(name(T.levels, r.level)))}</span>${r.language && r.language !== "en" ? `<span class="label">${esc(langName(r.language))}</span>` : ""}${n ? `<span class="label">${t("cited by {n} patterns", { n })}</span>` : ""}${r.depth === "read" ? `<span class="label read-mark">${t("Read closely by Oslo")}</span>` : r.depth === "surveyed" ? `<span class="label read-mark">${t("Surveyed by Oslo")}</span>` : ""}${r.archived ? `<a href="${esc(r.archived)}" target="_blank" rel="noopener">${t("Archived copy")}</a>` : ""}</div>
        <div class="pills">${r.areas.map(a => `<button class="pill" data-area="${esc(a)}">${esc(t(name(T.areas, a)))}</button>`).join("")}</div>
        ${mapIdeas("sources", r.id) ? `<p class="muted">${t("Ideas from this source on Oslo's field map:")}</p>${mapIdeas("sources", r.id)}` : ""}</div></article>`;
    }
    function draw() {
      const rows = R.filter(shown);
      $("#rstats").innerHTML = `<span><b>${rows.length}</b> ${t("of {n} sources shown", { n: R.length })}</span><span><b>${rows.filter(r => r.prominence === "landmark").length}</b> ${t("landmarks")}</span><span><b>${rows.filter(r => r.depth === "read").length}</b> ${t("read closely by Oslo")}</span><span><b>${rows.filter(r => r.access === "free").length}</b> ${t("free to read")}</span><span><b>${new Set(rows.map(r => r.language)).size}</b> ${t("languages")}</span>`;
      drawMap(rows);
      $("#rlisth").textContent = readState.areas.size ? [...readState.areas].map(a => t(name(T.areas, a))).join(", ") : t("All sources");
      const LIMIT = 150;
      $("#rlist").innerHTML = rows.slice(0, LIMIT).map(itemHtml).join("") + (rows.length > LIMIT ? `<p class="muted" style="padding:16px 0">${t("Showing the first {n}. Narrow the filters or click a dot to see the rest.", { n: LIMIT })}</p>` : "");
      if (readState.selected) showDetail(readState.selected, false);
    }
    function showDetail(id, scroll = true) {
      const r = R.find(x => x.id === id); if (!r) return;
      readState.selected = id;
      $("#rdetail").innerHTML = `<section class="block fm-detail"><div class="gloss">${itemHtml(r)}</div></section>`;
      $$(".fm-dot").forEach(d => d.classList.toggle("sel", d.dataset.id === id));
      if (scroll) $("#rdetail").scrollIntoView({ block: "nearest" });
    }
    const tip = $("#fmtip");
    $("#fieldmap").addEventListener("mousemove", e => {
      const d = e.target.closest(".fm-dot");
      if (!d) { tip.hidden = true; return; }
      const r = R.find(x => x.id === d.dataset.id);
      tip.innerHTML = `<b>${esc(r.title)}</b><span>${esc((r.authors || []).join(", "))}${r.year ? " · " + r.year : ""}</span><span class="muted">${esc(t(kindOf(r.kind).name))} · ${esc(t(name(T.prominence, r.prominence)))}</span>`;
      const box = $("#fmwrap").getBoundingClientRect();
      tip.hidden = false;
      tip.style.left = Math.min(e.clientX - box.left + 14, box.width - 300) + "px";
      tip.style.top = (e.clientY - box.top + 14) + "px";
    });
    $("#fieldmap").addEventListener("mouseleave", () => { tip.hidden = true; });
    $("#fieldmap").addEventListener("click", e => {
      const d = e.target.closest(".fm-dot"); if (d) { showDetail(d.dataset.id); return; }
      const a = e.target.closest("[data-area]"); if (a) { toggleArea(a.dataset.area); }
    });
    $("#fieldmap").addEventListener("keydown", e => { const d = e.target.closest(".fm-dot"); if (d && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); showDetail(d.dataset.id); } });
    const toggleArea = id => { readState.areas.has(id) ? readState.areas.delete(id) : readState.areas.add(id); draw(); };
    $("#rlist").addEventListener("click", e => { const a = e.target.closest("[data-area]"); if (a) toggleArea(a.dataset.area); });
    $("#rdetail").addEventListener("click", e => { const a = e.target.closest("[data-area]"); if (a) toggleArea(a.dataset.area); });
    const saveOff = () => store.set("reading-off", JSON.stringify([...readState.off]));
    $("#rkinds").addEventListener("click", e => {
      const b = e.target.closest("[data-kind]"); if (!b) return;
      const k = b.dataset.kind;
      if (readState.off.has(k)) readState.off.delete(k); else readState.off.add(k);
      saveOff(); drawKinds(); draw();
    });
    $("#rsubkinds").addEventListener("change", e => {
      const c = e.target.closest("[data-sub]"); if (!c) return;
      const [k] = c.dataset.sub.split("/");
      if (c.checked) { readState.off.delete(c.dataset.sub); readState.off.delete(k); } else readState.off.add(c.dataset.sub);
      saveOff(); drawKinds(); draw();
    });
    $$(".presets [data-preset]").forEach(b => b.addEventListener("click", () => {
      const p = b.dataset.preset;
      if (p === "all") readState.off.clear();
      if (p === "no-wiki") readState.off.add("wiki");
      if (p === "no-video") { readState.off.add("talk/youtube"); readState.off.add("podcast"); }
      if (p === "no-blog") readState.off.add("essay");
      if (p === "scholarly") { readState.off.clear(); T.kinds.forEach(k => { if (k.id !== "book" && k.id !== "paper") readState.off.add(k.id); }); }
      saveOff(); drawKinds(); draw();
    }));
    const bind = (sel, key) => { const el = $(sel); el.value = readState[key]; el.onchange = e => { readState[key] = e.target.value; draw(); }; };
    bind("#racc", "access"); bind("#rlev", "level"); bind("#rpro", "prominence"); bind("#rlang", "language"); bind("#rreg", "region"); bind("#rdepth", "depth");
    $("#rq").value = readState.q;
    $("#rq").addEventListener("input", e => { readState.q = e.target.value.trim().toLowerCase(); draw(); });
    drawKinds(); draw();
    if (openId && R.some(r => r.id === openId)) showDetail(openId);
    window.addEventListener("resize", () => { if (location.hash.startsWith("#/reading")) drawMap(R.filter(shown)); });
  }

  /* ---------- Field map: the field's ideas and how they connect ---------- */
  // Data: data/fieldmap.json (regions, relations, ideas, links). Oslo adds to it each session; build/oslo_check.py checks it.
  const mapState = { off: new Set(), q: "", since: "", selected: null };
  let mapLayout = null;
  // Each region is a cell in a 3-column grid; inside it, ideas are packed in rows, earliest first.
  // Oslo designs the regions and kinds of connection; the page lays out whatever it finds.
  const MAP_COLORS = ["--violet", "--aurora", "--sky", "--coral", "--sunlit", "--lilac", "--moss", "--k-community", "--k-archive", "--k-tool", "--k-podcast", "--k-book"];
  let mapNorm = null;
  function normMap(raw) {
    if (mapNorm && mapNorm.raw === raw) return mapNorm.M;
    const live = (raw.ideas || []).filter(i => !i.retired);
    const ids = new Set(live.map(i => i.id));
    const regions = (raw.regions || []).filter(r => live.some(i => i.region === r.id))
      .map((r, k) => ({ ...r, color: MAP_COLORS.includes(r.color) ? r.color : MAP_COLORS[k % MAP_COLORS.length], col: k % 3, row: Math.floor(k / 3) }));
    const M = { ...raw, regions, ideas: live, links: (raw.links || []).filter(l => ids.has(l.from) && ids.has(l.to)),
      relations: raw.relations || [], changes: raw.changes || [],
      retired: Object.fromEntries((raw.ideas || []).filter(i => i.retired).map(i => [i.id, i.replacedBy || null])) };
    mapNorm = { raw, M };
    return M;
  }
  function layoutMap(M, W) {
    const cols = W < 760 ? 1 : 3, gap = 12, pad = 14, head = 42, rowGap = 10, colGap = 10, line = 17;
    const cw = (W - gap * (cols + 1)) / cols;
    const ctx = document.createElement("canvas").getContext("2d");
    ctx.font = "600 14px " + getComputedStyle(document.body).fontFamily;
    const maxText = cw - pad * 2 - 34;
    const wrap = txt => {
      if (ctx.measureText(txt).width <= maxText) return [txt];
      const words = txt.split(" "), lines = [""];
      words.forEach(w => { const tryL = lines[lines.length - 1] ? lines[lines.length - 1] + " " + w : w; if (ctx.measureText(tryL).width <= maxText || !lines[lines.length - 1]) lines[lines.length - 1] = tryL; else lines.push(w); });
      return lines;
    };
    const place = (r, k) => cols === 1 ? { col: 0, row: k } : { col: r.col, row: r.row };
    const cells = M.regions.map((r, k) => {
      const ideas = M.ideas.map((i, k) => ({ i, k })).filter(x => x.i.region === r.id).sort((a, b) => (a.i.year || 9999) - (b.i.year || 9999) || a.k - b.k).map(x => x.i);
      const nodes = ideas.map(i => { const lines = wrap(i.label); return { i, reg: r, lines, w: Math.ceil(Math.max(...lines.map(l => ctx.measureText(l).width))) + 34, h: 12 + lines.length * line }; });
      const rows = [];
      nodes.forEach(n => { const row = rows[rows.length - 1]; if (row && row.w + colGap + n.w <= cw - pad * 2) { row.items.push(n); row.w += colGap + n.w; row.h = Math.max(row.h, n.h); } else rows.push({ items: [n], w: n.w, h: n.h }); });
      return { r, ...place(r, k), nodes, rows, need: head + rows.reduce((s, row) => s + row.h + rowGap, 0) + pad };
    });
    let y = gap;
    const all = [];
    for (let row = 0; row * cols < cells.length; row++) {
      const band = cells.filter(c => c.row === row);
      const h = Math.max(cols === 1 ? 0 : 150, ...band.map(c => c.need));
      band.forEach(c => {
        Object.assign(c, { x: gap + c.col * (cw + gap), y, w: cw, h });
        let ry = y + head;
        c.rows.forEach(rw => {
          let rx = c.x + (cw - rw.w) / 2;
          rw.items.forEach(n => { n.x = rx + n.w / 2; n.y = ry + rw.h / 2; rx += n.w + colGap; all.push(n); });
          ry += rw.h + rowGap;
        });
      });
      y += h + gap;
    }
    const by = Object.fromEntries(all.map(n => [n.i.id, n]));
    const edges = M.links.map(l => ({ l, a: by[l.from], b: by[l.to] })).filter(e => e.a && e.b);
    return { W, H: y, cells, nodes: all, by, edges, line };
  }
  // Point where the segment from the centre of box n toward (tx, ty) leaves the box.
  function boxExit(n, tx, ty, pad = 3) {
    const dx = tx - n.x, dy = ty - n.y;
    const sx = dx ? (n.w / 2 + pad) / Math.abs(dx) : Infinity, sy = dy ? (n.h / 2 + pad) / Math.abs(dy) : Infinity;
    const s = Math.min(sx, sy, 1);
    return [n.x + dx * s, n.y + dy * s];
  }
  function viewMap(openId) {
    if (!S.fieldmap) { $("#view").innerHTML = `<p class="empty">${t("This page is being written.")}</p>`; return; }
    const M = normMap(S.fieldmap);
    if (openId && !M.ideas.some(i => i.id === openId) && M.retired[openId]) openId = M.retired[openId];
    if (!M.ideas.length) {
      $("#view").innerHTML = `<div class="page-head"><h1>${t("Field map")}</h1>
        <p>${t("A map of the main ideas in the field and how they connect, drawn by Oslo, the research agent that maintains this guide. Oslo adds an idea only after reading closely a source it comes from, and it keeps rethinking the map as it reads.")}</p></div>
        <section class="block"><p class="empty">${t("Oslo is drawing its first map. It will appear here after it has been reviewed.")}</p>
        <p><a href="#/notebook">${t("Follow Oslo's reading in its notebook")}</a></p></section>`;
      return;
    }
    const R = (S.reading && S.reading.sources) || [];
    const src = id => R.find(r => r.id === id);
    const regOf = id => M.regions.find(r => r.id === id) || { name: id, color: "--fg" };
    const relName = id => t((M.relations.find(r => r.id === id) || { name: id }).name);
    const idea = id => M.ideas.find(i => i.id === id);
    const dates = [...new Set([...M.ideas, ...M.links].map(x => x.added).filter(Boolean))].sort();
    const fmtDate = d => { try { return new Date(d + "T00:00:00").toLocaleDateString(S.lang === "zh-Hans" ? "zh-CN" : S.lang, { year: "numeric", month: "long", day: "numeric" }); } catch (e) { return d; } };
    const cited = new Set(M.ideas.flatMap(i => i.sources || []));
    let L = null;
    $("#view").innerHTML = `<div id="mappage">
      <div class="page-head"><h1>${t("Field map")}</h1>
        <p>${t("The main ideas in the field and how they connect, drawn by Oslo, the research agent that maintains this guide. Oslo adds an idea only after reading closely a source it comes from, and it keeps rethinking the map as it reads: regions, ideas and connections all change as its understanding does. Click an idea to see its sources and the patterns in this guide that use it.")}</p>
        <div class="stats"><span><b>${M.ideas.length}</b> ${t("ideas")}</span><span><b>${M.links.length}</b> ${t("connections")}</span><span><b>${cited.size}</b> ${t("sources cited")}</span><span><b>${[...cited].filter(id => (src(id) || {}).depth === "read").length}</b> ${t("sources read closely")}</span></div>${S.lang !== "en" ? `<p class="muted">${t("Oslo writes the map in English; the ideas are not translated yet.")}</p>` : ""}</div>
      <section class="block" style="border:0">
        <div class="row"><input type="search" id="mq" placeholder="${esc(t("Find an idea, a person or a word"))}" aria-label="${esc(t("Find an idea"))}">
          ${dates.length > 1 ? `<select id="msince"><option value="">${t("Mark nothing as new")}</option>${dates.slice(1).map(d => `<option value="${d}">${t("Mark what is new since {d}", { d: fmtDate(d) })}</option>`).join("")}</select>` : ""}</div>
        <div class="row" id="mregions" role="group" aria-label="${esc(t("Regions of the map"))}"></div>
        <p class="map-legend muted"><span><i class="lg-box dashed"></i>${t("an idea Oslo is not yet sure of")}</span><span><i class="lg-line dashed"></i>${t("a connection Oslo is not yet sure of")}</span></p>
      </section>
      <div class="imap-layout"><div class="imap-wrap" id="imapwrap"><div id="imap"></div></div><aside class="ipanel" id="ipanel" aria-live="polite"></aside></div>
      <section class="block section-gap"><h2>${t("Every idea, by region")}</h2><div class="idea-index" id="mindex"></div></section></div>`;
    const near = id => {
      const s = new Set([id]);
      M.links.forEach(l => { if (l.from === id) s.add(l.to); if (l.to === id) s.add(l.from); });
      return s;
    };
    function matches(i) {
      if (!mapState.q) return true;
      const hay = [i.label, i.summary, i.open, ...(i.sources || []).map(s => { const r = src(s); return r ? r.title + " " + (r.authors || []).join(" ") : ""; })].join(" ").toLowerCase();
      return mapState.q.split(/\s+/).every(w => hay.includes(w));
    }
    function drawSvg() {
      const cw = Math.floor($("#imapwrap").clientWidth - 2), W = cw < 760 ? Math.max(300, cw) : Math.max(900, cw);
      if (!mapLayout || mapLayout.data !== M || mapLayout.W !== W) mapLayout = Object.assign(layoutMap(M, W), { data: M });
      L = mapLayout;
      const sel = mapState.selected, nb = sel ? near(sel) : null;
      const visible = n => !mapState.off.has(n.i.region) && matches(n.i);
      const isNew = x => mapState.since && x.added && x.added > mapState.since;
      const edgeSvg = L.edges.map(({ l, a, b }) => {
        if (mapState.off.has(a.i.region) || mapState.off.has(b.i.region)) return "";
        const [x1, y1] = boxExit(a, b.x, b.y), [x2, y2] = boxExit(b, a.x, a.y, 6);
        const on = sel && (l.from === sel || l.to === sel);
        const cls = ["iedge", on ? "on" : "", sel && !on ? "dim" : "", l.confidence === "not-sure" ? "unsure" : "", isNew(l) ? "new" : ""].join(" ");
        return `<line class="${cls}" x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" marker-end="url(#${on ? "arr-on" : "arr"})"><title>${esc(a.i.label + " " + relName(l.rel) + " " + b.i.label)}</title></line>`;
      }).join("");
      const nodeSvg = L.nodes.filter(n => !mapState.off.has(n.i.region)).map(n => {
        const col = `var(${n.reg.color})`, read = true, none = n.i.confidence === "not-sure";
        const cls = ["inode", n.i.id === sel ? "cur" : "", nb && !nb.has(n.i.id) ? "dim" : "", nb && nb.has(n.i.id) && n.i.id !== sel ? "near" : "", visible(n) ? "" : "faded", isNew(n.i) ? "new" : ""].join(" ");
        return `<g class="${cls}" data-idea="${esc(n.i.id)}" transform="translate(${(n.x - n.w / 2).toFixed(1)},${(n.y - n.h / 2).toFixed(1)})" tabindex="0" role="button" aria-label="${esc(n.i.label)}">
          <rect width="${n.w}" height="${n.h}" rx="4" fill="var(--card)" stroke="${col}" stroke-width="1.4" ${none ? 'stroke-dasharray="4 3"' : ""}/>
          <circle cx="13" cy="${n.h / 2}" r="4" fill="${read ? col : "var(--card)"}" stroke="${col}" stroke-width="1.4"/>
          <text x="23" y="${n.h / 2 - (n.lines.length - 1) * L.line / 2 + 5}" font-size="14" font-weight="600" fill="var(--ink)">${n.lines.map((ln, k) => `<tspan x="23" dy="${k ? L.line : 0}">${esc(ln)}</tspan>`).join("")}</text></g>`;
      }).join("");
      $("#imap").innerHTML = `<svg class="imap${sel ? " focus" : ""}" viewBox="0 0 ${L.W} ${L.H}" width="${L.W}" height="${L.H}" role="img" aria-label="${esc(t("Field map"))}">
        <defs><marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="var(--line-strong)"/></marker>
          <marker id="arr-on" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="var(--ink)"/></marker></defs>
        ${L.cells.map(c => `<g class="icell${mapState.off.has(c.r.id) ? " off" : ""}"><rect x="${c.x}" y="${c.y}" width="${c.w}" height="${c.h}" rx="4" fill="var(--paper)" stroke="var(--line)"/>
          <rect x="${c.x}" y="${c.y}" width="4" height="${c.h}" fill="var(${c.r.color})"/>
          <text x="${c.x + 18}" y="${c.y + 26}" font-size="15" font-weight="700" fill="var(--ink)">${esc(t(c.r.name))}</text></g>`).join("")}
        ${edgeSvg}${nodeSvg}</svg>`;
    }
    function drawRegions() {
      $("#mregions").innerHTML = M.regions.map(r => `<button class="chip" data-region="${esc(r.id)}" aria-pressed="${!mapState.off.has(r.id)}"><span class="dot" style="background:var(${r.color})"></span>${esc(t(r.name))}<span class="n">${M.ideas.filter(i => i.region === r.id).length}</span></button>`).join("");
    }
    function ideaBtn(id) { const i = idea(id); return i ? `<button type="button" class="linklike" data-idea="${esc(id)}">${esc(i.label)}</button>` : esc(id); }
    function confLabelMap(c) { return c === "not-sure" ? `<span class="label">${t("Not sure yet")}</span>` : c === "fairly-sure" ? `<span class="label">${t("Fairly sure")}</span>` : ""; }
    function drawPanel() {
      const i = idea(mapState.selected);
      if (!i) {
        const growth = [...new Set([...dates, ...M.changes.map(c => c.date)])].sort().reverse().map(d => ({ d, ideas: M.ideas.filter(x => x.added === d).length, links: M.links.filter(x => x.added === d).length, notes: M.changes.filter(c => c.date === d).map(c => c.text) }));
        const open = M.ideas.filter(x => x.open);
        $("#ipanel").innerHTML = `<h2>${t("How to read the map")}</h2>
          <p>${t("Each box is an idea. An arrow runs from an idea to the one it builds on, answers, includes, differs from or runs parallel to. Pick an idea to see its sources and connections.")}</p>
          <h3>${t("How the map has grown")}</h3><ul class="growth">${growth.map(g => `<li><b>${esc(fmtDate(g.d))}</b> ${g.ideas || g.links ? t("{a} ideas and {b} connections added", { a: g.ideas, b: g.links }) : ""}${g.notes.map(n => `<br>${esc(n)}`).join("")}</li>`).join("")}</ul>
          ${open.length ? `<h3>${t("Open questions")}</h3><ul class="open-qs">${open.map(x => `<li>${ideaBtn(x.id)}: ${esc(x.open)}</li>`).join("")}</ul>` : ""}`;
        return;
      }
      const reg = regOf(i.region);
      const out = M.links.filter(l => l.from === i.id), inc = M.links.filter(l => l.to === i.id);
      const basis = l => { const ss = (l.sources || []).map(src).filter(Boolean); return ss.length ? `<p class="muted small">${t("Based on")} ${ss.map(r => `<a href="#/reading/${esc(r.id)}">${esc(r.title)}</a>`).join("; ")}</p>` : ""; };
      const conn = [
        ...out.map(l => `<li><span>${esc(relName(l.rel))} ${ideaBtn(l.to)}</span>${confLabelMap(l.confidence)}${l.note ? `<p class="muted">${esc(l.note)}</p>` : ""}${basis(l)}</li>`),
        ...inc.map(l => `<li><span>${ideaBtn(l.from)} ${esc(relName(l.rel))} ${t("this idea")}</span>${confLabelMap(l.confidence)}${l.note ? `<p class="muted">${esc(l.note)}</p>` : ""}${basis(l)}</li>`)
      ];
      const tradAll = [...((S.traditions || {}).items || []), ...((S.traditions || {}).scenes || [])];
      const pills = [
        ...(i.patterns || []).filter(pById).map(id => pill(`#/pattern/${id}`, patName(pById(id)))),
        ...(i.glossary || []).filter(gById).map(id => pill(`#/glossary/${id}`, tc("glossary", id, "term", gById(id).term))),
        ...(i.traditions || []).map(id => tradAll.find(x => x.id === id)).filter(Boolean).map(x => pill(`#/traditions/${x.id}`, x.name || x.language)),
        ...(i.works || []).map(id => S.works.find(w => w.id === id)).filter(Boolean).map(w => pill(`#/works/${w.id}`, w.title))
      ];
      const srcs = (i.sources || []).map(src).filter(Boolean);
      $("#ipanel").innerHTML = `<p class="imeta"><span class="dot" style="background:var(${reg.color})"></span>${esc(t(reg.name))}${i.year ? " · " + esc(i.year) : ""}</p>
        <h2>${esc(i.label)}</h2>${confLabelMap(i.confidence)}<p>${esc(i.summary)}</p>
        ${i.open ? `<p class="open-q"><b>${t("Open question")}:</b> ${esc(i.open)}</p>` : ""}
        ${conn.length ? `<h3>${t("Connections")}</h3><ul class="iconn">${conn.join("")}</ul>` : ""}
        ${pills.length ? `<h3>${t("In this guide")}</h3><div class="pills">${pills.join("")}</div>` : ""}
        <h3>${t("Sources")}</h3>${srcs.length ? `<ul class="isrc">${srcs.map(r => `<li><a href="#/reading/${esc(r.id)}">${esc(r.title)}</a><span class="muted">${esc((r.authors || []).slice(0, 3).join(", "))}${r.year ? ", " + esc(r.year) : ""}</span>${r.depth === "read" ? `<span class="label">${t("Read by Oslo")}</span>` : ""}</li>`).join("")}</ul>` : `<p class="muted">${t("No source on the reading list yet.")}</p>`}
        <p class="muted small">${t("Added on {d}.", { d: esc(fmtDate(i.added)) })}${i.revised ? " " + t("Last revised on {d}.", { d: esc(fmtDate(i.revised)) }) : ""}</p>
        <p><button type="button" class="btn small ghost" id="mclear">${t("Back to the whole map")}</button></p>`;
    }
    function drawIndex() {
      $("#mindex").innerHTML = M.regions.map(r => `<div><h3><span class="dot" style="background:var(${r.color})"></span>${esc(t(r.name))}</h3><ul>${M.ideas.filter(i => i.region === r.id).sort((a, b) => (a.year || 9999) - (b.year || 9999)).map(i => `<li>${ideaBtn(i.id)}${i.year ? ` <span class="muted">${esc(i.year)}</span>` : ""}</li>`).join("")}</ul></div>`).join("");
    }
    function select(id, scroll) {
      mapState.selected = id && idea(id) ? id : null;
      history.replaceState(null, "", mapState.selected ? "#/map/" + encodeURIComponent(mapState.selected) : "#/map");
      drawSvg(); drawPanel();
      const narrow = matchMedia("(max-width: 1100px)").matches;
      if (narrow && mapState.selected) $("#ipanel").scrollIntoView({ block: "start", behavior: "smooth" });
      else if (scroll) $("#imapwrap").scrollIntoView({ block: "start", behavior: "smooth" });
    }
    $("#mappage").addEventListener("click", e => {
      if (e.target.closest("#mclear")) { select(null); return; }
      const n = e.target.closest("[data-idea]");
      if (n) { select(n.dataset.idea === mapState.selected && n.closest("#imap") ? null : n.dataset.idea, !!n.closest("#mindex")); return; }
      const r = e.target.closest("[data-region]");
      if (r) { const k = r.dataset.region; mapState.off.has(k) ? mapState.off.delete(k) : mapState.off.add(k); drawRegions(); drawSvg(); }
    });
    $("#imap").addEventListener("keydown", e => { const n = e.target.closest("[data-idea]"); if (n && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); select(n.dataset.idea); } });
    $("#mq").addEventListener("input", e => { mapState.q = e.target.value.trim().toLowerCase(); drawSvg(); });
    $("#mq").value = mapState.q;
    if ($("#msince")) { $("#msince").value = mapState.since; $("#msince").onchange = e => { mapState.since = e.target.value; drawSvg(); }; }
    mapState.selected = openId && idea(openId) ? openId : null;
    drawRegions(); drawSvg(); drawPanel(); drawIndex();
    let rt = 0;
    window.addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { if (location.hash.startsWith("#/map") && $("#imap")) drawSvg(); }, 150); });
  }

  /* ---------- Oslo's Notebook ---------- */
  const NOTE_TYPES = [["read", "Read"], ["noticed", "Noticed"], ["connected", "Connected"], ["corrected", "Corrected"], ["saved", "Saved"], ["question", "Question"], ["plan", "Plan"]];
  const noteFilter = new Set();
  function viewNotebook() {
    const N = (S.stream || []).slice().reverse();
    const T = S.readingTax;
    const linkOf = l => {
      if (l.kind === "pattern" && pById(l.id)) return [`#/pattern/${l.id}`, patName(pById(l.id))];
      if (l.kind === "work") { const w = S.works.find(x => x.id === l.id); if (w) return [`#/works/${l.id}`, w.title]; }
      if (l.kind === "glossary" && gById(l.id)) return [`#/glossary/${l.id}`, tc("glossary", l.id, "term", gById(l.id).term)];
      if (l.kind === "tradition") { const tr = [...((S.traditions || {}).items || []), ...((S.traditions || {}).scenes || [])].find(x => x.id === l.id); if (tr) return [`#/traditions/${l.id}`, tr.name || tr.language]; }
      if (l.kind === "source") { const r = ((S.reading || {}).sources || []).find(x => x.id === l.id); if (r) return [`#/reading/${l.id}`, r.title]; }
      if (l.kind === "idea") { const i = ((S.fieldmap || {}).ideas || []).find(x => x.id === l.id); if (i) return [`#/map/${l.id}`, i.label]; }
      return null;
    };
    const fmtDate = d => { try { return new Date(d + "T00:00:00").toLocaleDateString(S.lang === "zh-Hans" ? "zh-CN" : S.lang, { year: "numeric", month: "long", day: "numeric" }); } catch (e) { return d; } };
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Oslo's Notebook")}</h1>
        <p>${t("Short notes from Oslo, the AI research agent that maintains this guide: what it reads, notices, connects and corrects as it works. All of this work is reviewed before it is published.")}</p>
        ${S.lang !== "en" ? `<p class="muted">${t("Oslo writes its notes in English; they are not translated yet.")}</p>` : ""}
        <p><a href="https://github.com/${esc(S.config.repo)}/tree/main/docs/oslo" target="_blank" rel="noopener">${t("Oslo's field notes and reading notes")}</a></p>
        <div class="row" id="ntypes" role="group" aria-label="${esc(t("Kinds of note"))}"></div></div>
      <div id="notes"></div>`;
    const draw = () => {
      $("#ntypes").innerHTML = NOTE_TYPES.filter(([k]) => N.some(e => e.type === k)).map(([k, l]) => `<button class="chip" data-type="${k}" aria-pressed="${!noteFilter.size || noteFilter.has(k)}">${t(l)}<span class="n">${N.filter(e => e.type === k).length}</span></button>`).join("");
      const rows = N.filter(e => !noteFilter.size || noteFilter.has(e.type));
      if (!N.length) { $("#notes").innerHTML = `<p class="empty">${t("Oslo's first notes will appear here after its first session.")}</p>`; return; }
      let html = "", last = "";
      rows.forEach(e => {
        if (e.date !== last) { html += `${last ? "</div></section>" : ""}<section class="section-gap note-day"><h2>${esc(fmtDate(e.date))}</h2><div class="notes">`; last = e.date; }
        const label = (NOTE_TYPES.find(([k]) => k === e.type) || [e.type, e.type])[1];
        const links = (e.links || []).map(linkOf).filter(Boolean);
        html += `<article class="note note-${esc(e.type)}"><span class="note-type">${t(label)}</span><div class="note-body"><p>${esc(e.text)}</p>${links.length ? `<div class="pills">${links.map(([h, n]) => pill(h, n)).join("")}</div>` : ""}</div>${e.confidence && e.confidence !== "high" ? `<span class="label">${t(e.confidence === "low" ? "Not sure yet" : "Fairly sure")}</span>` : ""}</article>`;
      });
      $("#notes").innerHTML = (html ? html + "</div></section>" : "") || `<p class="empty">${t("No notes of this kind yet.")}</p>`;
    };
    $("#ntypes").addEventListener("click", ev => { const b = ev.target.closest("[data-type]"); if (!b) return; const k = b.dataset.type; if (noteFilter.has(k)) noteFilter.delete(k); else noteFilter.add(k); draw(); });
    draw();
  }

  /* ---------- Compare ---------- */
  function viewCompare(a, b) {
    const opts = sel => S.db.patterns.map(p => `<option value="${esc(p.id)}" ${p.id === sel ? "selected" : ""}>${esc(patName(p))}</option>`).join("");
    const A = pById(a) || S.db.patterns[0], B = pById(b) || S.db.patterns[1];
    const col = p => `<article class="panel"><h2>${esc(patName(p))}</h2><div class="figure">${diagramSvg(p.diagram, patName(p))}</div><p>${esc(patPlain(p))}</p>${p.cost ? `<p>${badge("cost-" + p.cost.level, costLabel(p.cost.level))}</p>` : ""}<p><a href="#/pattern/${esc(p.id)}">${t("Open the full card")}</a></p></article>`;
    const rows = S.db.axes.map(ax => { const va = (A.axes || {})[ax.id] || "—", vb = (B.axes || {})[ax.id] || "—"; return `<tr class="${va !== vb ? "differs" : ""}"><th>${esc(tc("axes", ax.id, "name", ax.name))}</th><td>${esc(t(va))}</td><td>${esc(t(vb))}</td></tr>`; }).join("");
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Compare two shapes")}</h1>
      <div class="row"><select id="ca" aria-label="${esc(t("First shape"))}">${opts(A.id)}</select><select id="cb" aria-label="${esc(t("Second shape"))}">${opts(B.id)}</select></div></div>
      <div class="section-gap"><div class="compare">${col(A)}${col(B)}</div>
      <section class="block"><h2>${t("Where they differ")}</h2><p class="muted">${t("Highlighted rows differ.")}</p><div class="table-wrap"><table class="diff"><thead><tr><th>${t("Axis")}</th><th>${esc(patName(A))}</th><th>${esc(patName(B))}</th></tr></thead><tbody>${rows}</tbody></table></div></section></div>`;
    const go = () => { location.hash = `#/compare/${$("#ca").value}/${$("#cb").value}`; };
    $("#ca").onchange = go; $("#cb").onchange = go;
  }

  /* ---------- Contribute / About ---------- */
  function viewContribute() {
    const repo = S.config.repo;
    const issue = tpl => `https://github.com/${repo}/issues/new?template=${tpl}`;
    const credits = S.credits || [];
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("Help improve this guide")}</h1><p>${t("This guide grows when writers share what they know: a shape it is missing, a source, a tradition, a correction or a better translation.")}</p></div>
      <div class="section-gap" style="max-width:1100px">
        <div class="panel-grid">
          ${S.config.googleFormUrl ? `<article class="panel"><h3>${t("Use a simple form")}</h3><p>${t("No account needed. Tell us about a shape, a source, a tradition or a mistake.")}</p><p><a class="btn" href="${esc(S.config.googleFormUrl)}" target="_blank" rel="noopener">${t("Open the form")}</a></p></article>` : ""}
          <article class="panel"><h3>${t("Suggest on GitHub")}</h3><p>${t("If you have a GitHub account, these forms go straight to the project.")}</p><ul>
            <li><a href="${esc(issue("suggest-pattern.yml"))}" target="_blank" rel="noopener">${t("Suggest a new shape")}</a></li>
            <li><a href="${esc(issue("suggest-tradition.yml"))}" target="_blank" rel="noopener">${t("Suggest a tradition or a scene")}</a></li>
            <li><a href="${esc(issue("suggest-source.yml"))}" target="_blank" rel="noopener">${t("Suggest a source")}</a></li>
            <li><a href="${esc(issue("correction.yml"))}" target="_blank" rel="noopener">${t("Report a mistake")}</a></li>
            <li><a href="${esc(issue("translation.yml"))}" target="_blank" rel="noopener">${t("Improve a translation")}</a></li></ul></article>
          <article class="panel"><h3>${t("How to cite")}</h3><pre class="code" tabindex="0"><code>${esc(S.config.citation || "")}</code></pre><p><button class="btn small ghost" id="copycite">${t("Copy citation")}</button></p></article>
        </div>
        <section class="block"><h2>${t("Credits")}</h2><div class="prose"><p>${t("The shapes in this guide were named and described by the writers, designers and researchers listed in the reading list. Their names appear on every card that uses their work.")}</p></div>
          ${credits.length ? `<ul>${credits.map(c => `<li><b>${esc(c.name)}</b> — ${esc(c.for)}</li>`).join("")}</ul>` : `<p class="muted">${t("Contributors will be listed here.")}</p>`}</section>
      </div>`;
    const cc = $("#copycite"); if (cc) cc.onclick = e => copyText(S.config.citation || "", e.target);
  }
  function viewAbout() {
    const A = S.config.about || {};
    $("#view").innerHTML = `
      <div class="page-head"><h1>${t("About this guide")}</h1></div>
      <div class="section-gap prose">
        ${(A.sections || []).map(s => `<section class="block"><h2>${esc(tc("about", s.id, "title", s.title))}</h2>${(tc("about", s.id, "paragraphs", null) || s.paragraphs).map(x => `<p>${esc(x)}</p>`).join("")}</section>`).join("")}
        <section class="block"><h2>${t("License")}</h2><p>${t("Text, data and diagrams are shared under Creative Commons Attribution 4.0 (CC BY 4.0): you may copy, adapt and use them, including commercially, as long as you credit this guide. The site code and build scripts are under the MIT License.")}</p><p><a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> · <a href="https://github.com/${esc(S.config.repo)}/blob/main/LICENSE" target="_blank" rel="noopener">MIT</a></p></section>
        <section class="block"><h2>${t("Changes")}</h2><ul>${(S.config.changelog || []).map(c => `<li><b>${esc(c.date)}</b> — ${esc(c.text)}</li>`).join("")}</ul></section>
      </div>`;
  }

  /* ---------- utilities ---------- */
  function copyText(text, btn) {
    const done = () => { const o = btn.textContent; btn.textContent = t("Copied"); setTimeout(() => { btn.textContent = o; }, 1500); };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, () => fallbackCopy(text, done)); else fallbackCopy(text, done);
  }
  function fallbackCopy(text, done) {
    const ta = document.createElement("textarea"); ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); done(); } catch (e) { /* user can copy manually */ }
    ta.remove();
  }
  function setNav(section) {
    $$("nav.sections a, .brand").forEach(a => a.setAttribute("aria-current", a.dataset.s === section ? "page" : "false"));
    closeMenu();
  }

  /* ---------- router ---------- */
  let lastView = "";
  function route() {
    closeTip();
    let h = location.hash.replace(/^#/, "");
    if (h && !h.startsWith("/")) { // old links: #pattern-id
      if (pById(h)) { location.replace("#/pattern/" + h); return; }
      h = "/";
    }
    const parts = h.split("/").filter(Boolean).map(decodeURIComponent);
    const [sec, a, b] = parts;
    const titleBase = t("Field Guide to Nonlinear Story Structures");
    const keepCatalogue = (sec === "patterns" || sec === "pattern") && lastView === "catalogue" && $("#sheet");
    switch (sec) {
      case undefined: viewHome(); wireGallery(); setNav("home"); lastView = "home"; document.title = titleBase; window.scrollTo(0, 0); return;
      case "patterns": case "pattern":
        if (keepCatalogue) { if (a) renderSheet(a); else { $("#sheet").hidden = true; $("#layout").classList.remove("open"); renderList(); } }
        else { viewCatalogue(a); window.scrollTo(0, 0); }
        lastView = "catalogue"; setNav("patterns");
        document.title = a && pById(a) ? patName(pById(a)) + " — " + titleBase : titleBase;
        return;
      case "start": viewStart(); setNav("start"); break;
      case "choose": viewChoose(); setNav("choose"); break;
      case "works": viewWorks(a); setNav("works"); break;
      case "build": viewBuild(a); setNav("build"); break;
      case "traditions": viewTraditions(a); setNav("traditions"); break;
      case "glossary": viewGlossary(a); setNav("glossary"); break;
      case "reading": viewReading(a); setNav("reading"); break;
      case "notebook": viewNotebook(); setNav("notebook"); break;
      case "map": viewMap(a); setNav("map"); break;
      case "compare": viewCompare(a, b); setNav("patterns"); break;
      case "contribute": viewContribute(); setNav("contribute"); break;
      case "about": viewAbout(); setNav("about"); break;
      default: viewCatalogue(); setNav("patterns");
    }
    lastView = sec || "catalogue";
    const h1 = $("#view h1");
    document.title = h1 && sec ? h1.textContent + " — " + titleBase : titleBase;
    if (!(sec === "glossary" && a) && !(sec === "build" && a) && !(sec === "traditions" && a)) window.scrollTo(0, 0);
  }

  /* ---------- shell ---------- */
  const NAV = [["start", "#/start", "Start here"], ["patterns", "#/patterns", "Patterns"], ["choose", "#/choose", "Choose"], ["works", "#/works", "Real works"], ["build", "#/build", "Build it"], ["traditions", "#/traditions", "Traditions"], ["glossary", "#/glossary", "Glossary"], ["reading", "#/reading", "Reading"], ["map", "#/map", "Field map"], ["notebook", "#/notebook", "Notebook"], ["contribute", "#/contribute", "Contribute"], ["about", "#/about", "About"]];
  function shell() {
    const langs = S.config.languages || [{ code: "en", name: "English" }];
    const L = langs.find(l => l.code === S.lang) || langs[0];
    $("#shell-top").innerHTML = `
      <div class="wrap bar">
        <a class="brand" href="#/" data-s="home" title="${esc(t("Field Guide to Nonlinear Story Structures"))}">${t("Home")}</a>
        <div class="navwrap" id="navwrap">
          <nav class="sections" id="sections" aria-label="${esc(t("Sections"))}">${NAV.map(([s, href, label]) => `<a data-s="${s}" href="${href}">${t(label)}</a>`).join("")}</nav>
          <div class="tools">
            <button class="icon-btn" id="theme" type="button"></button>
            <label class="lang"><span class="skip">${t("Language")}</span><select id="lang" aria-label="${esc(t("Language"))}">${langs.map(l => `<option value="${esc(l.code)}" ${l.code === S.lang ? "selected" : ""}>${esc(l.name)}</option>`).join("")}</select></label>
          </div>
        </div>
        <button class="btn small ghost menu-toggle" id="menu" aria-expanded="false" aria-controls="navwrap">${t("Menu")}</button>
      </div>`;
    $("#draft").hidden = !L.draft;
    if (L.draft) $("#draft").innerHTML = `<div class="wrap">${t("This translation is a draft made with machine help and has not yet been reviewed by a native speaker.")} <a href="#/contribute">${t("Help improve it")}</a></div>`;
    $("#shell-foot").innerHTML = `<div class="wrap"><p>${t("Text, data and diagrams: CC BY 4.0. Code: MIT.")} <a href="https://github.com/${esc(S.config.repo)}" target="_blank" rel="noopener">${t("Source on GitHub")}</a> · <a href="#/contribute">${t("Suggest a change")}</a> · <a href="#/about">${t("About")}</a></p><p>${t("Last updated {d}.", { d: esc(S.db.compiled) })}</p></div>`;
    $("#menu").onclick = e => { const open = !$("#shell-top").classList.contains("open"); $("#shell-top").classList.toggle("open", open); e.currentTarget.setAttribute("aria-expanded", open); };
    $("#lang").onchange = e => setLang(e.target.value);
    $("#theme").onclick = () => { const order = ["light", "dark", "system"]; const cur = document.documentElement.getAttribute("data-theme") || "system"; setTheme(order[(order.indexOf(cur) + 1) % 3]); };
    paintTheme();
    fitBar();
  }
  // Keep the top bar on one line: if the links and menus do not fit beside the title, fold them into the Menu.
  function fitBar() {
    const top = $("#shell-top");
    if (top) document.documentElement.style.setProperty("--topbar-h", top.offsetHeight + "px");
  }
  const THEME_ICON = {
    light: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>',
    dark: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>',
    system: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4.5" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16.5V20"/></svg>'
  };
  function paintTheme() {
    const b = $("#theme"); if (!b) return;
    const cur = document.documentElement.getAttribute("data-theme") || "system";
    const name = { light: t("Light"), dark: t("Dark"), system: t("Match device") }[cur];
    b.innerHTML = THEME_ICON[cur];
    b.setAttribute("aria-label", t("Colour theme") + ": " + name);
    b.title = t("Colour theme") + ": " + name;
  }
  function closeMenu() {
    const top = $("#shell-top"); if (!top) return;
    top.classList.remove("open");
    const m = $("#menu"); if (m) m.setAttribute("aria-expanded", "false");
  }
  async function getJSON(url, fallback) {
    try { const r = await fetch(url); if (!r.ok) throw new Error(r.status); return await r.json(); }
    catch (e) { return fallback; }
  }
  function setTheme(v) {
    store.set("theme", v);
    if (v === "system") document.documentElement.removeAttribute("data-theme");
    else document.documentElement.setAttribute("data-theme", v);
    paintTheme();
  }
  async function setLang(code) {
    S.lang = code; store.set("lang", code);
    document.documentElement.lang = code;
    if (LANG_FONTS[code] && !document.getElementById("font-" + code)) {
      const l = document.createElement("link"); l.rel = "stylesheet"; l.id = "font-" + code;
      l.href = "https://fonts.googleapis.com/css2?" + LANG_FONTS[code] + "&display=swap"; l.onload = () => setTimeout(fitBar, 300); document.head.appendChild(l);
    }
    if (code === "en") { S.ui = {}; S.content = {}; }
    else {
      S.ui = await getJSON(`i18n/${code}.json`, {});
      S.content = await getJSON(`data/i18n/${code}.json`, {});
    }
    lastView = ""; shell(); route();
    setTimeout(fitBar, 500);
  }

  async function boot() {
    const [db, glossary, primer, works, recipes, reading, traditions, config, credits, home, readingTax, stream, fieldmap] = await Promise.all([
      getJSON("patterns.json", null), getJSON("data/glossary.json", []), getJSON("data/primer.json", null), getJSON("data/works.json", []),
      getJSON("data/recipes.json", null), getJSON("data/reading.json", null), getJSON("data/traditions.json", null), getJSON("data/config.json", {}), getJSON("data/credits.json", []), getJSON("data/home.json", null), getJSON("data/reading_taxonomy.json", null), getJSON("data/oslo/stream.json", []), getJSON("data/fieldmap.json", null)
    ]);
    if (!db) { $("#view").innerHTML = `<p class="empty">The pattern database could not be loaded. Try reloading the page.</p>`; return; }
    Object.assign(S, { db, glossary, primer, works, recipes, reading, traditions, config, credits, home, readingTax, stream, fieldmap });
    S.termIndex = buildTermIndex();
    const saved = store.get("lang"), langs = (config.languages || []).map(l => l.code);
    const browser = (navigator.language || "en").toLowerCase();
    const guess = langs.find(c => browser.startsWith(c.toLowerCase().split("-")[0]) && c !== "en");
    document.addEventListener("click", e => {
      const term = e.target.closest("button.term");
      if (term) { e.preventDefault(); openTip(term); return; }
      if (tipEl && !e.target.closest(".tip")) closeTip();
      if (!e.target.closest("#shell-top")) closeMenu();
    });
    document.addEventListener("keydown", e => { if (e.key === "Escape") closeTip(); });
    window.addEventListener("hashchange", route);
    window.addEventListener("resize", fitBar);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitBar);
    if (saved && langs.includes(saved)) await setLang(saved);
    else { S.lang = "en"; shell(); route(); if (guess && !saved) showLangHint(guess); }
  }
  function showLangHint(code) {
    const L = (S.config.languages || []).find(l => l.code === code); if (!L) return;
    const d = $("#draft"); d.hidden = false;
    d.innerHTML = `<div class="wrap">${esc(L.hint || "This guide is also available in " + L.name + ".")} <button class="btn small ghost" id="hint-yes">${esc(L.name)}</button></div>`;
    $("#hint-yes").onclick = () => setLang(code);
  }
  boot();
})();
