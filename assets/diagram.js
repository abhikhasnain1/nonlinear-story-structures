/* Draws a pattern diagram (nodes on a 200 x 120 grid) as inline SVG.
   Every node and edge kind is told apart by shape, dash or a small mid-line glyph as well as colour. */
(function () {
  const FONT = "Spline Sans Mono, monospace";
  const NODE = {
    start: { fill: "var(--ink)", stroke: "var(--ink)", r: 4.2 },
    end: { fill: "var(--node-fill)", stroke: "var(--ink)", r: 4.6, ring: true },
    "bad-end": { fill: "var(--coral)", stroke: "var(--coral)", r: 4.2, cross: true },
    node: { fill: "var(--node-fill)", stroke: "var(--fg)", r: 3.6 },
    hub: { fill: "var(--aurora)", stroke: "var(--aurora)", r: 6.4, halo: true },
    gate: { fill: "var(--sunlit)", stroke: "var(--sunlit)", shape: "square" },
    pool: { fill: "var(--node-fill)", stroke: "var(--sky)", shape: "pool" },
    state: { fill: "var(--moss)", stroke: "var(--moss)", shape: "diamond" },
    "player-a": { fill: "var(--aurora)", stroke: "var(--aurora)", r: 4.6, letter: "A" },
    "player-b": { fill: "var(--violet)", stroke: "var(--violet)", r: 4.6, letter: "B" },
    knowledge: { fill: "var(--lilac)", stroke: "var(--lilac)", shape: "tri" }
  };
  // glyph: small mark drawn at the middle of the edge so kinds differ without colour
  const EDGE = {
    choice: { color: "var(--fg)", w: 1.1 },
    flow: { color: "var(--faint)", w: .9, glyph: "none", head: "open" },
    return: { color: "var(--violet)", w: 1, dash: "3 2", curve: .22 },
    loop: { color: "var(--violet)", w: 1.3, dash: "1 2.2", curve: .3, glyph: "ring" },
    optional: { color: "var(--faint)", w: 1, dash: "1.5 2" },
    gate: { color: "var(--sunlit)", w: 1.3, glyph: "square" },
    "state-write": { color: "var(--moss)", w: 1, dash: "2 1.5", glyph: "diamond-open" },
    "state-read": { color: "var(--moss)", w: 1, glyph: "diamond" },
    "cross-player": { color: "var(--coral)", w: 1.2, dash: "4 2", curve: .15, glyph: "bar" },
    select: { color: "var(--sky)", w: 1.1, glyph: "dot" },
    search: { color: "var(--sky)", w: 1, dash: "3 2", glyph: "dot-open" }
  };
  const GROUP = { "player-a": "var(--aurora)", "player-b": "var(--violet)", pool: "var(--sky)", loop: "var(--violet)", act: "var(--line-strong)" };
  let uid = 0;
  const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function radius(n) { const s = NODE[n.kind] || NODE.node; return s.shape === "pool" ? 7.5 : s.shape ? 5.2 : s.r; }

  function nodeShape(n, extra = "") {
    const s = NODE[n.kind] || NODE.node, x = n.x, y = n.y;
    let out = "";
    if (s.halo) out += `<circle cx="${x}" cy="${y}" r="${s.r + 2.4}" fill="none" stroke="${s.stroke}" stroke-width=".7"/>`;
    if (s.shape === "square") out += `<rect class="n-shape" x="${x - 4.2}" y="${y - 4.2}" width="8.4" height="8.4" rx="1" fill="${s.fill}" stroke="${s.stroke}" stroke-width="1"${extra}/><path d="M${x - 1.6},${y - 1} v-1.1 a1.6,1.6 0 0 1 3.2,0 v1.1" fill="none" stroke="var(--node-fill)" stroke-width=".8"/><rect x="${x - 2.2}" y="${y - 1}" width="4.4" height="3.2" rx=".4" fill="var(--node-fill)"/>`;
    else if (s.shape === "diamond") out += `<path class="n-shape" d="M${x},${y - 5.4} L${x + 5.4},${y} L${x},${y + 5.4} L${x - 5.4},${y} z" fill="${s.fill}" stroke="${s.stroke}" stroke-width="1"${extra}/>`;
    else if (s.shape === "pool") out += `<rect class="n-shape" x="${x - 8}" y="${y - 6}" width="16" height="12" rx="2" fill="${s.fill}" stroke="${s.stroke}" stroke-width="1.2"${extra}/><path d="M${x - 5},${y - 2} h10 M${x - 5},${y + 1} h10 M${x - 5},${y + 4} h6" stroke="${s.stroke}" stroke-width=".8" fill="none"/>`;
    else if (s.shape === "tri") out += `<path class="n-shape" d="M${x},${y - 5.4} L${x + 5.4},${y + 4.2} L${x - 5.4},${y + 4.2} z" fill="${s.fill}" stroke="${s.stroke}" stroke-width="1"${extra}/>`;
    else {
      out += `<circle class="n-shape" cx="${x}" cy="${y}" r="${s.r}" fill="${s.fill}" stroke="${s.stroke}" stroke-width="1.1"${extra}/>`;
      if (s.ring) out += `<circle cx="${x}" cy="${y}" r="${s.r - 2}" fill="${s.stroke}"/>`;
      if (s.cross) out += `<path d="M${x - 2},${y - 2} L${x + 2},${y + 2} M${x + 2},${y - 2} L${x - 2},${y + 2}" stroke="var(--node-fill)" stroke-width="1.1"/>`;
      if (s.letter) out += `<text x="${x}" y="${y + 1.9}" text-anchor="middle" font-family="${FONT}" font-size="5.2" font-weight="600" fill="var(--node-fill)">${s.letter}</text>`;
    }
    return out;
  }

  function glyph(kind, x, y, color) {
    switch (kind) {
      case "square": return `<rect x="${x - 2}" y="${y - 2}" width="4" height="4" fill="${color}"/>`;
      case "diamond": return `<path d="M${x},${y - 2.6} L${x + 2.6},${y} L${x},${y + 2.6} L${x - 2.6},${y} z" fill="${color}"/>`;
      case "diamond-open": return `<path d="M${x},${y - 2.6} L${x + 2.6},${y} L${x},${y + 2.6} L${x - 2.6},${y} z" fill="var(--paper)" stroke="${color}" stroke-width=".8"/>`;
      case "dot": return `<circle cx="${x}" cy="${y}" r="1.9" fill="${color}"/>`;
      case "dot-open": return `<circle cx="${x}" cy="${y}" r="1.9" fill="var(--paper)" stroke="${color}" stroke-width=".8"/>`;
      case "ring": return `<circle cx="${x}" cy="${y}" r="2.2" fill="none" stroke="${color}" stroke-width=".9"/>`;
      case "bar": return `<path d="M${x - 1.6},${y - 2.6} v5.2 M${x + 1.6},${y - 2.6} v5.2" stroke="${color}" stroke-width=".9"/>`;
      default: return "";
    }
  }

  function markers(p) {
    return Object.entries(EDGE).map(([k, e]) => e.head === "open"
      ? `<marker id="${p}-${k}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M1,1.5 L8.5,5 L1,8.5" fill="none" stroke="${e.color}" stroke-width="1.6"/></marker>`
      : `<marker id="${p}-${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="${e.color}"/></marker>`).join("");
  }

  function edgePath(e, nodes, pairCount) {
    const a = nodes[e.from], b = nodes[e.to];
    if (!a || !b) return null;
    const st = EDGE[e.kind] || EDGE.choice;
    if (a === b) {
      const r = radius(a), pts = [];
      for (let i = 0; i <= 12; i++) { const t = i / 12; pts.push([a.x - 3 + 6 * t, a.y - r - 12 * Math.sin(Math.PI * t)]); }
      return { d: `M${a.x - 3},${a.y - r} C${a.x - 12},${a.y - r - 16} ${a.x + 12},${a.y - r - 16} ${a.x + 3},${a.y - r}`, mx: a.x, my: a.y - r - 12, pts };
    }
    const dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy) || 1, ux = dx / len, uy = dy / len;
    const ra = radius(a) + 1.2, rb = radius(b) + 2.2;
    let bend = st.curve || 0;
    if (pairCount > 1) bend = Math.max(bend, .18);
    if (e.bend !== undefined) bend = e.bend;
    const sx = a.x + ux * ra, sy = a.y + uy * ra, tx = b.x - ux * rb, ty = b.y - uy * rb;
    const pts = [];
    if (!bend) {
      for (let i = 0; i <= 20; i++) { const t = i / 20; pts.push([sx + (tx - sx) * t, sy + (ty - sy) * t]); }
      return { d: `M${sx},${sy} L${tx},${ty}`, mx: (sx + tx) / 2, my: (sy + ty) / 2, pts };
    }
    const cx = (sx + tx) / 2 - uy * len * bend, cy = (sy + ty) / 2 + ux * len * bend;
    for (let i = 0; i <= 20; i++) { const t = i / 20; pts.push([(1 - t) * (1 - t) * sx + 2 * (1 - t) * t * cx + t * t * tx, (1 - t) * (1 - t) * sy + 2 * (1 - t) * t * cy + t * t * ty]); }
    return { d: `M${sx},${sy} Q${cx},${cy} ${tx},${ty}`, mx: .25 * sx + .5 * cx + .25 * tx, my: .25 * sy + .5 * cy + .25 * ty, pts };
  }

  /* ---------- label layout ----------
     Each label tries several positions around its point (below first) and takes the one that touches the fewest
     lines, points and other labels and stays inside the drawing. Box labels do the same around their box. */
  const LABEL_SIZE = 5.8, GROUP_SIZE = 5.2;
  let measureCtx = null;
  function textWidth(s, size) {
    if (typeof document !== "undefined") {
      try {
        if (!measureCtx) measureCtx = document.createElement("canvas").getContext("2d");
        measureCtx.font = `${size}px ${FONT}`;
        const w = measureCtx.measureText(s).width;
        if (w > 0) return w;
      } catch (e) { /* fall back to an estimate */ }
    }
    let w = 0;
    for (const ch of String(s)) {
      const o = ch.codePointAt(0);
      const wide = (o >= 0x2E80 && o <= 0x9FFF) || (o >= 0xAC00 && o <= 0xD7AF) || (o >= 0x3040 && o <= 0x30FF);
      w += size * (wide ? 1 : (o >= 0x0900 && o <= 0x0DFF) ? 0.62 : 0.6);
    }
    return w;
  }
  const overlaps = (a, b) => !(a[2] <= b[0] || b[2] <= a[0] || a[3] <= b[1] || b[3] <= a[1]);
  const inside = (r, x, y) => x >= r[0] && x <= r[2] && y >= r[1] && y <= r[3];
  function textRect(x, y, anchor, w, size) {
    const x0 = anchor === "middle" ? x - w / 2 : anchor === "start" ? x : x - w;
    return [x0 - .6, y - size * .8 - .4, x0 + w + .6, y + size * .25 + .4];
  }

  function layout(d, tx = s => s) {
    const W = d.width || 200, H = d.height || 120;
    const nodes = Object.fromEntries(d.nodes.map(n => [n.id, n]));
    const pairs = {};
    (d.edges || []).forEach(e => { const k = [e.from, e.to].sort().join("|"); pairs[k] = (pairs[k] || 0) + 1; });
    const geos = (d.edges || []).map(e => ({ e, g: edgePath(e, nodes, pairs[[e.from, e.to].sort().join("|")]) })).filter(x => x.g);
    const linePts = [];
    geos.forEach(({ g }) => { g.pts.forEach(p => linePts.push(p)); linePts.push([g.mx, g.my]); });
    const nodeRects = d.nodes.map(n => { const r = radius(n) + 1; return [n.x - r, n.y - r, n.x + r, n.y + r]; });
    const groupBorders = (d.groups || []).map(g => [g.x, g.y, g.x + g.w, g.y + g.h]);
    const placed = [];
    function cost(r, selfIndex) {
      let c = 0;
      for (const [x, y] of linePts) if (inside(r, x, y)) c += 2;
      nodeRects.forEach((nr, i) => { if (i !== selfIndex && overlaps(r, nr)) c += 10; });
      placed.forEach(q => { if (overlaps(r, q)) c += 10; });
      const out = Math.max(0, -r[0]) + Math.max(0, r[2] - W) + Math.max(0, -r[1]) + Math.max(0, r[3] - H);
      if (out > 0) c += 6 + out * 3;
      return c;
    }
    const labels = {};
    d.nodes.forEach((n, i) => {
      if (!n.label) return;
      const text = tx(n.label), w = textWidth(text, LABEL_SIZE), h = LABEL_SIZE, r = radius(n), gap = 1.8;
      const below = n.y + r + gap + h * .8, above = n.y - r - gap - h * .25, mid = n.y + h * .32;
      const cands = [
        [n.x, below, "middle"], [n.x, above, "middle"], [n.x + r + gap, mid, "start"], [n.x - r - gap, mid, "end"],
        [n.x + r * .6, below, "start"], [n.x - r * .6, below, "end"], [n.x + r * .6, above, "start"], [n.x - r * .6, above, "end"]
      ];
      let best = null;
      cands.forEach(([x, y, a], k) => {
        const rect = textRect(x, y, a, w, h);
        const c = cost(rect, i) + k * .6;
        if (!best || c < best.c) best = { x, y, a, rect, c };
      });
      placed.push(best.rect);
      labels[n.id] = { x: best.x, y: best.y, anchor: best.a, text, rect: best.rect };
    });
    const groupLabels = [];
    (d.groups || []).forEach(g => {
      if (!g.label) return;
      const text = tx(g.label), w = textWidth(text, GROUP_SIZE), h = GROUP_SIZE;
      const cands = [
        [g.x + 3, g.y + 6.3, "start"], [g.x + g.w - 3, g.y + 6.3, "end"],
        [g.x + 2, g.y - 1.4, "start"], [g.x + 3, g.y + g.h - 2, "start"], [g.x + 2, g.y + g.h + 5.6, "start"]
      ];
      let best = null;
      cands.forEach(([x, y, a], k) => {
        const rect = textRect(x, y, a, w, h);
        let c = cost(rect, -1) + k * .8;
        if (rect[2] > g.x + g.w + 1 && k < 2) c += 4;
        if (!best || c < best.c) best = { x, y, a, rect, c };
      });
      placed.push(best.rect);
      groupLabels.push({ g, x: best.x, y: best.y, anchor: best.a, text, rect: best.rect });
    });
    return { nodes, pairs, geos, labels, groupLabels, nodeRects, linePts, W, H };
  }

  // Count drawing problems with the same geometry the page uses (used by build/diagram_audit.js).
  function audit(d, tx = s => s) {
    if (!d || !d.nodes) return [];
    const L = layout(d, tx), probs = [];
    const texts = [...Object.entries(L.labels).map(([id, l]) => ({ name: "label '" + l.text + "'", r: l.rect, self: id })), ...L.groupLabels.map(l => ({ name: "box label '" + l.text + "'", r: l.rect, self: null }))];
    texts.forEach((t, ti) => {
      const r = t.r;
      if (r[0] < -.5 || r[1] < -.5 || r[2] > L.W + .5 || r[3] > L.H + .5) probs.push(["text-outside", t.name + " runs outside the drawing"]);
      d.nodes.forEach((m, i) => { if (m.id !== t.self && overlaps(r, L.nodeRects[i])) probs.push(["text-on-point", t.name + " covers point " + m.id]); });
      texts.forEach((u, ui) => { if (ui > ti && overlaps(r, u.r)) probs.push(["text-on-text", t.name + " overlaps " + u.name]); });
      L.geos.forEach(({ e, g }) => { if (g.pts.some(([x, y]) => inside(r, x, y))) probs.push(["text-on-line", t.name + " is crossed by line " + e.from + "->" + e.to]); });
    });
    L.geos.forEach(({ e, g }) => {
      d.nodes.forEach((m, i) => {
        if (m.id === e.from || m.id === e.to) return;
        if (g.pts.some(([x, y]) => inside(L.nodeRects[i], x, y))) probs.push(["line-through-point", "line " + e.from + "->" + e.to + " passes through point " + m.id]);
      });
    });
    return probs;
  }

  function render(d, opts = {}) {
    if (!d || !d.nodes) return "";
    const p = "dg" + (++uid), W = d.width || 200, H = d.height || 120, tx = opts.text || (s => s);
    const L = layout(d, tx);
    const halo = `stroke="var(--paper)" stroke-width="2.4" stroke-linejoin="round" paint-order="stroke"`;
    const groups = (d.groups || []).map(g => {
      const c = GROUP[g.kind] || "var(--line-strong)";
      return `<rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" rx="3" fill="none" stroke="${c}" stroke-width=".7" stroke-dasharray="2 2" opacity=".85"/>`;
    }).join("");
    const groupText = L.groupLabels.map(l => {
      const c = GROUP[l.g.kind] || "var(--line-strong)";
      return `<text x="${l.x}" y="${l.y}" text-anchor="${l.anchor}" font-family="${FONT}" font-size="${GROUP_SIZE}" fill="${c}" ${halo}>${esc(l.text)}</text>`;
    }).join("");
    const edges = L.geos.map(({ e, g: geo }) => {
      const st = EDGE[e.kind] || EDGE.choice, kind = EDGE[e.kind] ? e.kind : "choice";
      const dash = st.dash ? ` stroke-dasharray="${st.dash}"` : "";
      return `<g class="edge" data-e="${esc(e.from)}>${esc(e.to)}"><path d="${geo.d}" fill="none" stroke="${st.color}" stroke-width="${st.w}"${dash} marker-end="url(#${p}-${kind})"/>${glyph(st.glyph, geo.mx, geo.my, st.color)}</g>`;
    }).join("");
    const nodeSvg = d.nodes.map(n => {
      const hit = opts.interactive ? `<circle class="n-hit" cx="${n.x}" cy="${n.y}" r="${radius(n) + 5}" fill="transparent" data-n="${esc(n.id)}" tabindex="0" role="button" aria-label="${esc(opts.nodeLabel ? opts.nodeLabel(n) : n.id)}"/>` : "";
      return `<g class="node" data-n="${esc(n.id)}">${nodeShape(n)}${hit}</g>`;
    }).join("");
    const nodeText = Object.entries(L.labels).map(([id, l]) => `<text class="n-label" data-n="${esc(id)}" x="${l.x}" y="${l.y}" text-anchor="${l.anchor}" font-family="${FONT}" font-size="${LABEL_SIZE}" fill="var(--fg)" ${halo}>${esc(l.text)}</text>`).join("");
    const label = opts.label || "Diagram";
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(label)}"><defs>${markers(p)}</defs>${groups}${edges}${nodeSvg}${groupText}${nodeText}</svg>`;
  }

  function legendItems() {
    return {
      nodes: Object.keys(NODE).map(k => ({ kind: k, svg: `<svg width="28" height="28" viewBox="-10 -10 20 20" aria-hidden="true">${nodeShape({ x: 0, y: 0, kind: k })}</svg>` })),
      edges: Object.entries(EDGE).map(([k, s]) => ({ kind: k, svg: `<svg width="46" height="16" viewBox="0 0 30 10" aria-hidden="true"><line x1="1" y1="5" x2="29" y2="5" stroke="${s.color}" stroke-width="${s.w + .4}" ${s.dash ? `stroke-dasharray="${s.dash}"` : ""}/>${glyph(s.glyph, 15, 5, s.color)}</svg>` }))
    };
  }

  window.FGDiagram = { render, legendItems, layout, audit, NODE, EDGE };
})();
