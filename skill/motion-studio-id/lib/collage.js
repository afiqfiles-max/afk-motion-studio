/* collage.js — grammar kolase kertas stop-motion (12 langkah/detik) di atas GSAP.
   Setiap .p dibaca dari atribut: data-t (detik VO absolut), data-fx, data-r, data-o, data-ofx, data-boil. */
(function () {
  var F = 12;
  var snap = function (t) { return Math.round(t * F) / F; };
  function hash(i) {
    var t = Math.imul(i + 1, 2654435761) >>> 0;
    t ^= t >>> 15; t = Math.imul(t, 2246822519); t ^= t >>> 13;
    return ((t ^ (t >>> 16)) >>> 0) / 4294967296;
  }
  /* ease berundak: gerak hanya berubah 12x per detik, seperti animasi kertas difoto satu per satu */
  function stepE(name, dur) {
    var b = gsap.parseEase(name), n = Math.max(1, Math.round(dur * F));
    return function (p) { return p >= 1 ? 1 : b(Math.ceil(p * n - 1e-6) / n); };
  }
  function noiseE(seed, n) {
    return function (p) { return hash(seed * 131 + Math.min(n, Math.floor(p * n))); };
  }
  var FX = {
    slap: function (e, r, s) { return [{ scale: 1.32, rotation: r + (s - .5) * 16, y: -26 }, { scale: 1, rotation: r, y: 0 }, .34, 'expo.out']; },
    drop: function (e, r, s) { return [{ y: -1500, rotation: r + (s - .5) * 26 }, { y: 0, rotation: r }, .5, 'back.out(1.5)']; },
    left: function (e, r, s) { return [{ x: -1300, rotation: r - 7 }, { x: 0, rotation: r }, .46, 'back.out(1.25)']; },
    right: function (e, r, s) { return [{ x: 1300, rotation: r + 7 }, { x: 0, rotation: r }, .46, 'back.out(1.25)']; },
    up: function (e, r, s) { return [{ y: 1500, rotation: r + (s - .5) * 12 }, { y: 0, rotation: r }, .5, 'back.out(1.3)']; },
    pop: function (e, r, s) { return [{ scale: 0, rotation: r + 24 }, { scale: 1, rotation: r }, .34, 'back.out(2.2)']; },
    stamp: function (e, r, s) { return [{ scale: 2.5, rotation: r - 13 }, { scale: 1, rotation: r }, .17, 'power3.in']; },
    fold: function (e, r, s) { return [{ rotationX: -94, transformPerspective: 1500, transformOrigin: '50% 100%', rotation: r }, { rotationX: 0, transformPerspective: 1500, transformOrigin: '50% 100%', rotation: r }, .5, 'back.out(1.6)']; }
  };
  var OUT = {
    flyL: { x: -1500 }, flyR: { x: 1500 }, flyU: { y: -1900 }, flyD: { y: 1900 }, shrink: { scale: 0 }
  };

  window.Collage = {
    snap: snap,
    scene: function (id, T0, D, fn) {
      var host = document.querySelector('[data-composition-id="' + id + '"]');
      var tl = gsap.timeline({ paused: true });
      var L = function (t) { return Math.max(0, snap(t - T0)); };
      var shake = host.querySelector('.shake');
      var els = host.querySelectorAll('.p');
      for (var i = 0; i < els.length; i++) (function (el, i) {
        var d = el.dataset, r = +d.r || 0, s = hash(i + id.length * 37 + T0 * 10);
        gsap.set(el, { rotation: r });
        var t = d.t != null ? L(+d.t) : 0, o = d.o != null ? L(+d.o) : null, fx = d.fx || 'slap';
        if (d.t != null && t > 0) {
          gsap.set(el, { autoAlpha: 0 });
          tl.set(el, { autoAlpha: 1 }, t);
          if (fx === 'wipe') {
            gsap.set(el, { clipPath: 'inset(-8% 100% -8% -8%)' });
            tl.fromTo(el, { clipPath: 'inset(-8% 100% -8% -8%)' }, { clipPath: 'inset(-8% -8% -8% -8%)', duration: .34, ease: stepE('power2.out', .34), immediateRender: false }, t);
          } else if (FX[fx]) {
            var a = FX[fx](el, r, s), to = Object.assign({}, a[1], { duration: a[2], ease: stepE(a[3], a[2]), immediateRender: false });
            tl.fromTo(el, a[0], to, t);
            if (fx === 'stamp' && shake) {
              tl.set(shake, { x: 9, y: -7 }, t + .17); tl.set(shake, { x: -6, y: 5 }, t + .25); tl.set(shake, { x: 0, y: 0 }, t + .34);
            }
          }
        }
        if (o != null) {
          var k = d.ofx || 'flyL';
          if (k === 'cut') tl.set(el, { autoAlpha: 0 }, o);
          else { tl.to(el, Object.assign({}, OUT[k], { duration: .25, ease: stepE('power2.in', .25), immediateRender: false }), o); tl.set(el, { autoAlpha: 0 }, o + .25); }
        }
        var b = el.querySelector(':scope > .b');
        if (b && d.boil !== '0') {
          var amp = d.boil === 's' ? .22 : .55, mv = d.boil === 's' ? .7 : 1.7, end = (o != null ? o : D) - t, n = Math.max(2, Math.round(end * 8));
          [['rotation', amp], ['x', mv], ['y', mv]].forEach(function (pr, j) {
            var f = {}, g = { duration: end, ease: noiseE(i * 11 + j * 53 + 3, n), immediateRender: false };
            f[pr[0]] = -pr[1]; g[pr[0]] = pr[1];
            tl.fromTo(b, f, g, t);
          });
        }
      })(els[i], i);

      var api = {
        L: L,
        to: function (sel, t, props, dur, ease) {
          dur = dur || .42;
          tl.to(sel, Object.assign({}, props, { duration: dur, ease: stepE(ease || 'power2.inOut', dur), immediateRender: false }), L(t));
        },
        from: function (sel, t, a, b, dur, ease) {
          dur = dur || .42; gsap.set(sel, a);
          tl.fromTo(sel, a, Object.assign({}, b, { duration: dur, ease: stepE(ease || 'power3.inOut', dur), immediateRender: false }), L(t));
        },
        set: function (sel, t, props) { tl.set(sel, props, L(t)); },
        init: function (sel, props) { gsap.set(sel, props); },
        draw: function (sel, t, dur) {
          gsap.set(sel, { strokeDashoffset: 1 });
          tl.to(sel, { strokeDashoffset: 0, duration: dur, ease: stepE('none', dur), immediateRender: false }, L(t));
        },
        spin: function (sel, t, deg, dur, ease) {
          tl.to(sel, { rotation: deg, duration: dur, ease: stepE(ease || 'none', dur), immediateRender: false }, L(t));
        },
        iris: function (sel, t, dur, cx, cy, seed) {
          var poly = function (R) {
            var pts = [], N = 34;
            for (var i = 0; i < N; i++) {
              var a = i / N * Math.PI * 2, j = 1 + (hash(i * 7 + seed) - .5) * .3;
              pts.push((cx + Math.cos(a) * R * j).toFixed(1) + 'px ' + (cy + Math.sin(a) * R * j).toFixed(1) + 'px');
            }
            return 'polygon(' + pts.join(',') + ')';
          };
          gsap.set(sel, { clipPath: poly(1) });
          tl.fromTo(sel, { clipPath: poly(1) }, { clipPath: poly(2600), duration: dur, ease: stepE('power2.in', dur), immediateRender: false }, L(t));
        }
      };
      if (fn) fn(tl, api);
      tl.set({}, {}, Math.max(0, D - .01));
      window.__timelines = window.__timelines || {};
      window.__timelines[id] = tl;
    }
  };
})();
