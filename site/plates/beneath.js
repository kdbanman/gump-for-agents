'use strict';
// ---- what lies beneath a face (NB 2026-11-18 "the noisy hull, rebuilt from outside", 2026-11-19 "the noisy hull, second round";
//      CLAIMS X4-X11). Every number is D.beneath: quotes checked by collect.py (update-2026-12-02.json, hull); the depth table
//      parsed from its quote. Computed here: e^(ln τ difference) as a factor of life. Grades are the ledger's level columns. ----
(function () {
  const B = D.beneath, dep = B.depth, H = $('#f-beneath');   // dep rows: d, nz, ±, nb, ±, nb − nz, ±, pooled, ±
  const CA = 'var(--s1)', CB = 'var(--s3)', CP = 'var(--ember)';
  $('#n-bn-p').textContent = B.setup[0];
  [[CA, 'the author’s code', true], [CB, 'the rebuild, written from its README', true], [CP, 'the two pooled', false]].forEach(([c, t, h]) => {
    const k = E('span', { class: 'key' }, $('#k-beneath')); E('span', { class: 'sw', style: (h ? 'background:var(--surface);border:2px solid ' + c : 'background:' + c) + ';border-radius:50%' }, k); k.appendChild(document.createTextNode(t)); });
  responsive(H, w => {
    const nar = w < 470;
    const f = frame(H, { w, h: 280, label: 'The watched face’s ln(lifetime) minus gump’s, against the depth d at which the coins start: about +0.67 at d = 1, +0.32 at 2, +0.11 at 3, then small, and zero within its error at 6; two codes agree',
      x: { d: [0.4, 6.6], ticks: [1, 2, 3, 4, 5, 6], fmt: v => 'd = ' + v, title: nar ? 'coins from d layers down' : 'the coins start d layers under the face' },
      y: { d: [-0.06, 0.74], ticks: [0, 0.2, 0.4, 0.6], fmt: v => v === 0 ? '0' : '+' + v.toFixed(1), title: 'ln τ longer than gump’s' }, m: { t: 22, r: 14, b: 38, l: 44 } });
    S('line', { x1: f.X(0.4), x2: f.X(6.6), y1: f.Y(0), y2: f.Y(0), stroke: 'var(--ink-3)', 'stroke-width': 1 }, f.svg);
    lab6(f, f.X(0.45), f.Y(0) - 6, 'gump, no coins', 'start', 't-mono');
    S('path', { class: 'ln', stroke: CP, 'stroke-width': 2, d: pathOf(f, dep.map(r => [r[0], r[7]])) }, f.svg);
    dep.forEach(r => {
      dot(f, r[0] - 0.16, r[1], CA, () => ['The author’s code, d = ' + r[0], sgn(r[1], 3) + ' ± ' + r[2].toFixed(3) + ' in ln τ'], { se: r[2], r: 3.4, hollow: true });
      dot(f, r[0] + 0.16, r[3], CB, () => ['The rebuild, d = ' + r[0], sgn(r[3], 3) + ' ± ' + r[4].toFixed(3) + ' in ln τ', 'its difference from the author’s: ' + sgn(r[5], 3) + ' ± ' + r[6].toFixed(3)], { se: r[4], r: 3.4, hollow: true });
      dot(f, r[0], r[7], CP, () => ['Coins from ' + r[0] + (r[0] === 1 ? ' layer' : ' layers') + ' under the face, pooled', sgn(r[7], 3) + ' ± ' + r[8].toFixed(3) + ' in ln τ', 'a life ' + Math.exp(r[7]).toFixed(2) + ' times gump’s'], { se: r[8], r: 5 });
    });
    const p1 = dep[0];
    lab6(f, f.X(1) + 10, f.Y(p1[7]) + 4, nar ? '×' + Math.exp(p1[7]).toFixed(2) : 'nearly twice as long (×' + Math.exp(p1[7]).toFixed(2) + ')', 'start', 't-strong');
  });
  tableView(H.parentNode, ['d', 'author’s code', '±', 'rebuild', '±', 'difference', '±', 'pooled', '±'], dep.map(r => [r[0], sgn(r[1], 3), r[2].toFixed(3), sgn(r[3], 3), r[4].toFixed(3), sgn(r[5], 3), r[6].toFixed(3), sgn(r[7], 3), r[8].toFixed(3)]));
  const ly = B.layers, st = B.setup, ag = B.agree;
  $('#x-beneath').textContent = 'Each point is the watched face’s ln(mean lifetime) minus gump’s (' + st[4] + ' ± ' + st[5] + ' at this size), from ' + fmtInt(st[2]) + ' generations of ' + st[3] + ' hulls a row; bars are one standard error. Two independent codes, on different seeds, agree row by row (χ² ' + ag[0] + ' on ' + ag[1] + '). Layer by layer, letting the coins into the first layer under the face adds ' + sgn(ly[0], 3) + ', the second ' + sgn(ly[2], 3) + ', the third ' + sgn(ly[4], 3) + ', the fourth and fifth ' + sgn(ly[6], 3) + ' and ' + sgn(ly[7], 3) + '; six layers down nothing is left. The first two layers carry five sixths of the effect. The coins never shorten the life.';
  const N = $('#n-beneath'), iso = B.iso, sv = B.seven;
  numTile(N, '×' + ly[10], 'the watched face’s life with coins directly under it (e^' + dep[0][7].toFixed(3) + '): fresh noise one layer down nearly doubles it.', ['meas', 'A: two codes']);
  numTile(N, '−' + iso[1] + '%', '± ' + iso[2] + '%: the change in the life of a ' + iso[0] + '-cell face when every cell six or more layers under it is a fresh coin every generation; at ' + iso[3] + ' cells +' + iso[4] + ' ± ' + iso[5] + '%, at ' + iso[6] + ' cells with a quarter of the noise +' + iso[7] + ' ± ' + iso[8] + '%. Six layers down, noise in place of the rule leaves the life as it was.', ['meas', 'A: two codes']);
  pmTile(numTile(N, '+' + sv[0], 'in ln τ for the other seven faces, of ' + sv[2] + ' cells, with coins three layers under them and a quarter of the noise: a face with noise close under it lives up to a fifth longer.', ['unchk', 'B−: one code']), ' ± ' + sv[1]);
  const sk = B.skin4, s84 = B.skin84, dn = B.dens;   // 2026-12-02: the other session's skin, rebuilt from outside; the 84-cell rows on two programs (CLAIMS X8, X11)
  pmTile(numTile(N, '+' + sk[2], 'in ln τ at ' + sk[7] + ' cells when four real layers are kept under every face and everything deeper is a fresh coin at the rule’s own density (+' + sk[0] + ' at ' + sk[6] + ' cells, +' + s84[0] + ' ± ' + s84[1] + ' at ' + sk[8] + '). Four layers are not a threshold: what they leave grows with the face. At ' + sk[8] + ' cells a fifth layer may still leave +' + s84[2] + ' ± ' + s84[3] + ', and a sixth leaves nothing that can be measured (+' + s84[4] + ' ± ' + s84[3] + '). A first reading of 3 to 4% at five and six layers is withdrawn: its control run read low by chance, and a second program reads lower.', ['meas', 'A: two codes at each size']), ' ± ' + sk[3]);
  pmTile(numTile(N, '+' + dn[2], 'in ln τ with the coins at the density of the layer they replace, against +' + dn[0] + ' ± ' + dn[1] + ' with fair coins (' + dn[4] + ' cells, coins at every depth): four fifths of the lengthening remains. Coins lengthen a life by being independent of the face above them, not by being dense.', ['meas', 'A: three codes']), ' ± ' + dn[3]);
  const li = (b, t) => { const e = E('li', {}, $('#l-beneath')); if (b) E('b', {}, e, b + ' '); e.appendChild(document.createTextNode(t)); };
  li('Two codes.', 'The other session’s chain, and a rebuild by a second agent written from its README, not from its code; the rebuild equals the reference stepper with the noise off and a slow reference with it on. The lead ran the rebuild’s depth series. One seed a code a depth; one size (63 cells) and one strength of noise for the profile. research/audit/REVIEW-blast-noisy.md; sh research/audit/blastnoisy/depth.sh, then python3 research/audit/blastnoisy/depth.py.');
  li('Beyond brute force.', 'A sampler that estimates a face’s death rate at sizes brute force cannot reach is exact where brute force can check it (45, 63 and 84 cells); at 108 cells its error is not to be trusted, so no larger face is decided by it.');
  li('Open:', 'how many real layers a face needs as it grows (open problem 9 (r)). One face with three real layers under it and every other cell a coin lives +' + B.chain[0] + ' and +' + B.chain[2].toFixed(4) + ' longer in ln τ (45 and 63 cells), so “one finite chain for each face” does not hold as the other session first worded it; what comes close keeps four layers under all eight faces. Earlier, in “Where the exponent lives”, the bulk under a face was thrown away and the face cut out; here the whole hull runs and the coins are dropped into it.');
  li('Your note of 2026-11-15', '(does a layer care whether rule or noise is beneath it): six layers down, not at all; within two layers it does, and it lives longer for the noise.');
})();
