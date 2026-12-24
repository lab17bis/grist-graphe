/*
 * Dispositions calculées de grist-graphe, en pixels, sans dessin :
 *   ensembles  chaque groupe tient dans un cercle, les cercles ne se touchent pas ;
 *   cercles    un acteur au centre, les autres sur des anneaux selon le nombre d'intermédiaires.
 * Même résultat à chaque affichage pour les mêmes données.
 */
(function (global) {
  'use strict';

  // groupes : [{ cle, membres: [{ id }] }] ; positions : { id: [x, y] } (disposition en force) ; taille(x) : diamètre d'un acteur.
  // Renvoie { cercles: { cle: { x, y, r } }, acteurs: { id: [x, y] }, facteur }.
  function ensembles(groupes, positions, taille, W, H) {
    // Le nom du groupe garde sa taille à l'écran : si tout est réduit, il faut lui réserver plus de place. D'où deux passes.
    var r = calculer(groupes, positions, taille, W, H, 34);
    return r.echelle && r.echelle < 0.95 ? calculer(groupes, positions, taille, W, H, 34 / r.echelle) : r;
  }
  function calculer(groupes, positions, taille, W, H, ENTETE) {
    var MARGE = 14, noms = 14;
    var G = groupes.map(function (g) {
      var aire = 0, cx = 0, cy = 0, n = 0;
      g.membres.forEach(function (x) { var t = taille(x) + 30; aire += t * t; var p = positions[x.id]; if (p) { cx += p[0]; cy += p[1]; n++; } });
      return { cle: g.cle, membres: g.membres, r: Math.max(44, Math.sqrt(aire / Math.PI) * 1.28 + noms), x: n ? cx / n : 0, y: n ? cy / n : 0 };
    });
    if (!G.length) return { cercles: {}, acteurs: {}, facteur: 1 };
    // Départ : les centres de la disposition en force, étirés au format de la zone.
    var bx = boite(G), k = Math.sqrt(G.reduce(function (a, g) { return a + g.r * g.r; }, 0)) * 1.6 / Math.max(1, Math.max(bx.l, bx.h));
    var etire = Math.sqrt(W / Math.max(1, H));
    G.forEach(function (g, i) { g.x = (g.x - bx.cx) * k * etire + i * 0.01; g.y = (g.y - bx.cy) * k / etire; });
    // Les cercles s'écartent s'ils se touchent, et se rapprochent du centre sinon.
    for (var it = 0; it < 400; it++) {
      var tire = 0.012 * (1 - it / 420);
      G.forEach(function (g) { g.x -= g.x * tire / etire; g.y -= g.y * tire * etire; });
      for (var i = 0; i < G.length; i++) for (var j = i + 1; j < G.length; j++) {
        var a = G[i], b = G[j], dx = b.x - a.x, dy = b.y - a.y, ecart = ENTETE + 4;
        var d = Math.sqrt(dx * dx + dy * dy) || 0.01, manque = a.r + b.r + ecart - d;
        if (manque > 0) { var ux = dx / d, uy = dy / d; a.x -= ux * manque / 2; a.y -= uy * manque / 2; b.x += ux * manque / 2; b.y += uy * manque / 2; }
      }
    }
    var x1 = Infinity, x2 = -Infinity, y1 = Infinity, y2 = -Infinity;
    G.forEach(function (g) { x1 = Math.min(x1, g.x - g.r); x2 = Math.max(x2, g.x + g.r); y1 = Math.min(y1, g.y - g.r - ENTETE); y2 = Math.max(y2, g.y + g.r); });
    var e = Math.min((W - 2 * MARGE) / (x2 - x1), (H - 2 * MARGE) / (y2 - y1), 1.35);
    var ox = (W - (x2 - x1) * e) / 2 - x1 * e, oy = (H - (y2 - y1) * e) / 2 - y1 * e, f = Math.max(0.42, Math.min(1, e));
    var res = { cercles: {}, acteurs: {}, facteur: f, echelle: e };
    G.forEach(function (g) {
      var c = { x: g.x * e + ox, y: g.y * e + oy, r: g.r * e };
      res.cercles[g.cle] = c;
      placerMembres(g.membres, positions, function (x) { return taille(x) * f; }, c).forEach(function (p) { res.acteurs[p.id] = [p.x, p.y]; });
    });
    return res;
  }
  function boite(l) {
    var x1 = Infinity, x2 = -Infinity, y1 = Infinity, y2 = -Infinity;
    l.forEach(function (p) { x1 = Math.min(x1, p.x); x2 = Math.max(x2, p.x); y1 = Math.min(y1, p.y); y2 = Math.max(y2, p.y); });
    return { cx: (x1 + x2) / 2, cy: (y1 + y2) / 2, l: x2 - x1, h: y2 - y1 };
  }
  // Les membres gardent leur place relative ; ils s'écartent les uns des autres et restent dans le cercle.
  function placerMembres(membres, positions, taille, c) {
    var P = membres.map(function (x, i) { var p = positions[x.id] || [Math.cos(i * 2.4) * (i + 1), Math.sin(i * 2.4) * (i + 1)]; return { id: x.id, x: p[0], y: p[1], t: taille(x) }; });
    if (P.length === 1) { P[0].x = c.x; P[0].y = c.y; return P; }
    var b = boite(P), utile = c.r - 16, k = utile * 1.5 / Math.max(1, Math.max(b.l, b.h));
    P.forEach(function (p, i) { p.x = (p.x - b.cx) * k + (i % 3) * 0.02; p.y = (p.y - b.cy) * k; });
    var pas = Math.sqrt(Math.PI * utile * utile / P.length) * 0.92;
    for (var it = 0; it < 160; it++) {
      for (var i = 0; i < P.length; i++) for (var j = i + 1; j < P.length; j++) {
        var dx = P[j].x - P[i].x, dy = P[j].y - P[i].y, d = Math.sqrt(dx * dx + dy * dy) || 0.01, mini = Math.max(pas, (P[i].t + P[j].t) / 2 + 8);
        if (d < mini) { var m = (mini - d) / 2 * 0.5; dx /= d; dy /= d; P[i].x -= dx * m; P[i].y -= dy * m; P[j].x += dx * m; P[j].y += dy * m; }
      }
      // Un peu de place gardée en bas du cercle : le nom d'un acteur s'écrit sous lui.
      P.forEach(function (p) { var r = Math.sqrt(p.x * p.x + p.y * p.y), max = Math.max(6, utile - p.t / 2 - (p.y > 0 ? 8 : 0)); if (r > max) { p.x *= max / r; p.y *= max / r; } });
    }
    P.forEach(function (p) { p.x += c.x; p.y += c.y; });
    return P;
  }

  // Anneaux autour d'un acteur. ar : [{ source: { id }, target: { id }, force }]. Trois anneaux au plus.
  // Renvoie { anneaux: [{ rx, ry, n }], niveau: { id: 0..3 }, acteurs: { id: [x, y] }, parent: { id: id }, comptes: [n1, n2, n3], plusLoin, sansChemin }.
  function cercles(centre, xs, ar, W, H) {
    var adj = {}, vis = {}, NIV = 3;
    xs.forEach(function (x) { vis[x.id] = x; });
    ar.forEach(function (a) {
      if (!vis[a.source.id] || !vis[a.target.id]) return;
      (adj[a.source.id] = adj[a.source.id] || {})[a.target.id] = Math.max(a.force || 1, (adj[a.source.id] || {})[a.target.id] || 0);
      (adj[a.target.id] = adj[a.target.id] || {})[a.source.id] = Math.max(a.force || 1, (adj[a.target.id] || {})[a.source.id] || 0);
    });
    var niveau = {}, parent = {}, file = [centre.id], enfants = {}; niveau[centre.id] = 0;
    while (file.length) {
      var c = file.shift();
      Object.keys(adj[c] || {}).sort(function (a, b) { return adj[c][b] - adj[c][a] || String(vis[a].nom).localeCompare(String(vis[b].nom), 'fr'); }).forEach(function (v) {
        if (niveau[v] === undefined) { niveau[v] = niveau[c] + 1; parent[v] = c; (enfants[c] = enfants[c] || []).push(v); file.push(v); }
      });
    }
    var comptes = [0, 0, 0], plusLoin = 0, atteints = Object.keys(niveau).length - 1;
    Object.keys(niveau).forEach(function (id) { var n = niveau[id]; if (n >= 1 && n <= NIV) comptes[n - 1]++; else if (n > NIV) plusLoin++; });
    var nb = comptes[2] ? 3 : comptes[1] ? 2 : 1, anneaux = [], acteurs = {};
    var RX = W / 2 - 12, RY = H / 2 - 12;
    // Le premier cercle s'élargit avec le nombre de contacts directs, pour que leurs noms tiennent.
    var r1 = nb === 1 ? 1 : Math.min(nb === 2 ? 0.62 : 0.52, 0.32 + 0.018 * comptes[0]), bords = [0, r1];
    for (var i = 0; i < nb; i++) { if (i) bords.push(r1 + (1 - r1) * i / (nb - 1)); anneaux.push({ rx: RX * bords[i + 1], ry: RY * bords[i + 1], n: comptes[i] }); }
    // Chaque branche reçoit un secteur selon le nombre d'acteurs qu'elle porte : les liens se croisent peu.
    function poids(id) { return niveau[id] >= nb ? 1 : Math.max(1, (enfants[id] || []).reduce(function (a, e) { return a + poids(e); }, 0)); }
    function placer(id, a1, a2) {
      var n = niveau[id];
      if (n) {
        var a = (a1 + a2) / 2, k = bords[n - 1] + (bords[n] - bords[n - 1]) * (n === 1 ? 0.7 : 0.52);
        acteurs[id] = [W / 2 + Math.cos(a) * RX * k, H / 2 + Math.sin(a) * RY * k];
      } else acteurs[id] = [W / 2, H / 2];
      if (n >= nb) return;
      var e = enfants[id] || [], total = e.reduce(function (s, x) { return s + poids(x); }, 0), p = a1;
      e.forEach(function (x) { var l = (a2 - a1) * poids(x) / total; placer(x, p, p + l); p += l; });
    }
    // Le haut de chaque anneau reste libre : son nom s'y écrit.
    placer(centre.id, -Math.PI / 2 + 0.24, Math.PI * 1.5 - 0.24);
    return { anneaux: anneaux, niveau: niveau, acteurs: acteurs, parent: parent, comptes: comptes, plusLoin: plusLoin, sansChemin: xs.length - 1 - atteints };
  }

  global.DispositionsGraphe = { ensembles: ensembles, cercles: cercles };
})(typeof window !== 'undefined' ? window : globalThis);
