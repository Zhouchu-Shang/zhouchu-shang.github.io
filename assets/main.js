(function () {
  "use strict";

  /* ---------------- language ---------------- */
  var KEY = "site-lang";
  var root = document.documentElement;

  function savedLang() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function saveLang(l) {
    try { localStorage.setItem(KEY, l); } catch (e) { /* storage unavailable */ }
  }
  function setLang(l) {
    root.setAttribute("data-lang", l);
    root.setAttribute("lang", l === "zh" ? "zh-CN" : "en");
    var b = document.body;
    var page = b && b.getAttribute(l === "zh" ? "data-title-zh" : "data-title-en");
    var name = l === "zh" ? "商周初" : "Zhouchu Shang";
    document.title = page ? page + " · " + name : name + (l === "zh" ? " · 量化研究" : " · Quantitative Research");
    renderChart();
  }

  var initial = savedLang() || ((navigator.language || "").toLowerCase().indexOf("zh") === 0 ? "zh" : "en");
  root.setAttribute("data-lang", initial);

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("lang-btn");
    if (btn) {
      btn.addEventListener("click", function () {
        var next = root.getAttribute("data-lang") === "zh" ? "en" : "zh";
        saveLang(next);
        setLang(next);
      });
    }
    var nav = document.querySelector(".nav");
    var menu = document.getElementById("menu-btn");
    if (nav && menu) {
      menu.addEventListener("click", function () {
        var open = nav.classList.toggle("open");
        menu.setAttribute("aria-expanded", open ? "true" : "false");
      });
      document.addEventListener("click", function (e) {
        if (!nav.contains(e.target)) { nav.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); }
      });
    }
    var y = document.getElementById("year");
    if (y) y.textContent = new Date().getFullYear();
    fillStats();
    setLang(root.getAttribute("data-lang"));
    var t;
    window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(renderChart, 120); });
    if (window.matchMedia) {
      var mq = window.matchMedia("(prefers-color-scheme: dark)");
      if (mq.addEventListener) mq.addEventListener("change", renderChart);
    }
  });

  /* ---------------- paper-trading stats ---------------- */
  function pct(x, digits) {
    if (x === null || x === undefined || isNaN(x)) return "–";
    var s = (x * 100).toFixed(digits === undefined ? 1 : digits) + "%";
    return x > 0 ? "+" + s : s.replace("-", "−");
  }

  function fillStats() {
    var D = window.NAV_DATA;
    if (!D) return;
    var s = D.stats;
    var set = function (id, text, sign) {
      var el = document.getElementById(id);
      if (!el) return;
      el.textContent = text;
      if (sign !== undefined) el.classList.add(sign >= 0 ? "pos" : "neg");
    };
    set("st-cum", pct(s.cum_return), s.cum_return);
    set("st-ann", pct(s.ann_return), s.ann_return);
    set("st-vol", pct(s.ann_vol).replace("+", ""));
    set("st-sharpe", s.sharpe === null ? "–" : s.sharpe.toFixed(2));
    set("st-mdd", pct(s.max_drawdown), -1);
    set("st-live", pct(s.live_return), s.live_return);
    document.querySelectorAll("[data-fill]").forEach(function (el) {
      var k = el.getAttribute("data-fill");
      if (s[k] !== undefined) el.textContent = s[k];
    });
  }

  /* ---------------- NAV chart (plain SVG) ---------------- */
  var SVGNS = "http://www.w3.org/2000/svg";
  function el(tag, attrs) {
    var n = document.createElementNS(SVGNS, tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    return n;
  }
  function cssVar(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  }

  function renderChart() {
    var box = document.getElementById("nav-chart");
    var D = window.NAV_DATA;
    if (!box || !D || !D.points.length) return;
    var zh = root.getAttribute("data-lang") === "zh";
    box.innerHTML = "";

    var W = box.clientWidth, H = box.clientHeight;
    if (!W || !H) return;
    var m = { t: 18, r: 12, b: 26, l: 44 };
    var iw = W - m.l - m.r, ih = H - m.t - m.b;

    var pts = D.points.map(function (p) { return { d: new Date(p[0] + "T00:00:00"), s: p[0], v: p[1] }; });
    var t0 = pts[0].d.getTime(), t1 = pts[pts.length - 1].d.getTime();
    var vmin = Infinity, vmax = -Infinity;
    pts.forEach(function (p) { vmin = Math.min(vmin, p.v); vmax = Math.max(vmax, p.v); });
    var pad = (vmax - vmin) * 0.12 || 0.01;
    vmin -= pad; vmax += pad;

    var x = function (t) { return m.l + (t - t0) / (t1 - t0 || 1) * iw; };
    var y = function (v) { return m.t + (1 - (v - vmin) / (vmax - vmin)) * ih; };

    var svg = el("svg", { viewBox: "0 0 " + W + " " + H, role: "img",
      "aria-label": zh ? "模拟盘净值曲线" : "Paper-trading NAV curve" });

    // y grid at round cumulative-return levels (about 4 ticks)
    var steps = [0.005, 0.01, 0.02, 0.025, 0.05, 0.1, 0.2, 0.25, 0.5];
    var stepV = steps[steps.length - 1];
    for (var si = 0; si < steps.length; si++) { if ((vmax - vmin) / steps[si] <= 5) { stepV = steps[si]; break; } }
    for (var r = Math.ceil((vmin - 1) / stepV) * stepV; r <= vmax - 1 + 1e-9; r += stepV) {
      var yy = y(1 + r);
      svg.appendChild(el("line", { x1: m.l, x2: W - m.r, y1: yy, y2: yy, "class": "grid" }));
      var lab = el("text", { x: m.l - 8, y: yy + 4, "text-anchor": "end", "class": "axis-label" });
      var rv = Math.round(r * 1000) / 10;
      lab.textContent = (rv > 0 ? "+" : "") + rv + "%";
      svg.appendChild(lab);
    }
    // zero line
    if (vmin < 1 && vmax > 1) {
      svg.appendChild(el("line", { x1: m.l, x2: W - m.r, y1: y(1), y2: y(1), stroke: cssVar("--faint"), "stroke-width": 1, opacity: 0.6 }));
    }

    // x labels: first day of every other month (every 3rd on narrow screens)
    var step = iw < 420 ? 3 : 2, seen = 0, lastMonth = -1;
    pts.forEach(function (p) {
      var mo = p.d.getMonth();
      if (mo === lastMonth) return;
      lastMonth = mo;
      if (seen++ % step !== 0) return;
      var tx = el("text", { x: x(p.d.getTime()), y: H - 6, "text-anchor": "middle", "class": "axis-label" });
      tx.textContent = zh ? (p.d.getFullYear() % 100) + "年" + (mo + 1) + "月"
        : p.d.toLocaleString("en-US", { month: "short" }) + " '" + String(p.d.getFullYear()).slice(2);
      svg.appendChild(tx);
    });

    // split into replay / live segments
    var liveT = new Date(D.stats.live_from + "T00:00:00").getTime();
    var path = function (arr) {
      return arr.map(function (p, k) { return (k ? "L" : "M") + x(p.d.getTime()).toFixed(1) + " " + y(p.v).toFixed(1); }).join(" ");
    };
    var rep = pts.filter(function (p) { return p.d.getTime() <= liveT; });
    var live = pts.filter(function (p) { return p.d.getTime() >= liveT; });
    svg.appendChild(el("path", { d: path(rep), fill: "none", stroke: cssVar("--chart-replay"), "stroke-width": 1.8, "stroke-linejoin": "round" }));
    if (live.length > 1) {
      svg.appendChild(el("path", { d: path(live), fill: "none", stroke: cssVar("--chart-live"), "stroke-width": 2.4, "stroke-linejoin": "round" }));
    }
    if (liveT > t0 && liveT <= t1) {
      var lx = x(liveT);
      svg.appendChild(el("line", { x1: lx, x2: lx, y1: m.t, y2: H - m.b, "class": "divider" }));
      var dl = el("text", { x: lx - 6, y: m.t + 2, "text-anchor": "end", "class": "divider-label" });
      dl.textContent = zh ? "实时模拟开始 →" : "live paper from →";
      svg.appendChild(dl);
    }

    // hover
    var dot = el("circle", { r: 4, fill: cssVar("--chart-live"), stroke: cssVar("--surface"), "stroke-width": 2, opacity: 0 });
    var guide = el("line", { y1: m.t, y2: H - m.b, stroke: cssVar("--faint"), "stroke-width": 1, opacity: 0 });
    svg.appendChild(guide); svg.appendChild(dot);
    var overlay = el("rect", { x: m.l, y: m.t, width: iw, height: ih, fill: "transparent" });
    svg.appendChild(overlay);
    box.appendChild(svg);

    var tip = document.createElement("div");
    tip.className = "tooltip";
    box.appendChild(tip);

    function move(clientX) {
      var r = box.getBoundingClientRect();
      var t = t0 + (clientX - r.left - m.l) / iw * (t1 - t0);
      var best = pts[0], bd = Infinity;
      pts.forEach(function (p) { var dd = Math.abs(p.d.getTime() - t); if (dd < bd) { bd = dd; best = p; } });
      var px = x(best.d.getTime()), py = y(best.v);
      dot.setAttribute("cx", px); dot.setAttribute("cy", py); dot.setAttribute("opacity", 1);
      dot.setAttribute("fill", best.d.getTime() >= liveT ? cssVar("--chart-live") : cssVar("--chart-replay"));
      guide.setAttribute("x1", px); guide.setAttribute("x2", px); guide.setAttribute("opacity", 0.5);
      var phase = best.d.getTime() > liveT ? (zh ? "实时模拟" : "live paper") : (zh ? "规则回放" : "replay");
      tip.innerHTML = best.s + " · " + phase + "<br><b>" + pct(best.v - 1, 2) + "</b>";
      tip.style.left = Math.min(Math.max(px, 70), W - 70) + "px";
      tip.style.top = (py - 10) + "px";
      tip.style.opacity = 1;
    }
    function hide() { tip.style.opacity = 0; dot.setAttribute("opacity", 0); guide.setAttribute("opacity", 0); }
    overlay.addEventListener("mousemove", function (e) { move(e.clientX); });
    overlay.addEventListener("mouseleave", hide);
    overlay.addEventListener("touchstart", function (e) { move(e.touches[0].clientX); }, { passive: true });
    overlay.addEventListener("touchmove", function (e) { move(e.touches[0].clientX); }, { passive: true });
    overlay.addEventListener("touchend", hide);
  }
})();
