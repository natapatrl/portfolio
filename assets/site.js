(function () {
  // Email is assembled here so bots reading the raw HTML don't see a plain address.
  document.querySelectorAll(".js-email").forEach(function (a) {
    var addr = a.dataset.u + "@" + a.dataset.d;
    a.href = "mailto:" + addr;
    a.textContent = addr;
  });

  // ---------- READ meter in the top bar: fills as the page scrolls ----------
  // Hidden on pages too short to scroll (and on phones, in CSS).
  var readEl = document.querySelector(".read");
  var cellsEl = document.querySelector(".read-cells"), pctEl = document.querySelector(".read-pct");
  if (cellsEl && pctEl) {
    for (var c = 0; c < 12; c++) cellsEl.appendChild(document.createElement("i"));
    var cells = cellsEl.querySelectorAll("i");
    var update = function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      if (readEl) readEl.classList.toggle("off", max < 40);
      var p = max > 0 ? Math.min(1, window.scrollY / max) : 1;
      var on = Math.round(p * cells.length);
      cells.forEach(function (el, i) { el.classList.toggle("on", i < on); });
      pctEl.textContent = Math.round(p * 100) + "%";
    };
    window.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    update();
  }

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- Sticky bars: share their heights with CSS (--hh, --nh) ----------
  var header = document.querySelector(".site-header"), pnav = document.querySelector(".proj-nav");
  var root = document.documentElement;
  var measure = function () {
    if (header) root.style.setProperty("--hh", header.offsetHeight + "px");
    if (pnav) root.style.setProperty("--nh", pnav.offsetHeight + "px");
  };
  measure();
  window.addEventListener("resize", measure);
  if (pnav) {
    // .stuck = the project nav is pinned under the top bar (gives it a solid background)
    var stuckCheck = function () {
      var top = header ? header.offsetHeight : 0;
      pnav.classList.toggle("stuck", window.scrollY > 0 && pnav.getBoundingClientRect().top <= top + 0.5);
    };
    window.addEventListener("scroll", stuckCheck, { passive: true });
    window.addEventListener("resize", stuckCheck);
    stuckCheck();
  }

  // ---------- Home: SCROLL prompt hides once the visitor scrolls (or if there's nothing below) ----------
  var cue = document.querySelector(".scroll-cue");
  if (cue) {
    var cueCheck = function () {
      var room = document.documentElement.scrollHeight - window.innerHeight;
      if (window.scrollY > 40 || room < 80) {
        cue.classList.add("gone");
        window.removeEventListener("scroll", cueCheck);
      }
    };
    window.addEventListener("scroll", cueCheck, { passive: true });
    cueCheck();
  }

  // ---------- Home: the PLAYER PROFILE portrait ----------
  // A tiny block game with Nat as the block: headphones and the pixel-blue hoodie worn as a cape. A level gets
  // built, but its top ledge is out of reach. Nat spots the pressure plate and hops on; it charges up in 3 steps,
  // each bringing in a hidden block and lighting a CLASS tag. Then it's up to the ledge, where a star falls.
  // Two quiet nods for people who know: plates you stand on (Destiny 2) and fallen stars at night (Terraria).
  // About 4 s. Plays on the first visit, on reload, and on a click on the picture (no visible control, on purpose);
  // coming back to Home from another page shows the finished picture.
  (function () {
    var box = document.querySelector("[data-portrait]");
    if (!box) return;
    var seen = false, nav = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0]) || {};
    try { seen = sessionStorage.getItem("introSeen") === "1"; sessionStorage.setItem("introSeen", "1"); } catch (err) {}
    var inside = document.referrer.indexOf(location.origin + "/") === 0;
    if (seen && nav.type !== "back_forward" && (nav.type === "reload" || !inside)) seen = false;
    var pf = box.closest(".pf"), cursor = pf.querySelector(".cursor"), line = pf.querySelector(".hero-bio");
    var chips = pf.querySelectorAll(".class-chips .chip"), cv = box.querySelector("canvas"), c = cv.getContext("2d");
    var phone = window.matchMedia("(max-width: 640px)");
    var N = 12, U, dp;                                                // 12 x 12 cells: 14 px each, 6 on phones
    var fix = function (v) { return Math.round(v * dp) / dp; };      // whole device pixels: sharp edges, no seams
    function size() {
      U = phone.matches ? 6 : 14; dp = Math.max(1, window.devicePixelRatio || 1);
      cv.width = cv.height = Math.round(N * U * dp); c.setTransform(dp, 0, 0, dp, 0, 0);
    }
    function px(x, y, w, h, color) {
      c.fillStyle = color;
      var x1 = fix(x * U), y1 = fix(y * U), x2 = fix((x + w) * U), y2 = fix((y + h) * U);
      if (x2 > x1 && y2 > y1) c.fillRect(x1, y1, x2 - x1, y2 - y1);
    }

    var tiles = [];                                                  // [first column, last column, row]
    [[0, 3, 10], [5, 8, 8], [8, 11, 3]].forEach(function (p) { for (var x = p[0]; x <= p[1]; x++) tiles.push([x, p[2]]); });
    var HIDDEN = [[2, 5, "#9ef5d6"], [3, 5, "#d9bdf0"], [4, 5, "#9dc4ff"]], PLATE = [7, 8];
    var STARS = [[5.2, .9], [7, 2.2], [9.6, .7], [.8, 4.1], [10.8, 5.6], [5.6, 4.6]];
    // The run: [x from, y from, x to, y to, ms, jump height, eyes x, eyes y]
    var run = [[1, 9, 3, 9, 170, 0, 1, 0], [3, 9, 5, 7, 370, 1.9, 1, 0], [5, 7, 5.6, 7, 80, 0, 1, 0], [5.6, 7, 5.6, 7, 450, 0, 1, 1],
               [5.6, 7, 7, 7, 300, 1.2, 1, 1], [7, 7, 7, 7, 520, 0, -1, -1], [7, 7, 4, 4, 400, 2.4, -1, 0], [4, 4, 8, 2, 430, 2.2, 1, 0], [8, 2, 8, 2, 1, 0, 1, 0]];
    var sum = function (n) { return run.slice(0, n).reduce(function (a, r) { return a + r[4]; }, 0); };
    var TILE = 42, DROP = 130, STEP = 140, BUILD = tiles.length * TILE + DROP + 80;
    var SPOT = BUILD + sum(3), SHOW = BUILD + sum(5), FALL = BUILD + sum(8) - 60, END = FALL + 560;          // sees it, stands on it, star
    function at(ms) {
      for (var k = 0; k < run.length; k++) {
        var r = run[k];
        if (ms < r[4] || k === run.length - 1) {
          var p = Math.min(1, ms / r[4]);
          return { x: r[0] + (r[2] - r[0]) * p, y: r[1] + (r[3] - r[1]) * p - 4 * r[5] * p * (1 - p), dx: Math.sign(r[2] - r[0]), air: r[5] > 0 && p < 1, ex: r[6], ey: r[7] };
        }
        ms -= r[4];
      }
    }
    function tile(x, y, top, side) { px(x, y, 1, 1, side); px(x, y, 1, .28, top); }
    function star(x, y) { px(x - .12, y - .36, .24, .72, "#ffd76a"); px(x - .36, y - .12, .72, .24, "#ffd76a"); px(x - .12, y - .12, .24, .24, "#fff6d8"); }
    var facing = 1;
    function draw(t, look) {
      c.clearRect(0, 0, N * U, N * U);
      STARS.forEach(function (s) { px(s[0], s[1], .22, .22, "#8f9bc9"); });
      px(1.6, 1, 1.1, 1.5, "#aab6e6"); px(1.4, 1.2, 1.5, 1.1, "#aab6e6"); px(1.7, 1.4, .3, .3, "#8391cf"); px(2.2, 1.85, .22, .22, "#8391cf");     // moon
      tiles.forEach(function (b, i) {
        var a = (t - i * TILE) / DROP;
        if (a <= 0) return;
        tile(b[0], b[1] - (1 - Math.min(1, a)) * 1.2, "#c9d0f0", "#33417f");
      });
      HIDDEN.forEach(function (h, i) {
        var a = t - SHOW - i * STEP;
        if (a < 0) return;
        px(h[0], h[1], 1, 1, a < 90 ? "#ffffff" : "#33417f"); px(h[0], h[1], 1, .28, a < 90 ? "#ffffff" : h[2]);
        px(PLATE[0] + (phone.matches ? 1 + i * 2 : 1 + i * 4.5) / U, PLATE[1] + .5, (phone.matches ? 1.5 : 3) / U, .22, h[2]);                    // the plate's charge, one light per block
      });
      if (t < tiles.length * TILE) return;
      if (t < SHOW) {                                                                  // plate: raised and pulsing, then pressed flat
        var glow = Math.floor(t / 180) % 2;
        px(PLATE[0] + .07, PLATE[1] - .22, .86, .22, glow ? "#ffffff" : "#d9bdf0");
        if (glow) { px(PLATE[0] + .07, PLATE[1] - .72, .15, .3, "#7d63a8"); px(PLATE[0] + .78, PLATE[1] - .72, .15, .3, "#7d63a8"); px(PLATE[0] + .42, PLATE[1] - .95, .15, .4, "#7d63a8"); }
      } else px(PLATE[0], PLATE[1], 1, .28, "#d9bdf0");
      if (t >= FALL) {                                                                 // falling star, then it stays on the ledge
        var f = Math.min(1, (t - FALL) / 380), sx = 7.3 + 3.2 * f, sy = -.8 + 3.4 * f;
        if (f < 1) for (var k = 1; k < 5; k++) px(sx - k * .34 - .1, sy - k * .36 - .1, .2, .2, k < 3 ? "#ffd76a" : "#8a7747");
        star(sx, sy);
      }
      var m = at(Math.max(0, t - BUILD)), x = fix(m.x * U) / U, y = fix(m.y * U) / U;
      if (m.dx) facing = m.dx; else if (t >= FALL) facing = 1;
      // cape (behind the body): a wide sheet that streams out when moving, and hangs from the shoulders when still
      var D = "#1a3fc4", M = "#2457ff", L = "#6f9bff", side = facing > 0 ? -1 : 1;
      var strip = function (from, w, top, h, color) { px(side < 0 ? x - from - w : x + 1 + from, y + top, w, h, color); };
      if (m.dx || m.air) {
        var w = Math.floor(t / 90) % 2 * .1;
        strip(-.1, .53, .22, .74, D); strip(.43, .43, .22 + w, .74, D); strip(.86, .15, .36 + w, .5, D);         // one flat sheet off the whole back, straight hem
        strip(.29, .15, .36, .15, L); strip(.36, .15, .65, .15, M); strip(.5, .15, .5 + w, .15, M); strip(.65, .15, .29 + w, .15, L); strip(.72, .15, .72 + w, .15, L); strip(.86, .15, .5 + w, .15, M);
      } else {
        strip(0, .2, .5, .5, D); strip(.2, .16, .64, .36, D); strip(.36, .1, .82, .18, D); strip(-1.2, .2, .62, .38, D);
        strip(.06, .15, .72, .15, L); strip(.2, .15, .85, .15, M); strip(-1.2, .13, .85, .15, M);
      }
      px(x, y, 1, 1, "#a6f6da");
      px(x, y + .76, 1, .14, M); px(x + (facing > 0 ? .56 : .3), y + .76, .14, .24, L);                         // sleeves tied at the front
      var ex = (look ? look[0] : m.ex) * .13, ey = (look ? look[1] : m.ey) * .08;
      px(x + .24 + ex, y + .24 + ey, .17, .38, "#0b1438"); px(x + .6 + ex, y + .24 + ey, .17, .38, "#0b1438");
      px(x, y - .22, 1, .15, "#8f9bc9"); px(x - .14, y - .1, .14, .3, "#8f9bc9"); px(x + 1, y - .1, .14, .3, "#8f9bc9");       // headphones: band
      px(x - .28, y + .18, .28, .42, "#e8ecff"); px(x + 1, y + .18, .28, .42, "#e8ecff");                                      // and cups
      if (t >= SPOT + 60 && t < SPOT + 450) { px(x + .38, y - 1.3, .24, .56, "#9ef5d6"); px(x + .38, y - .62, .24, .2, "#9ef5d6"); }     // "!"
    }

    // At rest the eyes glance toward the mouse, otherwise at the star. Redrawn only when they move.
    var done = false, gaze = [1, 0];
    function rest() { done = true; facing = 1; draw(END, gaze); }
    window.addEventListener("pointermove", function (ev) {
      if (!done || reduce || ev.pointerType === "touch") return;
      var r = cv.getBoundingClientRect(), dx = ev.clientX - r.left - 8.5 * U, dy = ev.clientY - r.top - 2.5 * U;
      var to = [Math.abs(dx) < 14 ? 0 : Math.sign(dx), Math.abs(dy) < 14 ? 0 : Math.sign(dy)];
      if (to[0] !== gaze[0] || to[1] !== gaze[1]) { gaze = to; rest(); }
    }, { passive: true });
    window.addEventListener("resize", function () { size(); if (done) rest(); });
    size();

    var t = 0, last = 0, got = 0;
    function frame(now) {
      t += Math.min(50, now - (last || now)); last = now;
      while (got < 3 && t >= SHOW + got * STEP) { if (chips[got]) chips[got].classList.add("lit"); got++; }
      if (t >= END) { pf.classList.remove("pt-wait"); rest(); return; }
      draw(t);
      requestAnimationFrame(frame);
    }
    function play() { done = false; t = last = got = 0; facing = 1; gaze = [1, 0]; requestAnimationFrame(frame); }
    // Click or tap the picture to play it again. The text and tags stay as they are; the tags only flash.
    if (!reduce) {
      box.classList.add("can-play");
      box.addEventListener("click", function () {
        if (!done) return;
        chips.forEach(function (x) { x.classList.remove("lit"); });
        play();
      });
    }
    if (reduce || seen) { rest(); if (!reduce) cursor.classList.add("go"); return; }

    var full = line.textContent;
    function say(n) {
      line.textContent = full.slice(0, n);
      if (n >= full.length) { cursor.classList.add("go"); return; }
      var r = document.createElement("span"); r.className = "pf-rest"; r.textContent = full.slice(n); line.append(r);
    }
    function type(n) { say(n); if (n < full.length) setTimeout(function () { type(n + 1); }, 24); }
    pf.classList.add("pt-wait"); say(0);
    draw(0);
    setTimeout(function () { type(0); play(); }, 300);
  })();

  // ---------- Home: "Out now" light flickers on once it's on screen ----------
  var lights = document.querySelectorAll(".badge.b-status");
  if (lights.length) {
    if (reduce || !("IntersectionObserver" in window)) {
      lights.forEach(function (l) { l.classList.add("lit"); });
    } else {
      var lio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          en.target.classList.add("lit");
          lio.unobserve(en.target);
        });
      }, { threshold: 1 });
      lights.forEach(function (l) { lio.observe(l); });
    }
  }

  // ---------- Home: design quest band rips the page open when it scrolls into view ----------
  var rip = document.querySelector("[data-rip]");
  if (rip && !reduce && "IntersectionObserver" in window) {
    rip.classList.add("rip-ready");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        rip.classList.add("ripped");
        io.disconnect();
        // once done, drop the clip so nothing stays cut off
        setTimeout(function () { rip.classList.remove("rip-ready", "ripped"); }, 1200);
      });
    }, { threshold: 0.6 });
    io.observe(rip);
  }

  // ---------- Projects page: discipline filter ----------
  var filters = document.querySelectorAll(".filter");
  if (filters.length) {
    var rows = document.querySelectorAll(".mission");
    var status = document.querySelector(".filter-status");
    // The chosen filter is kept in the address (#level), so Back from a project and the
    // CLASS chips on Home open the list already filtered.
    var applyFilter = function (btn, remember) {
        var f = btn.dataset.filter, shown = 0;
        filters.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        var last = null;
        rows.forEach(function (r) {
          var on = f === "all" || r.dataset.tags.split(" ").indexOf(f) > -1;
          r.hidden = !on;
          r.classList.remove("last-shown");
          if (on) { shown++; last = r; }
        });
        if (last) last.classList.add("last-shown");
        if (status) status.textContent = f === "all" ? "" : "Showing " + shown + " of " + rows.length;
        if (remember) {
          try { history.replaceState(null, "", f === "all" ? location.pathname : "#" + f.replace("t-", "")); } catch (err) {}
        }
    };
    filters.forEach(function (btn) {
      btn.addEventListener("click", function () { applyFilter(btn, true); });
    });
    var fromHash = function () {
      var want = "t-" + location.hash.slice(1);
      filters.forEach(function (b) { if (b.dataset.filter === want) applyFilter(b, false); });
    };
    fromHash();
    window.addEventListener("hashchange", fromHash);
  }

  // ---------- Project pages: DESIGN LOG tabs ----------
  document.querySelectorAll("[data-log]").forEach(function (log) {
    var t = log.querySelectorAll(".dl-tab"), p = log.querySelectorAll(".dl-pane");
    function go(i, focus) {
      if (i < 0 || i >= t.length) return;
      t.forEach(function (x, j) {
        var on = j === i;
        x.setAttribute("aria-selected", on ? "true" : "false");
        x.tabIndex = on ? 0 : -1;
        p[j].classList.toggle("on", on);
      });
      t[i].querySelector(".dl-pip").classList.add("seen");
      if (focus) {
        t[i].focus({ preventScroll: true });
        // Prev / Next / OPEN are pressed below the tabs: if the tab row is off screen (phones, long
        // tabs), bring it back to the top so the new tab starts at its beginning.
        var r = t[0].parentElement.getBoundingClientRect();
        var bars = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0;   // sticky top bar + project nav
        if (r.top < bars || r.top > window.innerHeight * 0.5) {
          var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          t[0].parentElement.scrollIntoView({ block: "start", behavior: still ? "auto" : "smooth" });
        }
      }
    }
    t.forEach(function (x, i) {
      x.addEventListener("click", function () { go(i); });
      x.addEventListener("keydown", function (e) {
        var k = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: t.length - 1 }[e.key];
        if (k !== undefined) { e.preventDefault(); go(Math.max(0, Math.min(t.length - 1, k)), true); }
      });
    });
    p.forEach(function (pane, i) {
      pane.querySelector(".dl-prev").addEventListener("click", function () { go(i - 1, true); });
      pane.querySelector(".dl-next").addEventListener("click", function () { go(i + 1, true); });
    });
    log.querySelectorAll(".dl-open").forEach(function (b) { b.addEventListener("click", function () { go(+b.dataset.go, true); }); });
    // links from other projects open a specific tab: #log-3
    var m = location.hash.match(/^#log-(\d+)$/);
    if (m) { go(+m[1]); log.scrollIntoView({ block: "start" }); }
  });

  // ---------- Project pages: before / after switch on highlight images ----------
  document.querySelectorAll("[data-ba]").forEach(function (fig) {
    var btns = fig.querySelectorAll(".ba-switch button");
    btns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var k = btn.dataset.show;
        btns.forEach(function (x) { x.setAttribute("aria-pressed", x === btn ? "true" : "false"); });
        fig.querySelectorAll("[data-pane]").forEach(function (p) { p.classList.toggle("on", p.dataset.pane === k); });
        syncClips();
      });
    });
  });

  // ---------- Step sequences: the numbered step list under a picture picks which step it shows ----------
  document.querySelectorAll(".hl-steps").forEach(function (list) {
    var fig = list.closest("figure"), pane = fig.querySelector('.ba-pane[data-pane="' + list.dataset.pane + '"]');
    var steps = list.querySelectorAll(".hl-step");
    steps.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var k = btn.dataset.step;
        steps.forEach(function (x) { x.setAttribute("aria-pressed", x === btn ? "true" : "false"); });
        pane.querySelectorAll(".hl-stepbox").forEach(function (b) { b.classList.toggle("on", b.dataset.step === k); });
      });
    });
  });

  // ---------- Notes and frames light up together (hover or keyboard focus) ----------
  document.querySelectorAll(".hl-fig").forEach(function (fig) {
    function clear() { fig.querySelectorAll(".lit").forEach(function (x) { x.classList.remove("lit"); }); }
    function light(el) {
      clear();
      var m = el.dataset.m;
      fig.querySelectorAll('.ba-pane.on .mk[data-m="' + m + '"]').forEach(function (k) {
        var box = k.closest(".hl-stepbox");
        if (!box || box.classList.contains("on")) k.classList.add("lit");
      });
      fig.querySelectorAll('.hl-notes.on li[data-m="' + m + '"]').forEach(function (li) {
        var step = li.querySelector(".hl-step");
        if (!step || step.getAttribute("aria-pressed") === "true") li.classList.add("lit");
      });
    }
    fig.addEventListener("mouseover", function (ev) { var el = ev.target.closest(".mk, .hl-notes li.m"); if (el) light(el); else clear(); });
    fig.addEventListener("mouseleave", clear);
    fig.addEventListener("focusin", function (ev) { var li = ev.target.closest(".hl-notes li.m"); if (li) light(li); });
    fig.addEventListener("focusout", clear);
    fig.addEventListener("click", function (ev) { var li = ev.target.closest(".hl-notes li.m"); if (li) setTimeout(function () { light(li); }, 0); });
  });

  // ---------- Clips in highlight images: play only the one on screen ----------
  // Muted loops. With reduced motion they never start on their own; the viewer gets controls.
  var clips = document.querySelectorAll("video.hl-media");
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function shown(v) {
    var tab = v.closest(".dl-pane"), pane = v.closest(".ba-pane");
    return (!tab || tab.classList.contains("on")) && (!pane || pane.classList.contains("on"));
  }
  function syncClips() {
    clips.forEach(function (v) {
      if (still) { v.controls = true; if (!shown(v)) v.pause(); return; }
      // a clip the viewer paused stays paused (WCAG 2.2.2)
      if (shown(v) && !v.dataset.held) { var r = v.play(); if (r && r.catch) r.catch(function () {}); } else v.pause();
    });
  }
  // Pause / play button on every clip (WCAG 2.2.2: moving content longer than 5 s needs a way to stop it)
  if (!still) clips.forEach(function (v) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "clip-btn";
    function label() {
      var held = !!v.dataset.held;
      b.setAttribute("aria-label", held ? "Play clip" : "Pause clip");
      b.innerHTML = held ? '<svg viewBox="0 0 5 5" aria-hidden="true"><path d="M1 0h1v1h1v1h1v1H3v1H2v1H1z"/></svg>'
                         : '<svg viewBox="0 0 5 5" aria-hidden="true"><path d="M1 0h1v5H1zM3 0h1v5H3z"/></svg>';
    }
    b.addEventListener("click", function () {
      if (v.dataset.held) delete v.dataset.held; else v.dataset.held = "1";
      label(); syncClips();
    });
    label(); v.parentElement.appendChild(b);
  });
  document.querySelectorAll(".dl-tab, .dl-prev, .dl-next, .dl-open").forEach(function (b) {
    b.addEventListener("click", function () { setTimeout(syncClips, 0); });
    b.addEventListener("keydown", function () { setTimeout(syncClips, 0); });
  });
  syncClips();

  // ---------- Covers: each clip plays once when it scrolls into view, then the still comes back ----------
  // One at a time, top to bottom, after the Home portrait has finished. Mouse hover or keyboard focus replays
  // it in a loop. Every clip must stay under 5 s, so none needs a pause button (WCAG 2.2.2). With reduced
  // motion only the still shows; with data saver on nothing plays by itself.
  if (!still) (function () {
    var covers = [], auto = null, wait = 0, born = Date.now();
    var saver = navigator.connection && navigator.connection.saveData;
    document.querySelectorAll(".cover-clip").forEach(function (v) {
      var host = v.closest(".mission, .card, .featured .window");
      if (!host) return;
      var c = { v: v, seen: false, done: false, hover: false, focus: false, on: false, guard: 0 };
      covers.push(c);
      v.muted = true;
      v.addEventListener("playing", function () { clearTimeout(c.guard); if (c.on) v.classList.add("playing"); });
      v.addEventListener("ended", function () { finish(c); });
      host.addEventListener("pointerenter", function (ev) { if (ev.pointerType === "mouse") { c.hover = true; held(c); } });
      host.addEventListener("pointerleave", function () { if (c.hover) { c.hover = false; held(c); } });
      host.addEventListener("focusin", function (ev) { c.focus = ev.target.matches(":focus-visible"); if (c.focus) held(c); });
      host.addEventListener("focusout", function () { if (c.focus) { c.focus = false; held(c); } });
    });
    function start(c) {
      if (c.on) return;
      c.on = true;
      if (c.v.currentTime) c.v.currentTime = 0;
      var r = c.v.play();
      if (r && r.catch) r.catch(function () { if (c.on && c.v.paused) finish(c); });   // autoplay not allowed: keep the still
      c.guard = setTimeout(function () { if (c === auto) finish(c); }, 8000);           // too slow to load: let the next one go
    }
    function stop(c) { c.on = false; clearTimeout(c.guard); c.v.classList.remove("playing"); c.v.pause(); }
    function finish(c) { stop(c); c.done = true; if (c === auto) auto = null; next(); }
    function held(c) {                       // hover or focus came or went
      if (c.hover || c.focus) {
        if (auto && auto !== c) { stop(auto); auto = null; }
        if (auto === c) auto = null;
        c.done = true; c.v.loop = true; start(c);
      } else { c.v.loop = false; stop(c); next(); }
    }
    function busy() {                        // the Home portrait is still playing on screen
      var pf = document.querySelector(".pt-wait");
      return pf && Date.now() - born < 8000 && pf.getBoundingClientRect().bottom > 150;
    }
    function next() { clearTimeout(wait); wait = setTimeout(pick, 350); }
    function pick() {
      if (auto || covers.some(function (c) { return c.on; })) return;
      var c = covers.filter(function (c) { return c.seen && !c.done; })[0];
      if (!c) return;
      if (busy()) { next(); return; }
      auto = c; c.v.loop = false; start(c);
    }
    if (saver || !("IntersectionObserver" in window)) return;
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var c = covers.filter(function (x) { return x.v === en.target; })[0];
        c.seen = en.intersectionRatio >= .6;
        if (!c.seen && c === auto) { stop(c); auto = null; }     // scrolled away: plays when it is back
      });
      next();
    }, { threshold: [0, .6] });
    covers.forEach(function (c) { cio.observe(c.v); });
  })();

  // ---------- Trailer: load the YouTube player only when asked ----------
  document.querySelectorAll("a.yt[data-yt]").forEach(function (a) {
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + a.dataset.yt + "?autoplay=1&rel=0";
      f.title = "Official trailer";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      a.replaceWith(f);
      f.focus();
    });
  });

  // ---------- About page: texting game ----------
  var chat = document.querySelector("[data-chat]");
  var dataEl = document.getElementById("chat-data");
  if (!chat || !dataEl) return;

  var data = JSON.parse(dataEl.textContent);
  var log = chat.querySelector(".chat-log");
  var opts = chat.querySelector(".chat-options");
  var asked = {};

  log.innerHTML = "";
  opts.innerHTML = "";
  opts.tabIndex = -1;   // focusable by script only, to hold focus while options are rebuilt

  function wait(ms) { return new Promise(function (r) { setTimeout(r, reduce ? 0 : ms); }); }

  function scrollDown() {
    var r = opts.getBoundingClientRect();
    if (r.bottom > window.innerHeight) window.scrollBy({ top: r.bottom - window.innerHeight + 24, behavior: reduce ? "auto" : "smooth" });
  }

  // A line is plain text, or {link, href, url}: Nat sends a link, shown like a chat link preview.
  function bubble(side, text) {
    var b = document.createElement("div");
    b.className = "bubble " + side;
    if (typeof text === "object") {
      b.classList.add("link-msg");
      var a = document.createElement("a");
      a.href = text.href;
      var t = document.createElement("span");
      t.className = "lm-text";
      t.textContent = text.link;
      var u = document.createElement("span");
      u.className = "lm-url";
      u.textContent = text.url;
      a.appendChild(t);
      a.appendChild(u);
      b.appendChild(a);
    } else {
      var p = document.createElement("p");
      p.textContent = text;
      b.appendChild(p);
    }
    log.appendChild(b);
    requestAnimationFrame(function () { b.classList.add("shown"); });
    scrollDown();
  }

  function typing(on) {
    var t = log.querySelector(".typing");
    if (on && !t) {
      t = document.createElement("div");
      t.className = "bubble them typing shown";
      t.setAttribute("aria-hidden", "true");
      t.innerHTML = "<span></span><span></span><span></span>";
      log.appendChild(t);
      scrollDown();
    } else if (!on && t) {
      t.remove();
    }
  }

  // Nat "types" each message, with a delay that grows a little with its length.
  async function natSays(lines) {
    for (var i = 0; i < lines.length; i++) {
      typing(true);
      var len = typeof lines[i] === "object" ? 40 : lines[i].length;
      await wait(220 + Math.min(len * 5, 480));
      typing(false);
      bubble("them", lines[i]);
      await wait(110);
    }
  }

  // The questions not yet asked, plus "View my projects", which is always offered last.
  // focusFirst: after a keyboard pick, put focus on the first new option, so keyboard and
  // screen reader users stay in the chat instead of being dropped back to the top of the page.
  function showOptions(focusFirst) {
    opts.innerHTML = "";
    // Topics not yet asked; a follow-up ("after") only once its parent was asked, and listed
    // first, since it carries on from what Nat just said.
    var ids = {};
    data.topics.forEach(function (t, i) { if (t.id) ids[t.id] = i; });
    var open = [];
    data.topics.forEach(function (t, i) {
      if (asked[i]) return;
      if (t.after && !asked[ids[t.after]]) return;
      open.push(i);
    });
    open.sort(function (a, b) { return (data.topics[b].after ? 1 : 0) - (data.topics[a].after ? 1 : 0) || a - b; });
    open.forEach(function (i) {
      var t = data.topics[i];
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chat-opt";
      btn.textContent = t.q;
      // detail is 0 when the click came from Enter/Space rather than a mouse or tap
      btn.addEventListener("click", function (ev) { ask(i, ev.detail === 0); });
      opts.appendChild(btn);
    });
    var a = document.createElement("a");
    a.className = "chat-opt final";
    a.href = data.finalHref;
    a.textContent = data.final;
    opts.appendChild(a);
    if (focusFirst) opts.firstChild.focus();
  }

  async function ask(i, byKeyboard) {
    asked[i] = true;
    // hold focus on the options group while Nat replies (the button that had it is removed)
    if (byKeyboard) opts.focus();
    opts.innerHTML = "";
    bubble("me", data.topics[i].q);
    await wait(160);
    await natSays(data.topics[i].a);
    showOptions(byKeyboard);
  }

  (async function start() {
    await wait(120);
    await natSays(data.intro);
    showOptions();
    scrollDown();
  })();
})();
