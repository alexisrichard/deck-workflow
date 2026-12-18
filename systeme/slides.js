/* Moteur des slides. Lié par chaque deck, jamais copié.
 *
 * Structure attendue :
 *   <div class="frame"><div class="slide">…</div></div>   une par slide, dans l'ordre
 *   <div class="lbl">…</div>                               étiquette facultative, à l'écran seulement
 *   .meta, .doc                                            habillage de la bibliothèque, à l'écran seulement
 *   <div class="pnum" data-auto></div>                     numéro de page, rempli dans l'ordre
 *   data-hide-in="court"                                   sur .frame ou .lbl : retiré quand ?v=court
 *
 * Paramètres d'adresse :
 *   ?v=<nom>        variante : retire chaque élément dont data-hide-in contient <nom>
 *   ?render         pile native 1680x1050, sans habillage, pour les captures
 *   ?only=N         garde la slide N (à partir de 1, comptée après le filtre de variante)
 *   ?range=A-B      garde les slides A à B, pour l'export PDF par lots
 *   ?controle       ajoute <script id="controle"> : la liste JSON des débordements et des fichiers absents
 *
 * Flèches : <svg class="wires" data-wires='[…]'> dans un schéma positionné.
 * Chaque flèche : {a:[nœud,côté,t], b:[nœud,côté,t], mode, main, both, dashed, label}. Un nœud est un
 * élément qui porte data-node="…" dans le même schéma. Modes : v (coude, vertical d'abord, par défaut),
 * h (horizontal de a vers le x de b), up (vertical de a vers le y de b), r (contourne par la droite),
 * hv (horizontal, vertical à mi-chemin, puis entre dans b à l'horizontale),
 * lv (sort de a par la gauche de `off` px, descend, entre dans b par la gauche).
 * oob: true trace un chemin hors circuit, en pointillé, dans la deuxième couleur d'accent.
 */
(function () {
  var q = new URLSearchParams(location.search);
  var root = document.documentElement;
  var v = q.get('v');

  function drawWires() {
    document.querySelectorAll('svg.wires[data-wires]').forEach(function (svg) {
      var root = svg.parentElement, NS = 'http://www.w3.org/2000/svg';
      var o = root.getBoundingClientRect(), s = (o.width / root.offsetWidth) || 1;
      function pt(id, side, t) {
        var e = root.querySelector('[data-node="' + id + '"]'); if (!e) return null;
        var r = e.getBoundingClientRect(); t = (t == null) ? 0.5 : t;
        var x = (r.left - o.left) / s, y = (r.top - o.top) / s, w = r.width / s, h = r.height / s;
        if (side === 'top') return [x + w * t, y];
        if (side === 'bottom') return [x + w * t, y + h];
        if (side === 'left') return [x, y + h * t];
        return [x + w, y + h * t];
      }
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      var defs = document.createElementNS(NS, 'defs');
      var jeton = getComputedStyle(document.documentElement);
      function c(n) { return jeton.getPropertyValue(n).trim(); }
      var COL = {main: c('--encre'), sec: c('--pale'), oob: c('--accent-2')};
      defs.innerHTML = ['main', 'sec', 'oob'].map(function (k) {
        return '<marker id="wh-' + k + '" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">' +
          '<path d="M2 1L8 5L2 9" fill="none" stroke="' + COL[k] + '" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></marker>';
      }).join('');
      svg.appendChild(defs);
      JSON.parse(svg.getAttribute('data-wires')).forEach(function (w) {
        var a = pt.apply(null, w.a), b = pt.apply(null, w.b), d, lx, ly;
        if (!a || !b) return;
        if (w.mode === 'h') { d = 'M' + a[0] + ' ' + a[1] + ' H' + b[0]; lx = a[0] + 8; ly = a[1] - 7; }
        else if (w.mode === 'up') { d = 'M' + a[0] + ' ' + a[1] + ' V' + b[1]; lx = a[0] + 8; ly = (a[1] + b[1]) / 2 + 4; }
        else if (w.mode === 'hv') { var xm = a[0] + (b[0] - a[0]) * (w.at || 0.5); d = 'M' + a[0] + ' ' + a[1] + ' H' + xm + ' V' + b[1] + ' H' + b[0]; lx = a[0] + 8; ly = a[1] - 7; }
        else if (w.mode === 'lv') { var xl = Math.min(a[0], b[0]) - (w.off || 16); d = 'M' + a[0] + ' ' + a[1] + ' H' + xl + ' V' + b[1] + ' H' + b[0]; lx = xl + 6; ly = b[1] - 8; }
        else if (w.mode === 'r') { var xr = Math.max(a[0], b[0]) + 12; d = 'M' + a[0] + ' ' + a[1] + ' H' + xr + ' V' + b[1] + ' H' + (b[0] + 1); lx = xr + 6; ly = (a[1] + b[1]) / 2; }
        else if (Math.abs(a[0] - b[0]) < 2) { d = 'M' + a[0] + ' ' + a[1] + ' V' + b[1]; lx = a[0] + 8; ly = (a[1] + b[1]) / 2 + 4; }
        else { var ym = a[1] + (b[1] - a[1]) * 0.5; d = 'M' + a[0] + ' ' + a[1] + ' V' + ym + ' H' + b[0] + ' V' + b[1]; lx = Math.max(a[0], b[0]) + 8; ly = ym + 4; }
        var p = document.createElementNS(NS, 'path'), k = w.oob ? 'oob' : (w.main ? 'main' : 'sec');
        p.setAttribute('d', d); p.setAttribute('fill', 'none');
        p.setAttribute('stroke', COL[k]); p.setAttribute('stroke-width', w.main || w.oob ? '2.2' : '1.6');
        if (w.dashed || w.oob) p.setAttribute('stroke-dasharray', w.oob ? '7 5' : '4 4');
        p.setAttribute('marker-end', 'url(#wh-' + k + ')');
        if (w.both) p.setAttribute('marker-start', 'url(#wh-' + k + ')');
        svg.appendChild(p);
        if (w.lpos === 'start') ly = a[1] + 13;
        if (w.lpos === 'end') ly = b[1] - 5;
        if (w.label) {
          var t = document.createElementNS(NS, 'text');
          t.setAttribute('x', lx); t.setAttribute('y', ly); t.setAttribute('fill', w.oob ? COL.oob : c('--discret'));
          if (w.oob) t.setAttribute('font-weight', '600');
          t.setAttribute('font-family', c('--mono')); t.setAttribute('font-size', '11');
          t.setAttribute('letter-spacing', '0.06em'); t.textContent = w.label; svg.appendChild(t);
        }
      });
    });
  }
  function wires() { drawWires(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawWires); }


  // Contrôle mécanique : ce qui sort de la slide, de sa zone ou de sa boîte.
  function controle() {
    var res = [];
    document.querySelectorAll('.frame .slide').forEach(function (s, i) {
      var S = s.getBoundingClientRect(), k = S.width / 1680 || 1, vus = [];
      function note(el, quoi, px) {
        if (px <= 3 || vus.some(function (v) { return v.contains(el); })) return;
        vus.push(el);
        res.push({slide: i + 1, probleme: quoi, px: Math.round(px), element: '.' + (el.getAttribute('class') || el.tagName),
          texte: (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 70)});
      }
      var zones = s.querySelectorAll('.zone');
      s.querySelectorAll('*').forEach(function (el) {
        if (el.closest('svg') || el.matches('.page,.rule,.hero,.carte-pleine,.vs-slice')) return;
        var r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
        note(el, 'sort de la slide', Math.max(r.right - S.right, r.bottom - S.bottom, S.left - r.left, S.top - r.top) / k);
        zones.forEach(function (z) {
          if (z === el || !z.contains(el)) return;
          var Z = z.getBoundingClientRect();
          note(el, 'sort de la zone', Math.max(r.bottom - Z.bottom, r.right - Z.right) / k);
        });
        var st = getComputedStyle(el);
        if (st.display !== 'inline' && el.textContent.trim()) {
          var direct = Array.prototype.some.call(el.childNodes, function (c) { return c.nodeType === 3 && c.textContent.trim(); });
          if (direct && el.scrollWidth > el.clientWidth && !el.closest('.divider-text')) note(el, 'texte plus large que sa boîte', el.scrollWidth - el.clientWidth);
          if (el.scrollHeight - el.clientHeight > 8 && el.matches('.card,.col,.rung,.layer,.st,.ls,.vs-c,.chg,.lcol,.kt,.uc,.pp,.acell'))
            note(el, 'texte plus haut que sa boîte', el.scrollHeight - el.clientHeight);
        }
      });
    });
    var out = document.createElement('script');
    out.type = 'application/json'; out.id = 'controle'; 
    // images et styles liés mais absents
    var abs = Array.prototype.filter.call(document.images, function (i) { return !i.naturalWidth; }).map(function (i) { return i.getAttribute('src'); })
      .concat(Array.prototype.filter.call(document.querySelectorAll('link[rel="stylesheet"]'), function (l) { return !l.sheet; }).map(function (l) { return l.getAttribute('href'); }));
    out.textContent = JSON.stringify({slides: document.querySelectorAll('.frame').length, debordements: res, absents: abs}).replace(/</g, '\\u003c');
    document.body.appendChild(out);
  }

  if (v) {
    document.querySelectorAll('[data-hide-in]').forEach(function (el) {
      if (el.getAttribute('data-hide-in').split(/\s+/).indexOf(v) !== -1) el.remove();
    });
  }

  // numéroter avant de retirer des slides (only, range) : les numéros restent justes
  document.querySelectorAll('.frame').forEach(function (f, i) {
    f.querySelectorAll('.pnum[data-auto]').forEach(function (p) {
      p.textContent = ('0' + (i + 1)).slice(-2);
    });
  });

  var frames = Array.prototype.slice.call(document.querySelectorAll('.frame'));
  var keep = null;
  if (q.get('only')) { var n = +q.get('only'); keep = [n, n]; }
  if (q.get('range')) { var r = q.get('range').split('-'); keep = [+r[0], +(r[1] || r[0])]; }
  if (keep) {
    frames.forEach(function (f, i) {
      if (i + 1 < keep[0] || i + 1 > keep[1]) {
        var prev = f.previousElementSibling;
        if (prev && (prev.classList.contains('lbl') || prev.classList.contains('meta'))) prev.remove();
        var tpl = f.closest('.tpl'); (tpl && tpl !== document.body ? tpl : f).remove();
      }
    });
  }

  if (q.has('render') || q.has('controle') || keep) {
    root.setAttribute('data-render', '1');
    document.querySelectorAll('.lbl, .meta, .doc').forEach(function (el) { el.remove(); });
    wires();
    if (q.has('controle')) (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () {
      if (document.readyState === 'complete') controle(); else window.addEventListener('load', controle);
    });
    return;
  }

  function fit() {
    document.querySelectorAll('.frame').forEach(function (f) {
      var s = f.querySelector('.slide');
      if (s) s.style.transform = 'scale(' + (f.clientWidth / 1680) + ')';
    });
  }
  fit();
  wires();
  window.addEventListener('resize', fit);
})();
