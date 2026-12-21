/* Hathiyar X-Ray reel engine: deterministic renderer, one call per frame. */
(function () {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const FR = { x: 70, y: 590, w: 940, h: 640 };
  const $ = (s) => document.querySelector(s);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, u) => a + (b - a) * u;
  const E = {
    lin: (u) => u,
    out: (u) => 1 - Math.pow(1 - u, 3),
    in: (u) => u * u * u,
    io: (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2),
    back: (u) => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); },
  };
  let EP, TM, A = [], tracks = {}, pivots = {}, camMoves = [], cam0, hookEnd, subs = [], dur;

  function T(ref) {
    if (ref === undefined || ref === null) return 0;
    if (typeof ref === 'number') return ref;
    if (Array.isArray(ref)) return T(ref[0]) + (ref[1] || 0);
    const m = String(ref).match(/^(\w+?)(?:\.(start|end|mid))?(?:@([\d.]+))?$/);
    if (!m) throw new Error('bad time ref ' + ref);
    if (m[1] === 'END') return dur;
    const L = TM.lines[m[1]];
    if (!L) throw new Error('unknown line ' + m[1]);
    if (m[3] !== undefined) return L.start + parseFloat(m[3]) * (L.end - L.start);
    if (m[2] === 'end') return L.end;
    if (m[2] === 'mid') return (L.start + L.end) / 2;
    return L.start;
  }
  function env(t, a, b, fi, fo) {
    fi = fi === undefined ? 0.2 : fi; fo = fo === undefined ? 0.2 : fo;
    if (t < a || t > b + fo) return 0;
    const i = fi > 0 ? clamp((t - a) / fi, 0, 1) : 1;
    const o = t > b ? (fo > 0 ? 1 - clamp((t - b) / fo, 0, 1) : 0) : 1;
    return Math.min(i, o);
  }
  function el(tag, attrs, parent) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function div(cls, html, parent) {
    const d = document.createElement('div');
    if (cls) d.className = cls;
    if (html !== undefined) d.innerHTML = html;
    if (parent) parent.appendChild(d);
    return d;
  }
  function rng(seed) {
    let s = (seed * 2654435761) >>> 0 || 1;
    return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return (s % 1000003) / 1000003; };
  }
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  function rich(s) { return esc(s).replace(/\{([^}]*)\}/g, '<span class="hl">$1</span>'); }
  const hexColor = (c, dflt) => (typeof c === 'string' && /^#[0-9a-f]{3,8}$/i.test(c) ? c : dflt);
  const num = (v, lo, hi, dflt) => { const n = +v; return Number.isFinite(n) ? Math.min(hi, Math.max(lo, n)) : dflt; };

  // The diagram comes from the episode's own SVG file. Parse it strictly and drop anything active
  // (scripts, event handlers, outside links), so a bad SVG can't run code or reach out.
  const SVG_DROP = new Set(['script', 'foreignobject', 'iframe', 'object', 'embed', 'a', 'image', 'audio', 'video', 'style',
    'animate', 'set', 'animatemotion', 'animatetransform', 'animatecolor', 'discard', 'handler', 'listener']);
  function mountSvg(markup) {
    const doc = new DOMParser().parseFromString('<svg xmlns="' + NS + '">' + String(markup) + '</svg>', 'image/svg+xml');
    if (doc.getElementsByTagName('parsererror').length) throw new Error('episode SVG is not well-formed XML');
    const root = doc.documentElement;
    for (const n of Array.from(root.querySelectorAll('*'))) {
      if (n.namespaceURI !== NS || SVG_DROP.has(n.localName.toLowerCase())) { n.remove(); continue; }
      for (const at of Array.from(n.attributes)) {
        const nm = at.name.toLowerCase(), v = at.value.replace(/\s+/g, '').toLowerCase();
        const link = nm === 'href' || nm.endsWith(':href');
        if (nm.startsWith('on') || (link && !v.startsWith('#')) || /url\((?!['"]?#)/.test(v) || /javascript:|expression\(/.test(v)) n.removeAttribute(at.name);
      }
    }
    document.querySelector('#dia').replaceChildren(...Array.from(root.childNodes).map((c) => document.importNode(c, true)));
  }

  function camAt(t) {
    let cur = { x: cam0.x, y: cam0.y, s: cam0.s };
    for (const k of camMoves) {
      if (t <= k.a) break;
      const u = E[k.ease || 'io'](clamp((t - k.a) / k.dur, 0, 1));
      cur = { x: lerp(k.from.x, k.x, u), y: lerp(k.from.y, k.y, u), s: lerp(k.from.s, k.s, u) };
    }
    return cur;
  }
  function toScreen(p, c) {
    return { x: FR.x + FR.w / 2 + c.s * (p[0] - c.x), y: FR.y + FR.h / 2 + c.s * (p[1] - c.y) };
  }
  function trackVal(tr, t) {
    let v = tr.base;
    for (const m of tr.moves) {
      if (t <= m.a) break;
      const u = E[m.ease](clamp((t - m.a) / Math.max(m.dur, 1e-3), 0, 1));
      v = lerp(m.from, m.to, u);
    }
    return v;
  }

  function init() {
    EP = window.EP; TM = window.TM; dur = TM.duration;
    mountSvg(EP.svgMarkup);
    $('#series .s1').textContent = EP.series || 'बारूद से बुलेट तक';
    $('#series .s2').textContent = 'HATHIYAR X-RAY · EP ' + String(EP.ep).padStart(2, '0');
    $('#hook .k').innerHTML = rich(EP.hook.kicker);
    $('#hook .t').innerHTML = rich(EP.hook.title);
    $('#compact').innerHTML = (EP.compactKicker ? '<span class="k">' + rich(EP.compactKicker) + '</span>' : '') + rich(EP.compact);
    $('#ftag').textContent = EP.frameTag || '';
    $('#ftag2').textContent = EP.frameTag2 || '';
    $('#pill span').innerHTML = rich(EP.cover.pill);
    $('#eplbl').textContent = 'EP ' + String(EP.ep).padStart(2, '0') + ' / ' + (EP.total || 30) + ' · ' + EP.era;
    fitTitle(124);
    cam0 = EP.cam0 || { x: 470, y: 320, s: 1 };
    hookEnd = T(EP.hookUntil || 'l1.end') + 0.25;

    A = (EP.actions || []).map((a, i) => Object.assign({ _i: i }, a));
    for (const a of A) {
      a.a = T(a.at);
      if (a.until !== undefined) a.b = T(a.until);
    }
    // camera
    camMoves = A.filter((a) => a.t === 'cam').sort((p, q) => p.a - q.a);
    let prev = cam0;
    for (const k of camMoves) { k.dur = k.dur || 0.7; k.from = prev; prev = { x: k.x, y: k.y, s: k.s }; }
    // element tracks
    const key = (id, prop) => {
      const k = id + '|' + prop;
      if (!tracks[k]) tracks[k] = { id, prop, base: prop === 'sc' || prop === 'op' ? 1 : 0, moves: [] };
      return tracks[k];
    };
    for (const a of A.filter((x) => x.t === 'set')) { key(a.id, a.prop).base = a.v; if (a.pivot) pivots[a.id] = a.pivot; }
    for (const a of A.filter((x) => x.t === 'anim')) {
      key(a.id, a.prop).moves.push({ a: a.a, dur: a.dur === undefined ? 0.3 : a.dur, to: a.to, ease: a.ease || 'io' });
      if (a.pivot) pivots[a.id] = a.pivot;
    }
    for (const k in tracks) {
      const tr = tracks[k];
      tr.moves.sort((p, q) => p.a - q.a);
      let v = tr.base;
      for (const m of tr.moves) { m.from = v; v = m.to; }
      tr.node = document.getElementById(tr.id);
      if (!tr.node) console.log('missing anim target ' + tr.id);
    }
    const fxCam = $('#fxCam'), fxScreen = $('#fxScreen'), leaders = $('#leaders'), labels = $('#labels');
    for (const a of A) {
      const R = rng(a._i + 7);
      if (a.t === 'focus' || a.t === 'label') {
        if (a.t === 'focus') {
          a.circle = el('circle', { cx: a.x, cy: a.y, r: a.r || 30, fill: 'none', stroke: a.color === 'red' ? '#ff4d4d' : '#ffb31f',
            'stroke-width': 4, 'stroke-dasharray': '10 8', 'vector-effect': 'non-scaling-stroke', opacity: 0 }, fxCam);
        }
        if (a.label) {
          a.line = el('line', { stroke: a.color === 'red' ? '#ff4d4d' : '#5cd6ff', 'stroke-width': 2.5, opacity: 0 }, leaders);
          a.dot = el('circle', { r: 5, fill: a.color === 'red' ? '#ff4d4d' : '#5cd6ff', opacity: 0 }, leaders);
          a.lbl = div('lbl' + (['ora', 'red', 'green'].includes(a.color) ? ' ' + a.color : ''), rich(a.label) + (a.small ? '<small>' + esc(a.small) + '</small>' : ''), labels);
          a.lbl.style.opacity = 0;
        }
      } else if (a.t === 'sparks') {
        a.parts = [];
        const n = a.n || 24;
        for (let j = 0; j < n; j++) {
          const sp = a.spread || [200, 340];
          a.parts.push({ th: lerp(sp[0], sp[1], R()) * Math.PI / 180, v: lerp((a.speed || [120, 340])[0], (a.speed || [120, 340])[1], R()),
            life: (a.life || 0.7) * (0.55 + 0.45 * R()), hot: R() > 0.5,
            node: el('line', { stroke: R() > 0.5 ? '#fff1a8' : '#ffa21f', 'stroke-width': a.w || 3, 'stroke-linecap': 'round', opacity: 0 }, fxCam) });
        }
      } else if (a.t === 'flash') {
        a.node = el('circle', { cx: a.x, cy: a.y, r: 0, fill: 'url(#flashG)', opacity: 0 }, fxCam);
      } else if (a.t === 'travel') {
        a.node = el('circle', { r: a.r || 9, fill: 'url(#dotG)', opacity: 0 }, fxCam);
        let L = 0; a.segs = [];
        for (let j = 1; j < a.path.length; j++) {
          const d = Math.hypot(a.path[j][0] - a.path[j - 1][0], a.path[j][1] - a.path[j - 1][1]);
          a.segs.push({ p: a.path[j - 1], q: a.path[j], d, L0: L }); L += d;
        }
        a.L = L;
      } else if (a.t === 'muzzle') {
        const g = el('g', { opacity: 0 }, fxCam); a.node = g;
        a.petals = [-14, 0, 14].map((ang) => el('ellipse', { cx: 0, cy: 0, rx: 1, ry: 1, fill: 'url(#flameG)', transform: '' }, g));
        a.smoke = [];
        for (let j = 0; j < 7; j++) a.smoke.push({ vx: 40 + 120 * R(), vy: -10 - 45 * R(), r0: 8 + 10 * R(), node: el('circle', { r: 1, fill: '#9cb4ca', opacity: 0 }, fxCam) });
        a.bullet = el('line', { stroke: '#e9f6ff', 'stroke-width': 7, 'stroke-linecap': 'round', opacity: 0 }, fxCam);
      } else if (a.t === 'rain') {
        a.drops = [];
        for (let j = 0; j < 80; j++) a.drops.push({ x: R() * 1000, ph: R(), sp: 900 + 500 * R(), node: el('line', { stroke: '#9fd6ff', 'stroke-width': 2.2, opacity: 0, 'stroke-linecap': 'round' }, fxScreen) });
      } else if (a.t === 'qmark') {
        const g = el('g', { opacity: 0 }, fxCam); a.node = g;
        if (a.ring) a.ringNode = el('circle', { cx: a.rx || a.x, cy: a.ry || a.y, r: a.ring, fill: 'none', stroke: '#ffb31f', 'stroke-width': 4, 'stroke-dasharray': '10 9', 'vector-effect': 'non-scaling-stroke' }, g);
        const tx = el('text', { x: a.x, y: a.y, 'text-anchor': 'middle', 'dominant-baseline': 'middle', fill: '#ffb31f',
          style: 'font:800 ' + (a.size || 90) + 'px Baloo2;filter:drop-shadow(0 0 12px rgba(255,150,0,.8))' }, g);
        tx.textContent = '?';
      } else if (a.t === 'draw') {
        a.nodes = [];
        for (const id of a.ids) {
          const root = document.getElementById(id);
          if (!root) { console.log('missing draw target ' + id); continue; }
          const geo = root.matches('path,line,rect,circle,ellipse,polyline,polygon') ? [root] : Array.from(root.querySelectorAll('path,line,rect,circle,ellipse,polyline,polygon'));
          for (const n of geo) { let L = 400; try { L = n.getTotalLength(); } catch (e) {} a.nodes.push({ n, L }); }
        }
      } else if (a.t === 'spinring') {
        a.node = el('circle', { cx: a.x, cy: a.y, r: a.r, fill: 'none', stroke: hexColor(a.color, '#5cd6ff'), 'stroke-width': num(a.w, 0.5, 20, 3), 'stroke-dasharray': /^[\d. ]{1,40}$/.test(a.dash || '') ? a.dash : '14 10', 'vector-effect': 'non-scaling-stroke', opacity: 0 }, fxCam);
      }
    }
    // stamp / card / endcard content is set at render time (one at a time)
    // subtitles, split into short caption chunks
    const subOf = (l) => (EP.subLang === 'en' && l.sub_en ? l.sub_en : l.sub);
    const EN = EP.subLang === 'en';
    const CH = EN ? 14 : 19;
    // English chunks are measured in the real subtitle font so they never wrap to a second line
    let wid = () => 0;
    const MAXW = 900;
    if (EN) {
      const meas = document.createElement('span');
      meas.style.cssText = "position:absolute;left:-9999px;top:0;visibility:hidden;white-space:nowrap;font:800 76px/1.25 'Mukta'";
      document.body.appendChild(meas);
      wid = (ws) => { meas.textContent = ws.map((t) => t.w).join(' '); return meas.getBoundingClientRect().width; };
    }
    const sameGrp = (a, b) => !!(a && b && a.grp !== undefined && a.grp === b.grp);
    subs = EP.lines.filter((l) => subOf(l)).map((l) => {
      const L = TM.lines[l.id];
      const toks = [];
      const re = /\{([^}]*)\}|(\S+)/g; let m, g = 0;
      const text = subOf(l);
      while ((m = re.exec(text))) {
        if (m[1] !== undefined) { g++; for (const w of m[1].split(/\s+/)) if (w) toks.push(EN ? { w, hl: true, grp: g } : { w, hl: true }); }
        else if (/^[\u0964,!?….:;]+$/.test(m[2]) && toks.length) toks[toks.length - 1].w += m[2];
        else toks.push({ w: m[2], hl: false });
      }
      const weights = toks.map((tk) => tk.w.replace(/[^\p{L}\p{N}]/gu, '').length + 2);
      const tot = weights.reduce((p, q) => p + q, 0);
      let c = 0;
      toks.forEach((tk, i) => { tk.at = L.start + (c / tot) * (L.end - L.start) * 0.93; c += weights[i]; });
      if (EN) {
        // a {highlighted phrase} stays on one screen, unless it is too wide to share a line
        const byGrp = {};
        toks.forEach((tk) => { if (tk.grp !== undefined) (byGrp[tk.grp] = byGrp[tk.grp] || []).push(tk); });
        for (const k in byGrp) if (wid(byGrp[k]) > MAXW * 0.75) byGrp[k].forEach((tk) => { delete tk.grp; });
      }
      const punctRe = EN ? /[,…।!?:;]$/ : /[,…।!?]$/;
      const chunks = []; let cur = [], len = 0;
      toks.forEach((tk, i) => {
        if (EN && cur.length && !sameGrp(cur[cur.length - 1], tk)) {
          let j = i + 1; while (j < toks.length && sameGrp(toks[j - 1], toks[j])) j++;
          if (wid(cur.concat(toks.slice(i, j))) > MAXW) { chunks.push(cur); cur = []; len = 0; }
        }
        cur.push(tk); len += tk.w.length + 1;
        if (sameGrp(tk, toks[i + 1])) return;
        const punct = punctRe.test(tk.w);
        const rest = toks.slice(i + 1);
        const restLen = rest.reduce((p, q) => p + q.w.length + 1, 0);
        // English: a short tail that still fits stays on this screen instead of flashing alone
        if (EN && restLen <= 12 && wid(cur.concat(rest)) <= MAXW) return;
        if ((len >= CH || (punct && cur.length >= 2)) && restLen > 4) { chunks.push(cur); cur = []; len = 0; }
      });
      if (cur.length) chunks.push(cur);
      chunks.forEach((ch) => { ch.start = ch[0].at; });
      return { id: l.id, start: L.start, end: L.end, toks, chunks };
    });
    subs.forEach((s, i) => {
      s.until = i + 1 < subs.length ? subs[i + 1].start - 0.02 : dur;
      s.chunks.forEach((ch, j) => { ch.until = j + 1 < s.chunks.length ? s.chunks[j + 1].start - 0.01 : s.until; });
    });
    window.__ready = true;
  }

  let curSub = null, curStamp = null, curCard = null, curEnd = null;
  function setSub(s) {
    const box = $('#sub');
    if (curSub === s) return;
    curSub = s; box.innerHTML = '';
    if (!s) return;
    s.forEach((tk) => { tk.node = div('w' + (tk.hl ? ' hl' : ''), esc(tk.w), box); box.appendChild(document.createTextNode(' ')); });
  }

  function render(t) {
    const c = camAt(t);
    $('#cam').setAttribute('transform', `translate(${FR.w / 2} ${FR.h / 2}) scale(${c.s}) translate(${-c.x} ${-c.y})`);
    // element tracks
    const per = {};
    for (const k in tracks) { const tr = tracks[k]; if (!tr.node) continue; (per[tr.id] = per[tr.id] || { node: tr.node })[tr.prop] = trackVal(tr, t); }
    for (const id in per) {
      const p = per[id], pv = pivots[id] || [0, 0];
      const rot = p.rot || 0, tx = p.tx || 0, ty = p.ty || 0, sc = p.sc === undefined ? 1 : p.sc;
      p.node.setAttribute('transform', `translate(${tx} ${ty}) rotate(${rot} ${pv[0]} ${pv[1]}) translate(${pv[0]} ${pv[1]}) scale(${sc}) translate(${-pv[0]} ${-pv[1]})`);
      if (p.op !== undefined) p.node.setAttribute('opacity', clamp(p.op, 0, 1));
    }
    // hot classes
    for (const a of A) if (a.t === 'hot') { const n = document.getElementById(a.id); if (n) n.classList.toggle('hot', t >= a.a && t <= a.b); }
    // scan bar
    const sb = $('#scanbar'); const per2 = 3.2; const ph = (t % per2) / per2;
    sb.setAttribute('y', -140 + ph * (FR.h + 140));
    // fx
    let shake = 0, dimv = 0;
    for (const a of A) {
      const tau = t - a.a;
      if (a.t === 'focus' || a.t === 'label') {
        const o = env(t, a.a, a.b, 0.18, 0.18);
        if (a.circle) {
          a.circle.setAttribute('opacity', o);
          a.circle.setAttribute('stroke-dashoffset', -t * 30);
          a.circle.setAttribute('r', (a.r || 30) * (1 + 0.25 * (1 - E.out(clamp(tau / 0.3, 0, 1)))));
        }
        if (a.lbl) {
          const p = toScreen([a.x, a.y], c);
          const rr = (a.t === 'focus' ? (a.r || 30) * c.s : 6);
          const side = a.side || 'top', off = a.off || 0;
          let lx = p.x, ly = p.y;
          if (side === 'top') ly = p.y - rr - 70 - off; else if (side === 'bottom') ly = p.y + rr + 70 + off;
          else if (side === 'left') { lx = p.x - rr - 40 - off; } else { lx = p.x + rr + 40 + off; }
          if (a.dx) lx += a.dx; if (a.dy) ly += a.dy;
          const wbox = a.lbl.offsetWidth, hbox = a.lbl.offsetHeight;
          if (side === 'left') lx -= wbox / 2; if (side === 'right') lx += wbox / 2;
          lx = clamp(lx, 40 + wbox / 2, 1040 - wbox / 2);
          a.lbl.style.left = lx + 'px'; a.lbl.style.top = ly + 'px'; a.lbl.style.opacity = o;
          a.lbl.style.transform = `translate(-50%,-50%) scale(${0.9 + 0.1 * E.back(clamp(tau / 0.3, 0, 1))})`;
          // leader from circle edge to label edge
          const dx = lx - p.x, dy = ly - p.y, d = Math.hypot(dx, dy) || 1;
          const sx = p.x + (dx / d) * rr, sy = p.y + (dy / d) * rr;
          const ex = lx - (dx / d) * Math.min(wbox / 2, Math.abs(dx) > Math.abs(dy) ? wbox / 2 : 999), ey = ly - (dy / d) * Math.min(hbox / 2 + 4, 999);
          a.line.setAttribute('x1', sx); a.line.setAttribute('y1', sy); a.line.setAttribute('x2', ex); a.line.setAttribute('y2', ey);
          a.line.setAttribute('opacity', o * 0.9);
          a.dot.setAttribute('cx', p.x); a.dot.setAttribute('cy', p.y); a.dot.setAttribute('opacity', a.t === 'label' ? o : 0);
        }
      } else if (a.t === 'sparks') {
        for (const s of a.parts) {
          const u = tau;
          if (u < 0 || u > s.life) { s.node.setAttribute('opacity', 0); continue; }
          const g = a.g === undefined ? 700 : a.g;
          const pos = (q) => [a.x + s.v * Math.cos(s.th) * q, a.y + s.v * Math.sin(s.th) * q + 0.5 * g * q * q];
          const p1 = pos(u), p0 = pos(Math.max(0, u - 0.04));
          s.node.setAttribute('x1', p0[0]); s.node.setAttribute('y1', p0[1]); s.node.setAttribute('x2', p1[0]); s.node.setAttribute('y2', p1[1]);
          s.node.setAttribute('opacity', 1 - u / s.life);
        }
      } else if (a.t === 'flash') {
        const D = a.dur || 0.45;
        if (tau < 0 || tau > D) { a.node.setAttribute('opacity', 0); continue; }
        a.node.setAttribute('r', (a.r || 40) * E.out(clamp(tau / 0.12, 0, 1)));
        a.node.setAttribute('opacity', tau < 0.12 ? 1 : 1 - (tau - 0.12) / (D - 0.12));
      } else if (a.t === 'travel') {
        const D = a.dur || 0.5;
        if (tau < 0 || tau > D + 0.08) { a.node.setAttribute('opacity', 0); continue; }
        const dist = a.L * E[a.ease || 'in'](clamp(tau / D, 0, 1));
        let seg = a.segs[a.segs.length - 1];
        for (const sg of a.segs) if (dist <= sg.L0 + sg.d) { seg = sg; break; }
        const u = seg.d ? (dist - seg.L0) / seg.d : 1;
        a.node.setAttribute('cx', lerp(seg.p[0], seg.q[0], u)); a.node.setAttribute('cy', lerp(seg.p[1], seg.q[1], u));
        a.node.setAttribute('opacity', 1);
      } else if (a.t === 'muzzle') {
        const sz = a.size || 1, dir = a.dir || 0;
        if (tau < 0 || tau > 1.8) { a.node.setAttribute('opacity', 0); a.bullet.setAttribute('opacity', 0); a.smoke.forEach((s) => s.node.setAttribute('opacity', 0)); continue; }
        const f = tau < 0.05 ? tau / 0.05 : Math.max(0, 1 - (tau - 0.05) / (a.hold || 0.3));
        a.node.setAttribute('opacity', f > 0 ? 1 : 0);
        a.petals.forEach((pe, j) => {
          const ang = dir + [-14, 0, 14][j];
          const rx = (j === 1 ? 95 : 62) * sz * f, ry = (j === 1 ? 30 : 20) * sz * f;
          pe.setAttribute('rx', Math.max(rx, 0.01)); pe.setAttribute('ry', Math.max(ry, 0.01));
          pe.setAttribute('transform', `translate(${a.x} ${a.y}) rotate(${ang}) translate(${rx * 0.92} 0)`);
        });
        a.smoke.forEach((s) => {
          const u = tau - 0.05;
          if (u < 0) { s.node.setAttribute('opacity', 0); return; }
          s.node.setAttribute('cx', a.x + s.vx * u * Math.cos(dir * Math.PI / 180) + 20);
          s.node.setAttribute('cy', a.y + s.vy * u);
          s.node.setAttribute('r', (s.r0 + 46 * u) * sz);
          s.node.setAttribute('opacity', Math.max(0, 0.32 * (1 - u / 1.7)));
        });
        if (tau < 0.12) {
          const bx = a.x + 2600 * tau;
          a.bullet.setAttribute('x1', bx - 60); a.bullet.setAttribute('x2', bx); a.bullet.setAttribute('y1', a.y); a.bullet.setAttribute('y2', a.y);
          a.bullet.setAttribute('opacity', 1);
        } else a.bullet.setAttribute('opacity', 0);
        if (a.shake !== false && tau < 0.45) shake += 14 * Math.exp(-tau * 9) * Math.sin(tau * 95);
      } else if (a.t === 'rain') {
        const o = env(t, a.a, a.b, 0.3, 0.3);
        a.drops.forEach((d) => {
          const yy = ((t * d.sp + d.ph * 760) % 760) - 60, xx = (d.x + yy * 0.25) % 980 - 20;
          d.node.setAttribute('x1', xx); d.node.setAttribute('y1', yy); d.node.setAttribute('x2', xx - 9); d.node.setAttribute('y2', yy - 36);
          d.node.setAttribute('opacity', o * 0.75);
        });
      } else if (a.t === 'qmark') {
        const o = env(t, a.a, a.b, a.fi === undefined ? 0 : a.fi, 0.25);
        a.node.setAttribute('opacity', o * (0.88 + 0.12 * Math.sin(t * 9)));
        if (a.ringNode) a.ringNode.setAttribute('stroke-dashoffset', -t * 30);
      } else if (a.t === 'draw') {
        const u = E.io(clamp(tau / (a.dur || 1), 0, 1));
        for (const nd of a.nodes) {
          if (tau < 0) { nd.n.style.strokeDasharray = nd.L; nd.n.style.strokeDashoffset = nd.L; nd.n.style.fillOpacity = 0; }
          else if (u < 1) { nd.n.style.strokeDasharray = nd.L; nd.n.style.strokeDashoffset = nd.L * (1 - u); nd.n.style.fillOpacity = u; }
          else { nd.n.style.strokeDasharray = ''; nd.n.style.strokeDashoffset = ''; nd.n.style.fillOpacity = ''; }
        }
      } else if (a.t === 'spinring') {
        const o = env(t, a.a, a.b, 0.2, 0.2);
        a.node.setAttribute('opacity', o); a.node.setAttribute('stroke-dashoffset', -t * (a.speed || 60));
      }
    }
    // stamp / card / endcard (one each at a time)
    const st = A.find((a) => a.t === 'stamp' && t >= a.a && t <= a.b + 0.25);
    const stampBox = $('#stamp');
    if (st !== curStamp) {
      curStamp = st;
      stampBox.innerHTML = st ? '<div class="big"' + (st.bigSize ? ' style="font-size:' + Math.round(num(st.bigSize, 40, 220, 150)) + 'px"' : '') + '>' + rich(st.text) + '</div>' + (st.sub ? '<div class="sm">' + rich(st.sub) + '</div>' : '') + (st.mono ? '<div class="mono">' + esc(st.mono) + '</div>' : '') : '';
    }
    if (st) {
      const o = env(t, st.a, st.b, 0.15, 0.25); const u = clamp((t - st.a) / 0.35, 0, 1);
      stampBox.style.opacity = o; stampBox.style.transform = `scale(${0.82 + 0.18 * E.back(u)})`; dimv = Math.max(dimv, 0.78 * o);
    } else stampBox.style.opacity = 0;
    const cd = A.find((a) => a.t === 'card' && t >= a.a && t <= a.b + 0.25);
    const cardBox = $('#card');
    if (cd !== curCard) {
      curCard = cd; cardBox.innerHTML = '';
      if (cd) {
        if (cd.title) div('ct', esc(cd.title), cardBox);
        cd.rowNodes = cd.rows.map((r) => div('row' + (r.win ? ' win' : ''), '<div class="ic ' + (['x', 'ok', 'n'].includes(r.icon) ? r.icon : 'n') + '">' + (r.icon === 'x' ? '✕' : r.icon === 'ok' ? '✓' : esc(r.n || '')) + '</div><div class="tx">' + rich(r.text) + '</div>' + (r.tag ? '<div class="tg">' + esc(r.tag) + '</div>' : ''), cardBox));
        if (cd.top) cardBox.style.top = num(cd.top, 0, 1800, 600) + 'px'; else cardBox.style.top = '';
      }
    }
    if (cd) {
      const o = env(t, cd.a, cd.b, 0.15, 0.25); cardBox.style.opacity = o; dimv = Math.max(dimv, 0.85 * o);
      cd.rowNodes.forEach((rn, i) => {
        const ra = cd.a + (cd.rows[i].at !== undefined ? T(cd.rows[i].at) - cd.a : i * (cd.stagger || 0.4));
        const u = clamp((t - ra) / 0.25, 0, 1);
        rn.style.opacity = u; rn.style.transform = `translateX(${(1 - E.out(u)) * -40}px)`;
      });
    } else cardBox.style.opacity = 0;
    const ec = A.find((a) => a.t === 'endcard' && t >= a.a);
    const endBox = $('#endc');
    if (ec !== curEnd) {
      curEnd = ec;
      endBox.innerHTML = ec ? '<div class="e1">' + esc(ec.kicker || ('अगला एपिसोड · EP ' + String(EP.ep + 1).padStart(2, '0'))) + '</div><div class="e2">' + rich(ec.title) + '</div><div class="e3">' + esc(ec.when || 'कल शाम 7:30') + '</div>' : '';
    }
    if (ec) {
      const u = clamp((t - ec.a) / 0.4, 0, 1); endBox.style.opacity = u; endBox.style.transform = `scale(${0.9 + 0.1 * E.back(u)})`; dimv = Math.max(dimv, 0.82 * u);
    } else endBox.style.opacity = 0;
    $('#dim').setAttribute('opacity', dimv);
    // hook / compact header
    const ho = t <= hookEnd ? 1 : Math.max(0, 1 - (t - hookEnd) / 0.3);
    $('#hook').style.opacity = ho; $('#hook').style.transform = `translateY(${(1 - ho) * -30}px)`;
    const co = clamp((t - hookEnd - 0.1) / 0.3, 0, 1);
    $('#compact').style.opacity = co;
    // subtitles (one chunk at a time, spoken words light up)
    let s = null;
    for (const x of subs) if (t >= x.start - 0.03 && t <= x.until) s = x;
    let ch = null;
    if (s) { ch = s.chunks[0]; for (const k of s.chunks) if (t >= k.start - 0.02) ch = k; }
    setSub(ch);
    if (ch) {
      let last = null;
      ch.forEach((tk) => { if (t >= tk.at - 0.02) last = tk; });
      ch.forEach((tk) => {
        const on = t >= tk.at - 0.02;
        tk.node.style.opacity = on ? 1 : 0.42;
        const isCur = tk === last && t < tk.at + 0.5;
        tk.node.classList.toggle('cur', isCur);
        const u = tk === last ? clamp((t - tk.at) / 0.14, 0, 1) : 1;
        tk.node.style.transform = `scale(${1 + 0.12 * (1 - u)})`;
      });
    }
    $('#shake').style.transform = shake ? `translate(${shake * 0.6}px, ${shake}px)` : '';
  }

  function fitTitle(max) {
    const te = $('#hook .t'); let f = max; te.style.whiteSpace = 'nowrap'; te.style.display = 'inline-block'; te.style.fontSize = f + 'px';
    while (te.offsetWidth > 1010 && f > 84) { f -= 3; te.style.fontSize = f + 'px'; }
  }
  function cover() {
    document.body.classList.add('cover');
    if (EP.cover.kicker) $('#hook .k').innerHTML = rich(EP.cover.kicker);
    if (EP.cover.title) $('#hook .t').innerHTML = rich(EP.cover.title);
    fitTitle(150);
    hookEnd = 1e9;
    render(EP.coverT === undefined ? 0.6 : EP.coverT);
    $('#sub').innerHTML = '';
    $('#labels').style.display = 'none';
    $('#leaders').style.display = 'none';
    $('#shake').style.transform = 'translateY(96px)';
  }

  window.HX = { init, render, cover, T: (r) => T(r), events: () => A.map((a) => ({ t: a.t, a: a.a, b: a.b, n: a.n, size: a.size, dur: a.dur, id: a.id, prop: a.prop, to: a.to })) };
})();
