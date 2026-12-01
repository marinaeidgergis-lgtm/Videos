// Shared drawing helpers, inlined into every scene by tools/build.py.
// Everything is seeded, so every render draws the same picture.
const NS = "http://www.w3.org/2000/svg";
const $ = (s) => document.querySelector(s);
function rng(seed) {
  let s = (seed * 2654435761) >>> 0 || 1;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}
function el(parent, tag, attrs, text) {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (text != null) e.textContent = text;
  if (parent) parent.appendChild(e);
  return e;
}
// Fire / candle flicker: a chain of short opacity tweens drawn from a seeded stream.
function flicker(tl, target, t0, t1, seed, lo, hi, step) {
  const r = rng(seed);
  step = step || 0.11;
  for (let t = t0; t < t1; t += step * (0.6 + r() * 0.8)) {
    tl.to(target, { opacity: lo + (hi - lo) * r(), duration: step * 0.9, ease: "sine.inOut" }, t);
  }
}
function stars(g, n, seed, maxY) {
  const r = rng(seed);
  for (let i = 0; i < n; i++)
    el(g, "circle", { cx: r() * 1920, cy: r() * maxY, r: 0.6 + r() * 1.5, fill: "#cfd9ee", opacity: 0.12 + r() * 0.5 });
}
function glow(g, cx, cy, r, grad, op) {
  return el(g, "circle", { cx, cy, r, fill: `url(#${P}-${grad || "warm"})`, opacity: op == null ? 1 : op });
}
// A rolling snowbank from x0..x1 whose top sits near y.
function snowbank(g, y, amp, seed, fill, rim) {
  const r = rng(seed);
  let d = `M-40,1120 L-40,${y}`;
  for (let x = -40; x <= 1960; x += 160) {
    const y2 = y + (r() - 0.5) * amp;
    d += ` Q${x + 80},${y2 - amp * 0.4} ${x + 160},${y2}`;
  }
  d += " L1960,1120 Z";
  el(g, "path", { d, fill });
  if (rim) el(g, "path", { d: d.replace(/L1960,1120 Z$/, "").replace(/^M-40,1120 L/, "M"), fill: "none", stroke: rim, "stroke-width": 3, opacity: 0.55 });
}
// Snow-roofed cottage. Returns window centres so the caller can hang glows on them.
function house(g, o) {
  const { x, y, w, h } = o;
  const rh = o.roof || w * 0.5;
  const hg = el(g, "g", {});
  const wins = [];
  if (o.chim) {
    el(hg, "rect", { x: x + w * 0.66, y: y - h - rh * 0.85, width: w * 0.11, height: rh * 0.7, fill: "#141b2b" });
    el(hg, "rect", { x: x + w * 0.64, y: y - h - rh * 0.9, width: w * 0.15, height: 11, rx: 5.5, fill: "#a9bbd6" });
  }
  el(hg, "rect", { x, y: y - h, width: w, height: h, fill: o.wall || "#1c2438" });
  el(hg, "rect", { x: x + w * 0.6, y: y - h, width: w * 0.4, height: h, fill: "#000", opacity: 0.28 });
  el(hg, "path", { d: `M${x - w * 0.09},${y - h + 2} L${x + w / 2},${y - h - rh} L${x + w * 1.09},${y - h + 2} Z`, fill: "#0f1626" });
  el(hg, "path", {
    d: `M${x - w * 0.12},${y - h + 6} L${x + w / 2},${y - h - rh - 8} L${x + w * 1.12},${y - h + 6}
        Q${x + w * 1.0},${y - h + 2} ${x + w * 0.96},${y - h - 4}
        Q${x + w * 0.75},${y - h - rh * 0.45} ${x + w / 2},${y - h - rh + 18}
        Q${x + w * 0.25},${y - h - rh * 0.45} ${x + w * 0.04},${y - h - 4}
        Q${x},${y - h + 2} ${x - w * 0.12},${y - h + 6} Z`,
    fill: `url(#${P}-snowcap)`,
  });
  (o.win || []).forEach(([dx, dy, ww, wh, lit]) => {
    const wx = x + dx, wy = y - h + dy;
    el(hg, "rect", { x: wx - 4, y: wy - 4, width: ww + 8, height: wh + 8, fill: "#0a0e18" });
    el(hg, "rect", { x: wx, y: wy, width: ww, height: wh, fill: lit ? `url(#${P}-pane)` : "#0d1424" });
    el(hg, "path", { d: `M${wx + ww / 2},${wy} V${wy + wh} M${wx},${wy + wh * 0.45} H${wx + ww}`, stroke: "#2a1608", "stroke-width": 4 });
    el(hg, "rect", { x: wx - 7, y: wy + wh + 2, width: ww + 14, height: 7, rx: 3.5, fill: "#9fb2cf" });
    if (lit) wins.push({ cx: wx + ww / 2, cy: wy + wh / 2, w: ww, h: wh });
  });
  if (o.door) {
    const [dx, dw, dh, lit] = o.door;
    el(hg, "path", { d: `M${x + dx},${y} V${y - dh + dw / 2} A${dw / 2},${dw / 2} 0 0 1 ${x + dx + dw},${y - dh + dw / 2} V${y} Z`, fill: lit ? `url(#${P}-pane)` : "#0b0f1a" });
    if (lit) wins.push({ cx: x + dx + dw / 2, cy: y - dh / 2, w: dw, h: dh, door: true });
  }
  return { g: hg, wins, chimney: o.chim ? { x: x + w * 0.715, y: y - h - rh * 0.9 } : null };
}
// Hooded, cloaked walker in profile facing right. Origin at the feet.
function cloaked(g, x, y, s, fill, rim) {
  const fg = el(g, "g", { transform: `translate(${x},${y}) scale(${s})` });
  const body = "M-58,0 C-66,-110 -70,-205 -52,-282 C-44,-330 -30,-366 -6,-384 C12,-396 34,-392 46,-376 C60,-356 62,-326 54,-298 C70,-226 74,-118 66,0 Z";
  el(fg, "path", { d: body, fill });
  if (rim) el(fg, "path", { d: "M54,-298 C70,-226 74,-118 66,0", fill: "none", stroke: rim, "stroke-width": 5, "stroke-linecap": "round", opacity: 0.85 });
  if (rim) el(fg, "path", { d: "M-6,-384 C12,-396 34,-392 46,-376 C60,-356 62,-326 54,-298", fill: "none", stroke: rim, "stroke-width": 4, opacity: 0.6 });
  return fg;
}
// Bishop with mitre and crozier, facing the viewer. Origin at the feet.
function bishop(g, x, y, s, robe, rim) {
  const bg = el(g, "g", { transform: `translate(${x},${y}) scale(${s})` });
  el(bg, "path", { d: "M138,0 L138,-420", stroke: "#3b2a14", "stroke-width": 9 });
  el(bg, "path", { d: "M138,-418 C138,-470 196,-474 196,-436 C196,-408 164,-406 162,-428", fill: "none", stroke: "#c8953e", "stroke-width": 10, "stroke-linecap": "round" });
  el(bg, "path", { d: "M-100,0 L-66,-250 Q-60,-300 -30,-312 L30,-312 Q60,-300 66,-250 L100,0 Z", fill: robe });
  el(bg, "path", { d: "M-20,-310 L-28,0 L28,0 L20,-310 Z", fill: "#c8953e", opacity: 0.55 });
  el(bg, "path", { d: "M66,-250 Q94,-200 128,-190 L136,-172 Q86,-168 56,-210 Z", fill: robe });
  el(bg, "circle", { cx: 0, cy: -338, r: 30, fill: "#2a1d18" });
  el(bg, "path", { d: "M-26,-334 Q0,-262 26,-334 Q0,-320 -26,-334 Z", fill: "#d9d4cc" });
  el(bg, "path", { d: "M-28,-358 L-24,-424 L0,-452 L24,-424 L28,-358 Z", fill: "#e9dcc0" });
  el(bg, "path", { d: "M0,-452 V-358 M-26,-372 H26", stroke: "#c8953e", "stroke-width": 5 });
  if (rim) el(bg, "path", { d: "M66,-250 L100,0 M30,-312 Q60,-300 66,-250", fill: "none", stroke: rim, "stroke-width": 5, opacity: 0.8 });
  return bg;
}
// Rising chimney smoke: puffs drift up and fade, looped a fixed number of times.
function smoke(tl, g, x, y, seed, D) {
  const r = rng(seed);
  for (let i = 0; i < 9; i++) {
    const p = el(g, "circle", { cx: x, cy: y, r: 16 + r() * 14, fill: "#7d8aa3", opacity: 0 });
    const period = 6 + r() * 2;
    for (let t = (i / 9) * period; t < D; t += period) {
      tl.fromTo(p, { attr: { cx: x, cy: y }, scale: 0.6, transformOrigin: "50% 50%" },
        { attr: { cx: x + 40 + r() * 60, cy: y - 240 - r() * 80 }, scale: 2.4, duration: period, ease: "none" }, t);
      tl.fromTo(p, { opacity: 0 }, { opacity: 0.2, duration: period * 0.25, ease: "sine.out" }, t);
      tl.to(p, { opacity: 0, duration: period * 0.7, ease: "sine.in" }, t + period * 0.3);
    }
  }
}
// The scene's dip from and to black, and its slow camera move.
function frame(tl, D, cam, from, to) {
  tl.fromTo(`#${P}-fade`, { opacity: 0 }, { opacity: 1, duration: 0.9, ease: "sine.out" }, 0);
  tl.to(`#${P}-fade`, { opacity: 0, duration: 0.8, ease: "sine.in" }, D - 0.85);
  if (cam) tl.fromTo(cam, from, Object.assign({ duration: D, ease: "sine.inOut" }, to), 0);
}
// Chapter caption: letters spread in, then fade before the scene ends.
function caption(tl, sel, t, D) {
  tl.fromTo(sel, { opacity: 0, y: 12, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 1.6, ease: "power2.out" }, t);
  tl.to(sel, { opacity: 0, duration: 0.8, ease: "sine.in" }, D - 1.9);
}
