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
      const r = radius(a);
      return { d: `M${a.x - 3},${a.y - r} C${a.x - 12},${a.y - r - 16} ${a.x + 12},${a.y - r - 16} ${a.x + 3},${a.y - r}`, mx: a.x, my: a.y - r - 12 };
    }
    const dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy) || 1, ux = dx / len, uy = dy / len;
    const ra = radius(a) + 1.2, rb = radius(b) + 2.2;
    let bend = st.curve || 0;
    if (pairCount > 1) bend = Math.max(bend, .18);
    if (e.bend !== undefined) bend = e.bend;
    const sx = a.x + ux * ra, sy = a.y + uy * ra, tx = b.x - ux * rb, ty = b.y - uy * rb;
    if (!bend) return { d: `M${sx},${sy} L${tx},${ty}`, mx: (sx + tx) / 2, my: (sy + ty) / 2 };
    const cx = (sx + tx) / 2 - uy * len * bend, cy = (sy + ty) / 2 + ux * len * bend;
    return { d: `M${sx},${sy} Q${cx},${cy} ${tx},${ty}`, mx: .25 * sx + .5 * cx + .25 * tx, my: .25 * sy + .5 * cy + .25 * ty };
  }

  function render(d, opts = {}) {
    if (!d || !d.nodes) return "";
    const p = "dg" + (++uid), W = d.width || 200, H = d.height || 120, tx = opts.text || (s => s);
    const nodes = Object.fromEntries(d.nodes.map(n => [n.id, n]));
    const pairs = {};
    (d.edges || []).forEach(e => { const k = [e.from, e.to].sort().join("|"); pairs[k] = (pairs[k] || 0) + 1; });
    const groups = (d.groups || []).map(g => {
      const c = GROUP[g.kind] || "var(--line-strong)";
      return `<rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" rx="3" fill="none" stroke="${c}" stroke-width=".7" stroke-dasharray="2 2" opacity=".85"/>` +
        (g.label ? `<text x="${g.x + 3}" y="${g.y + 6.5}" font-family="${FONT}" font-size="5" fill="${c}">${esc(tx(g.label))}</text>` : "");
    }).join("");
    const edges = (d.edges || []).map(e => {
      const st = EDGE[e.kind] || EDGE.choice, kind = EDGE[e.kind] ? e.kind : "choice";
      const geo = edgePath(e, nodes, pairs[[e.from, e.to].sort().join("|")]);
      if (!geo) return "";
      const dash = st.dash ? ` stroke-dasharray="${st.dash}"` : "";
      return `<g class="edge" data-e="${esc(e.from)}>${esc(e.to)}"><path d="${geo.d}" fill="none" stroke="${st.color}" stroke-width="${st.w}"${dash} marker-end="url(#${p}-${kind})"/>${glyph(st.glyph, geo.mx, geo.my, st.color)}</g>`;
    }).join("");
    const nodeSvg = d.nodes.map(n => {
      const lbl = n.label ? `<text x="${n.x}" y="${n.y + radius(n) + 6.5}" text-anchor="middle" font-family="${FONT}" font-size="5.2" fill="var(--muted)">${esc(tx(n.label))}</text>` : "";
      const hit = opts.interactive ? `<circle class="n-hit" cx="${n.x}" cy="${n.y}" r="${radius(n) + 5}" fill="transparent" data-n="${esc(n.id)}" tabindex="0" role="button" aria-label="${esc(opts.nodeLabel ? opts.nodeLabel(n) : n.id)}"/>` : "";
      return `<g class="node" data-n="${esc(n.id)}">${nodeShape(n)}${lbl}${hit}</g>`;
    }).join("");
    const label = opts.label || "Diagram";
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(label)}"><defs>${markers(p)}</defs>${groups}${edges}${nodeSvg}</svg>`;
  }

  function legendItems() {
    return {
      nodes: Object.keys(NODE).map(k => ({ kind: k, svg: `<svg width="28" height="28" viewBox="-10 -10 20 20" aria-hidden="true">${nodeShape({ x: 0, y: 0, kind: k })}</svg>` })),
      edges: Object.entries(EDGE).map(([k, s]) => ({ kind: k, svg: `<svg width="46" height="16" viewBox="0 0 30 10" aria-hidden="true"><line x1="1" y1="5" x2="29" y2="5" stroke="${s.color}" stroke-width="${s.w + .4}" ${s.dash ? `stroke-dasharray="${s.dash}"` : ""}/>${glyph(s.glyph, 15, 5, s.color)}</svg>` }))
    };
  }

  window.FGDiagram = { render, legendItems, NODE, EDGE };
})();
