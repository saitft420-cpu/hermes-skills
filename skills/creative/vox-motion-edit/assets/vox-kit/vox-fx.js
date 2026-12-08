/* vox-fx.js: seek-safe GSAP helpers for the Vox / documentary motion look.
 * Every helper adds fromTo tweens to YOUR paused timeline, so any frame depends
 * only on the playhead (HyperFrames seeks in any order). No timers, no
 * unseeded random. Load after GSAP: <script src="assets/vox-kit/vox-fx.js"></script>
 *
 * Source of each technique: Chris Moran (@craftedbycm), see the vox-motion-edit skill.
 */
(function () {
  const V = {};
  const FPS = 24; // he edits at 23.976/24; render at 24

  // Seeded PRNG (mulberry32): same seed, same "random" every render.
  V.rand = function (seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };

  // A table ease: returns table[slot]. table[0] must be 0 so ease(0) == 0 (seek-safe).
  // Use with fromTo(el, {prop: 0}, {prop: 1, ease: tableEase(t)}) => prop = table value.
  function tableEase(table) {
    const n = table.length;
    return function (p) {
      const i = Math.min(n - 1, Math.floor(p * n + 0.01));
      return table[i];
    };
  }
  V.tableEase = tableEase;

  // "Posterize Time": wrap any ease so motion advances only `fps` times a second.
  // 12 = on twos (default Vox), 8 = collage, 4 = choppy macro-paper slides.
  V.stepped = function (ease, duration, fps) {
    fps = fps || 12;
    const E = gsap.parseEase(ease || "none");
    const n = Math.max(1, Math.round(duration * fps));
    return function (p) {
      return p >= 1 ? 1 : E(Math.floor(p * n + 0.01) / n);
    };
  };

  // Boiling edges: step an feTurbulence seed `fps` times a second (Random Seed = time*4).
  // turb: selector/element of <feTurbulence>. Boils every element using that filter.
  V.boil = function (tl, turb, start, duration, fps) {
    fps = fps || 4;
    const n = Math.max(1, Math.round(duration * fps));
    tl.fromTo(turb, { attr: { seed: 1 } }, {
      attr: { seed: 1 + n }, duration: duration, immediateRender: false,
      ease: function (p) { return p >= 1 ? 1 : Math.floor(p * n + 0.01) / n; },
    }, start);
    return tl;
  };

  // Moving film grain: jump a tiled grain layer to a new seeded offset every frame
  // (or every 2nd frame with fps 12). el = the .vox-grain element.
  V.grain = function (tl, el, start, duration, opts) {
    opts = opts || {};
    const fps = opts.fps || FPS, n = Math.max(2, Math.round(duration * fps));
    const r = V.rand(opts.seed || 11), xs = [0], ys = [0];
    for (let i = 1; i < n; i++) { xs.push(Math.round((r() - 0.5) * 512)); ys.push(Math.round((r() - 0.5) * 512)); }
    tl.fromTo(el, { x: 0 }, { x: 1, duration: duration, ease: tableEase(xs), immediateRender: false }, start);
    tl.fromTo(el, { y: 0 }, { y: 1, duration: duration, ease: tableEase(ys), immediateRender: false }, start);
    return tl;
  };

  // Exposure flicker (wiggle(2, .04) / wiggle(24,.05) on Exposure): a black or white
  // overlay whose opacity hops between seeded values. hz 2 for graphics, 12-24 for screens.
  V.flicker = function (tl, el, start, duration, opts) {
    opts = opts || {};
    const hz = opts.hz || 2, amp = opts.amp == null ? 0.05 : opts.amp;
    const n = Math.max(2, Math.round(duration * hz)), r = V.rand(opts.seed || 3), tbl = [0];
    for (let i = 1; i < n; i++) tbl.push(r());
    tl.fromTo(el, { opacity: 0 }, { opacity: amp, duration: duration, ease: tableEase(tbl), immediateRender: false }, start);
    return tl;
  };

  // Stop-motion jitter for collage pieces: hop position (and a hair of rotation)
  // `hz` times a second within +/-amp px. Replaces a smooth wiggle() (he says don't).
  V.jitter = function (tl, el, start, duration, opts) {
    opts = opts || {};
    const hz = opts.hz || 2, amp = opts.amp == null ? 6 : opts.amp, rot = opts.rot == null ? 0.6 : opts.rot;
    const n = Math.max(2, Math.round(duration * hz)), r = V.rand(opts.seed || 5);
    const xs = [0], ys = [0], rs = [0];
    for (let i = 1; i < n; i++) { xs.push((r() * 2 - 1) * amp); ys.push((r() * 2 - 1) * amp); rs.push((r() * 2 - 1) * rot); }
    tl.fromTo(el, { x: 0 }, { x: 1, duration: duration, ease: tableEase(xs), immediateRender: false }, start);
    tl.fromTo(el, { y: 0 }, { y: 1, duration: duration, ease: tableEase(ys), immediateRender: false }, start);
    if (rot) tl.fromTo(el, { rotation: 0 }, { rotation: 1, duration: duration, ease: tableEase(rs), immediateRender: false }, start);
    return tl;
  };

  // Pen / marker / arrow draw-on (Trim Paths End 0->100). Path needs pathLength="1"
  // stroke-dasharray="1". ~1 s, slight ease. Highlighter: ease "none" at reading pace.
  V.drawOn = function (tl, path, start, duration, ease) {
    // autoRound:false is REQUIRED: GSAP rounds px values to whole pixels, and with pathLength="1" the offset runs 1 -> 0,
    // so a rounded tween sits at 1, then jumps to 0 at the halfway point (the stroke pops on instead of writing on).
    tl.fromTo(path, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: duration || 1, ease: ease || "power1.inOut", autoRound: false }, start);
    return tl;
  };
  // Erase from the tail (Trim Start 0->100), after a drawOn on the same path.
  V.drawOff = function (tl, path, start, duration) {
    tl.fromTo(path, { strokeDashoffset: 0 }, { strokeDashoffset: -1, duration: duration || 0.5, ease: "power1.in", immediateRender: false, autoRound: false }, start);
    return tl;
  };

  // Hard cut on/off: a 1 ms opacity step placed 2 ms before t, so the frame at t
  // shows the new state whatever the seek direction. first=true for the element's
  // first segment (renders its start state at build).
  V.cutOn = function (tl, el, t, first) {
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: 0.001, ease: "none", immediateRender: !!first }, t - 0.002);
    return tl;
  };
  V.cutOff = function (tl, el, t) {
    tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: 0.001, ease: "none", immediateRender: false }, t - 0.002);
    return tl;
  };

  // "Cut the curve": a heavily eased move (expo.inOut) whose PEAK VELOCITY sits on t.
  // Put the hard cut / callout / scene swap at t. ctrl = the null/controller wrapper.
  V.pushAtPeak = function (tl, ctrl, t, opts) {
    opts = opts || {};
    const d = opts.duration || 1.2;
    tl.fromTo(ctrl, { scale: opts.from || 1, x: opts.x0 || 0, y: opts.y0 || 0 },
      { scale: opts.to || 1.25, x: opts.x || 0, y: opts.y || 0, duration: d, ease: opts.ease || "expo.inOut",
        immediateRender: opts.first !== false }, t - d / 2);
    return tl;
  };

  // Scene swap on the speed peak (Shorts 010/024/053): both shots ride ONE zoom
  // 1 -> s (expo.inOut); the outgoing shot carries the first half, the incoming the
  // second, and the swap is a hard cut at the peak. The incoming shot starts at
  // m/s (< 1), so give it a paper background behind or oversize it by s/m.
  V.peakCut = function (tl, outEl, inEl, t, opts) {
    opts = opts || {};
    const d = opts.duration || 0.8, s = opts.scale || 1.6, m = (1 + s) / 2;
    tl.fromTo(outEl, { scale: 1 }, { scale: m, duration: d / 2, ease: "expo.in" }, t - d / 2);
    tl.fromTo(inEl, { scale: m / s }, { scale: 1, duration: d / 2, ease: "expo.out", immediateRender: false }, t);
    V.cutOff(tl, outEl, t);
    V.cutOn(tl, inEl, t, true);
    return tl;
  };

  // Collage assembly: pieces hard-pop one after another every `gap` s (stop-motion,
  // no slide), each landing with a tiny seeded tilt.
  V.popIn = function (tl, els, start, gap, opts) {
    opts = opts || {};
    const r = V.rand(opts.seed || 21);
    gsap.utils.toArray(els).forEach(function (el, i) {
      const rot = (r() * 2 - 1) * (opts.tilt == null ? 3 : opts.tilt);
      tl.fromTo(el, { opacity: 0, rotation: rot, scale: 1.04 }, { opacity: 1, rotation: rot, scale: 1, duration: 1 / 12, ease: "none" }, start + i * (gap || 0.12));
    });
    return tl;
  };

  // Text contrast callout: dim the body to `to` (0.2) while the controller punches
  // 100->110%, then wipe the key words in at full strength slightly after (044).
  // keyEl uses CSS var --wipe in its mask (see .vox-wipe in vox.css).
  V.contrastCallout = function (tl, bodyEls, ctrl, keyEl, t, opts) {
    opts = opts || {};
    const d = opts.duration || 0.6;
    tl.fromTo(bodyEls, { opacity: 1 }, { opacity: opts.to || 0.2, duration: d, ease: "power2.in" }, t);
    tl.fromTo(ctrl, { scale: 1 }, { scale: opts.scale || 1.1, duration: d, ease: "power2.in" }, t);
    if (keyEl) tl.fromTo(keyEl, { "--wipe": "-20%" }, { "--wipe": "120%", duration: opts.wipe || 0.5, ease: "power1.inOut" }, t + (opts.lag || 0.25));
    return tl;
  };

  // Slow documentary drift on a still/photo/screen ("never a static screenshot").
  V.drift = function (tl, el, start, duration, opts) {
    opts = opts || {};
    tl.fromTo(el, { scale: opts.from || 1, x: 0, y: 0 },
      { scale: opts.to || 1.08, x: opts.x || 0, y: opts.y || 0, duration: duration, ease: opts.ease || "sine.inOut" }, start);
    return tl;
  };

  // Radio-wave / doppler rings from a point: circles grow, thin and fade, staggered.
  V.rings = function (tl, circles, start, duration, opts) {
    opts = opts || {};
    const list = gsap.utils.toArray(circles), period = opts.period || 1.2, R = opts.r || 300;
    const cycles = Math.max(1, Math.floor(duration / period));
    list.forEach(function (c, i) {
      tl.fromTo(c, { attr: { r: 0, "stroke-width": opts.width || 8 }, opacity: 1 },
        { attr: { r: R, "stroke-width": 1 }, opacity: 0, duration: period, ease: "none", repeat: cycles - 1 },
        start + (i * period) / list.length);
    });
    return tl;
  };

  window.VoxFX = V;
})();
