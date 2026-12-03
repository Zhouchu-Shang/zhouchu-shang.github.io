(function () {
  "use strict";
  var D = window.LIVE_STRATEGY;
  if (!D || !D.compare) return;
  var C = D.compare;
  var liveStart = document.body.getAttribute("data-live-start") || C.start;
  var root = document.documentElement;
  var SVGNS = "http://www.w3.org/2000/svg";

  function el(tag, a) { var n = document.createElementNS(SVGNS, tag); for (var k in a) n.setAttribute(k, a[k]); return n; }
  function css(n) { return getComputedStyle(root).getPropertyValue(n).trim(); }
  function pct(x, d) { var s = (x * 100).toFixed(d === undefined ? 1 : d) + "%"; return x > 0 ? "+" + s : s.replace("-", "−"); }
  function pp(x) { var s = (x * 100).toFixed(1); return (x > 0 ? "+" : x < 0 ? "−" : "") + s.replace("-", "") ; }
  function zh() { return root.getAttribute("data-lang") === "zh"; }

  function rmb(x, sign) {
    var s = Math.round(Math.abs(x)).toLocaleString("en-US");
    return sign ? (x > 0 ? "+" : x < 0 ? "−" : "") + s : s;
  }

  function fill() {
    // wording follows the data: backtest/model labels until real trade records replace them
    var H = D.holdings || {};
    document.querySelectorAll("[data-kind]").forEach(function (e) {
      e.style.display = e.getAttribute("data-kind") === C.kind ? "" : "none";
    });
    document.querySelectorAll("[data-hkind]").forEach(function (e) {
      e.style.display = e.getAttribute("data-hkind") === H.kind ? "" : "none";
    });
    var set = function (id, txt, sign) {
      var e = document.getElementById(id); if (!e) return;
      e.textContent = txt; e.classList.remove("pos", "neg");
      if (sign !== undefined) e.classList.add(sign >= 0 ? "pos" : "neg");
    };
    set("cmp-main-total", pct(C.main.total), C.main.total);
    set("cmp-bench-total", pct(C.bench.total), C.bench.total);
    set("cmp-excess", pp(C.excess_total), C.excess_total);
    set("cmp-excess-ann", pp(C.excess_ann), C.excess_ann);
    set("cmp-main-mdd", pct(C.main.mdd), -1);
    set("cmp-bench-mdd", pct(C.bench.mdd), -1);
    document.querySelectorAll("[data-ls]").forEach(function (e) {
      var k = e.getAttribute("data-ls");
      if (k === "asof") e.textContent = D.asof;
      if (k === "start") e.textContent = liveStart;
      if (k === "signal") e.textContent = D.current.signal;
      if (k === "fees") e.textContent = Math.round(D.fees).toLocaleString("en-US");
    });
    var tb = document.getElementById("rebal-body");
    if (tb) tb.innerHTML = D.top_rebalances.map(function (r) {
      return "<tr><td>" + r.date + "</td><td>" + Math.round(r.turnover * 100) + "%</td><td>" + (r.out.join("、") || "—") +
        "</td><td>" + (r.in.join("、") || "—") + "</td><td>" + r.fees.toFixed(0) + "</td></tr>";
    }).join("");
    function holdingsTable(T, id) {
      var tb = document.getElementById(id);
      if (!tb || !T || !T.rows) return;
      tb.innerHTML = T.rows.map(function (r) {
        var cls = r.month_pnl >= 0 ? "pos" : "neg";
        var lots = r.sold ? (zh() ? "已卖出" : "sold") : r.lots + " <span class=\"muted\">(" + r.shares.toLocaleString("en-US") + ")</span>";
        return "<tr" + (r.sold ? " class=\"muted-row\"" : "") + "><td>" + r.name + " <span class=\"muted\">" + r.code + "</span></td><td>" + lots +
          "</td><td>" + (r.sold ? "—" : rmb(r.cost)) + "</td><td>" + (r.sold ? "—" : rmb(r.value)) + "</td><td>" +
          (r.sold ? "—" : (r.weight * 100).toFixed(1) + "%") + "</td><td class=\"" + cls + "\">" + rmb(r.month_pnl, true) + "</td></tr>";
      }).join("") +
        "<tr class=\"muted-row\"><td>" + (zh() ? "现金" : "Cash") + "</td><td>—</td><td>—</td><td>" + rmb(T.cash) + "</td><td>" + (T.cash / T.equity * 100).toFixed(1) + "%</td><td>—</td></tr>" +
        "<tr class=\"total-row\"><td>" + (zh() ? "合计" : "Total") + "</td><td>—</td><td>—</td><td>" + rmb(T.equity) + "</td><td>100%</td><td class=\"" +
        (T.month_pnl >= 0 ? "pos" : "neg") + "\">" + rmb(T.month_pnl, true) + " <span class=\"muted\">(" + pct(T.month_pnl_pct, 2) + ")</span></td></tr>" +
        (T.bench_ret === undefined ? "" :
          "<tr class=\"bench-row\"><td>" + (zh() ? "基准：全仓沪深300 ETF" : "Benchmark: all in CSI 300 ETF") + "</td><td>—</td><td>—</td><td>" +
          rmb(T.start_equity + T.bench_pnl) + "</td><td>—</td><td class=\"" + (T.bench_pnl >= 0 ? "pos" : "neg") + "\">" + rmb(T.bench_pnl, true) +
          " <span class=\"muted\">(" + pct(T.bench_ret, 2) + ")</span></td></tr>" +
          "<tr class=\"excess-row\"><td>" + (zh() ? "相对基准" : "Versus benchmark") + "</td><td>—</td><td>—</td><td>—</td><td>—</td><td class=\"" +
          (T.excess_rmb >= 0 ? "pos" : "neg") + "\">" + rmb(T.excess_rmb, true) + " <span class=\"muted\">(" + pp(T.excess_pp) + (zh() ? " 个百分点" : " pp") +
          ")</span></td></tr>");
    }
    holdingsTable(H, "holdings-body");
    holdingsTable(D.holdings_prev, "holdings-prev-body");
    var HP = D.holdings_prev || {};
    document.querySelectorAll("[data-hp]").forEach(function (e) {
      var k = e.getAttribute("data-hp");
      if (k === "asof") e.textContent = HP.asof || "";
      if (k === "month") e.textContent = HP.month || "";
    });
    document.querySelectorAll("[data-h]").forEach(function (e) {
      var k = e.getAttribute("data-h");
      if (k === "asof") e.textContent = H.asof || "";
      if (k === "month") e.textContent = H.month || "";
    });
    var cur = document.getElementById("current-body");
    if (cur) cur.innerHTML = D.current.target.map(function (r) {
      return "<tr><td>" + r[0] + " <span class=\"muted\">" + r[1] + "</span></td><td>" + (r[2] * 100).toFixed(1) + "%</td></tr>";
    }).join("");
  }

  function series(raw) { return raw.map(function (p) { return { d: new Date(p[0] + "T00:00:00"), s: p[0], v: p[1] }; }); }
  var MAIN = series(C.main_series.filter(function (p) { return p[0] >= liveStart; }));
  var BENCH = series(C.bench_series.filter(function (p) { return p[0] >= liveStart; }));

  function chart() {
    var box = document.getElementById("ls-chart");
    if (!box) return;
    box.innerHTML = "";
    var W = box.clientWidth, H = box.clientHeight;
    if (!W || !H) return;
    var m = { t: 14, r: 12, b: 26, l: 48 }, iw = W - m.l - m.r, ih = H - m.t - m.b;
    var all = MAIN.concat(BENCH).map(function (p) { return p.v; });
    var t0 = MAIN[0].d.getTime(), t1 = MAIN[MAIN.length - 1].d.getTime();
    var vmin = Math.min.apply(null, all), vmax = Math.max.apply(null, all), pad = (vmax - vmin) * 0.08;
    vmin -= pad; vmax += pad;
    var x = function (t) { return m.l + (t - t0) / (t1 - t0) * iw; };
    var y = function (v) { return m.t + (1 - (v - vmin) / (vmax - vmin)) * ih; };
    var svg = el("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": zh() ? "累计收益曲线" : "Cumulative return chart" });
    var step = [0.05, 0.1, 0.2, 0.25, 0.5].find(function (s) { return (vmax - vmin) / s <= 6; }) || 0.5;
    for (var v = Math.ceil(vmin / step) * step; v <= vmax + 1e-9; v += step) {
      svg.appendChild(el("line", { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), "class": "grid" }));
      var tl = el("text", { x: m.l - 8, y: y(v) + 4, "text-anchor": "end", "class": "axis-label" });
      tl.textContent = (Math.round(v * 100) > 0 ? "+" : "") + Math.round(v * 100) + "%";
      svg.appendChild(tl);
    }
    svg.appendChild(el("line", { x1: m.l, x2: W - m.r, y1: y(0), y2: y(0), stroke: css("--faint"), "stroke-width": 1 }));
    var lastMonth = -1, seen = 0, every = iw < 420 ? 6 : 3;
    MAIN.forEach(function (p) {
      var mo = p.d.getMonth(); if (mo === lastMonth) return; lastMonth = mo;
      if (seen++ % every) return;
      var tx = el("text", { x: x(p.d.getTime()), y: H - 6, "text-anchor": "middle", "class": "axis-label" });
      tx.textContent = zh() ? (p.d.getFullYear() % 100) + "年" + (mo + 1) + "月" : p.d.toLocaleString("en-US", { month: "short" }) + " '" + String(p.d.getFullYear()).slice(2);
      svg.appendChild(tx);
    });
    // excess area between the two lines
    var area = MAIN.map(function (p, i) { return (i ? "L" : "M") + x(p.d.getTime()).toFixed(1) + " " + y(p.v).toFixed(1); }).join(" ") + " " +
      BENCH.slice().reverse().map(function (p) { return "L" + x(p.d.getTime()).toFixed(1) + " " + y(p.v).toFixed(1); }).join(" ") + " Z";
    svg.appendChild(el("path", { d: area, fill: css("--chart-live"), opacity: 0.08 }));
    [[BENCH, "--chart-replay", 1.5], [MAIN, "--chart-live", 2.4]].forEach(function (s) {
      var d = s[0].map(function (p, i) { return (i ? "L" : "M") + x(p.d.getTime()).toFixed(1) + " " + y(p.v).toFixed(1); }).join(" ");
      svg.appendChild(el("path", { d: d, fill: "none", stroke: css(s[1]), "stroke-width": s[2], "stroke-linejoin": "round" }));
    });
    var guide = el("line", { y1: m.t, y2: H - m.b, stroke: css("--faint"), opacity: 0 });
    svg.appendChild(guide);
    var ov = el("rect", { x: m.l, y: m.t, width: iw, height: ih, fill: "transparent" });
    svg.appendChild(ov);
    box.appendChild(svg);
    var tip = document.createElement("div"); tip.className = "tooltip"; box.appendChild(tip);
    function move(cx) {
      var r = box.getBoundingClientRect(), t = t0 + (cx - r.left - m.l) / iw * (t1 - t0), i = 0, best = Infinity;
      MAIN.forEach(function (p, j) { var dd = Math.abs(p.d.getTime() - t); if (dd < best) { best = dd; i = j; } });
      var px = x(MAIN[i].d.getTime()), b = BENCH[Math.min(i, BENCH.length - 1)].v;
      guide.setAttribute("x1", px); guide.setAttribute("x2", px); guide.setAttribute("opacity", 0.5);
      var mainName = C.kind === "actual" ? (zh() ? "实盘收益" : "My live return") : (zh() ? "策略回测" : "Strategy backtest");
      tip.innerHTML = MAIN[i].s + "<br>" + mainName + ": <b>" + pct(MAIN[i].v) + "</b><br>" + (zh() ? "沪深300" : "CSI 300") + ": " + pct(b) +
        "<br>" + (zh() ? "超额" : "Excess") + ": <b>" + pp(MAIN[i].v - b) + (zh() ? " 个百分点" : " pp") + "</b>";
      tip.style.left = Math.min(Math.max(px, 90), W - 90) + "px"; tip.style.top = (m.t + 80) + "px"; tip.style.opacity = 1;
    }
    function hide() { tip.style.opacity = 0; guide.setAttribute("opacity", 0); }
    ov.addEventListener("mousemove", function (e) { move(e.clientX); });
    ov.addEventListener("mouseleave", hide);
    ov.addEventListener("touchstart", function (e) { move(e.touches[0].clientX); }, { passive: true });
    ov.addEventListener("touchmove", function (e) { move(e.touches[0].clientX); }, { passive: true });
    ov.addEventListener("touchend", hide);
  }

  document.addEventListener("DOMContentLoaded", function () {
    fill(); chart();
    var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(chart, 120); });
    var b = document.getElementById("lang-btn"); if (b) b.addEventListener("click", function () { setTimeout(function () { fill(); chart(); }, 0); });
  });
})();
