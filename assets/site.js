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

  // ---------- Home: the PLAYER PROFILE level ----------
  // Acts out the bio: a tiny level is built block by block, then a player runs it, picks up 3 pixels (each
  // lights up a CLASS tag) and raises the flag. About 4 s, once per visit; otherwise only the finished level.
  (function () {
    var box = document.querySelector("[data-level]");
    if (!box) return;
    var seen = false;
    try { seen = sessionStorage.getItem("introSeen") === "1"; sessionStorage.setItem("introSeen", "1"); } catch (err) {}
    var pf = box.closest(".pf"), cursor = pf.querySelector(".cursor"), line = pf.querySelector(".hero-bio");
    var chips = pf.querySelectorAll(".class-chips .chip"), cv = box.querySelector("canvas"), c = cv.getContext("2d");
    var phone = window.matchMedia("(max-width: 640px)");

    // The level, on a 12 x 12 grid: [first column, last column, row]
    var tiles = [];
    [[0, 3, 10], [6, 9, 8], [0, 3, 5], [8, 11, 3]].forEach(function (p) { for (var x = p[0]; x <= p[1]; x++) tiles.push([x, p[2]]); });
    // The run: [x from, y from, x to, y to, ms, jump height]
    var run = [[1, 9, 3, 9, 200, 0], [3, 9, 6, 7, 420, 2.4], [6, 7, 7, 7, 110, 0], [7, 7, 3, 4, 420, 2.6], [3, 4, 1, 4, 200, 0],
               [1, 4, 3, 4, 200, 0], [3, 4, 8, 2, 420, 2.2], [8, 2, 9, 2, 120, 0]];
    var picks = [[4.5, 5.6, 410], [1, 4, 1350], [5.5, .8, 1760]], COLORS = ["#9ef5d6", "#d9bdf0", "#9dc4ff"];   // x, y, ms into the run
    var TILE = 55, DROP = 130, BUILD = tiles.length * TILE + DROP + 120, RUN = run.reduce(function (a, r) { return a + r[4]; }, 0), FLAG = 240;
    var END = BUILD + RUN + FLAG, W, U, dp;

    function size() {
      W = phone.matches ? 72 : 168; U = W / 12; dp = Math.max(1, window.devicePixelRatio || 1);
      cv.width = cv.height = Math.round(W * dp); c.setTransform(dp, 0, 0, dp, 0, 0);
    }
    var fix = function (v) { return Math.round(v * dp) / dp; };      // whole device pixels: sharp edges, no seams
    function rect(x, y, w, h, color) {                               // in grid units
      c.fillStyle = color;
      var x1 = fix(x * U), y1 = fix(y * U), x2 = fix((x + w) * U), y2 = fix((y + h) * U);
      if (x2 > x1 && y2 > y1) c.fillRect(x1, y1, x2 - x1, y2 - y1);
    }
    function playerAt(ms) {
      for (var k = 0; k < run.length; k++) {
        var r = run[k];
        if (ms < r[4] || k === run.length - 1) {
          var p = Math.min(1, ms / r[4]);
          return [r[0] + (r[2] - r[0]) * p, r[1] + (r[3] - r[1]) * p - 4 * r[5] * p * (1 - p), Math.sign(r[2] - r[0])];
        }
        ms -= r[4];
      }
    }
    // t = ms since the start; END = the finished level. look: where the eyes point (-1..1).
    function draw(t, look) {
      c.clearRect(0, 0, W, W);
      for (var x = 0; x < 12; x++) { rect(x + .3, 11.55, .4, .45, "#6f7bb5"); rect(x, 11.8, 1, .2, "#6f7bb5"); }     // spikes
      tiles.forEach(function (b, i) {
        var a = (t - i * TILE) / DROP;
        if (a <= 0) return;
        var y = b[1] - (1 - Math.min(1, a)) * 1.2;
        rect(b[0], y, 1, 1, "#33417f"); rect(b[0], y, 1, .28, "#c9d0f0");
      });
      var ms = t - BUILD, up = Math.max(0, Math.min(1, (ms - RUN) / FLAG));
      if (ms < 0 && t < tiles.length * TILE) return;
      rect(10.7, .3, .22, 2.7, "#c9d0f0");                                              // flag: up once the level is done
      rect(9.3, 1.9 - 1.6 * up, 1.4, .9, up === 1 ? "#d9bdf0" : "#7f6f9a");
      picks.forEach(function (p, i) { if (ms < p[2]) rect(p[0] + .25, p[1] + .25, .5, .5, COLORS[i]); });
      var at = playerAt(Math.max(0, ms)), px = Math.round(at[0] * 4) / 4, py = Math.round(at[1] * 4) / 4;
      if (ms >= RUN) px = 8.1;                                                          // steps back to look at the flag
      rect(px, py, 1, 1, "#a6f6da");
      var ex = look ? look[0] * .1 : at[2] * .12, ey = look ? look[1] * .1 : 0;
      rect(px + .24 + ex, py + .26 + ey, .17, .42, "#0b1438"); rect(px + .6 + ex, py + .26 + ey, .17, .42, "#0b1438");
    }

    // Once finished, the eyes glance toward the mouse. Redrawn only when they move.
    var done = false, look = [1, 0];
    function rest() { done = true; draw(END, look); }
    window.addEventListener("pointermove", function (ev) {
      if (!done || reduce || ev.pointerType === "touch") return;
      var r = cv.getBoundingClientRect(), dx = ev.clientX - r.left - 8.6 * U, dy = ev.clientY - r.top - 2.5 * U;
      var to = [Math.abs(dx) < 14 ? 0 : Math.sign(dx), Math.abs(dy) < 14 ? 0 : Math.sign(dy)];
      if (to[0] !== look[0] || to[1] !== look[1]) { look = to; rest(); }
    }, { passive: true });
    window.addEventListener("resize", function () { size(); if (done) rest(); });
    size();
    if (reduce || seen) { rest(); if (!reduce) cursor.classList.add("go"); return; }

    var full = line.textContent;
    function say(n) {
      line.textContent = full.slice(0, n);
      if (n >= full.length) { cursor.classList.add("go"); return; }
      var r = document.createElement("span"); r.className = "pf-rest"; r.textContent = full.slice(n); line.append(r);
    }
    function type(n) { say(n); if (n < full.length) setTimeout(function () { type(n + 1); }, 24); }
    pf.classList.add("lv-wait"); say(0);
    var t = 0, last = 0, got = 0;
    function frame(now) {
      t += Math.min(50, now - (last || now)); last = now;
      while (got < 3 && t - BUILD >= picks[got][2]) { if (chips[got]) chips[got].classList.add("lit"); got++; }
      if (t >= END) { pf.classList.remove("lv-wait"); rest(); return; }
      draw(t, null);
      requestAnimationFrame(frame);
    }
    draw(0, null);
    setTimeout(function () { type(0); requestAnimationFrame(frame); }, 300);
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
