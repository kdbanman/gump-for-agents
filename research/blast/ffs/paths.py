#!/usr/bin/env python3
"""How a face dies, from the death paths written by ffs.c (env FFS_PATHS, FFS_NPATH).

    python3 research/blast/ffs/paths.py FILE [FILE ...]      (files of one face size)

Each PATH is one final success of a replication: the watched face's population (POPS) and its cells (FACE, one hex
frame a generation, bit i = face cell i of the CELL lines) from up to 96 generations before the basin crossing to the
generation the face is empty. Paths of one replication share ancestors: the number of distinct basin ancestors and
the effective number of families (sum n)^2 / sum n^2 are printed; statistics are over paths, each with weight 1
(the estimator's own weighting of the death ensemble).
"""
import sys, collections
import numpy as np

def load(files):
    cells = {}; paths = []; R = A = None
    for f in files:
        cur = None
        for l in open(f):
            t = l.split()
            if not t: continue
            if t[0] == 'GEOM': R = int(t[2]); A = int(t[4])
            elif t[0] == 'CELL': cells[int(t[1])] = (int(t[2]), int(t[3]), int(t[4]))
            elif t[0] == 'PATH': cur = dict(fam=(f, int(t[2]), int(t[6])))
            elif t[0] == 'POPS': cur['pops'] = np.array(t[1:], dtype=np.int16)
            elif t[0] == 'FACE':
                raw = np.frombuffer(bytes.fromhex(''.join(t[1:])), dtype=np.uint8).reshape(len(t) - 1, -1)
                cur['face'] = np.unpackbits(raw, axis=1, bitorder='little')[:, :A].astype(bool); paths.append(cur)
    return R, A, np.array([cells[i] for i in range(A)]), paths

def q(x, ps=(10, 25, 50, 75, 90)): return ' '.join(f'{v:.1f}' for v in np.percentile(x, ps))

def main():
    R, A, co, paths = load(sys.argv[1:])
    paths = [p for p in paths if len(p['pops']) >= 60 and p['pops'][-1] == 0 and (p['face'].sum(1) == p['pops']).all()]
    n = len(paths); fam = collections.Counter(p['fam'] for p in paths); sz = np.array(list(fam.values()), float)
    print(f'R {R} A {A}: {n} death paths, {len(fam)} distinct basin ancestors, effective families {sz.sum() ** 2 / (sz ** 2).sum():.1f}, largest family {sz.max() / n:.3f}')
    np.set_printoptions(precision=1, suppress=True, linewidth=250)
    L = 40; P = np.array([p['pops'][-L:] for p in paths], float)
    pbar = np.mean([p['pops'][:20].mean() for p in paths])           # 40+ generations before death: the living state
    print(f'mean population 40+ generations before death (the living face): {pbar:.2f} = {pbar / A:.3f} A')
    print('mean population, last 40 generations (the last is the empty face):'); print(P.mean(0))
    print('  as a share of the living mean:'); print(np.round(P.mean(0) / pbar, 2))
    # single paths
    drop = np.array([(-np.diff(p['pops'][-13:])).max() for p in paths]); tdrop = np.array([12 - np.argmax(-np.diff(p['pops'][-13:])) for p in paths])
    print(f'largest one-generation fall in the last 12 generations: quantiles 10/25/50/75/90 = {q(drop)} cells = {np.median(drop) / pbar:.2f} of the living mean (median); it ends {q(tdrop, (25, 50, 75))} generations before the empty face')
    mx = np.array([p['pops'][-13:].max() for p in paths]); tmx = np.array([12 - np.argmax(p['pops'][-13:]) for p in paths])
    print(f'highest population in the last 12 generations: quantiles {q(mx)} = {np.median(mx) / A:.3f} A (median); share of paths with a generation >= 0.60 A: {(mx >= 0.6 * A).mean():.3f}, >= 0.65 A: {(mx >= 0.65 * A).mean():.3f}, >= 0.70 A: {(mx >= 0.7 * A).mean():.3f}')
    bef = np.array([p['pops'][-13:][np.argmax(-np.diff(p['pops'][-13:]))] for p in paths]); aft = bef - drop
    print(f'  population just before that fall: quantiles {q(bef)} = {np.median(bef) / pbar:.2f} of the living mean (median), {np.median(bef) / A:.3f} A; just after: {q(aft)} = {np.median(aft) / pbar:.2f} of the mean')
    tl = []
    for p in paths:
        idx = np.where(p['pops'] >= pbar)[0]; tl.append(len(p['pops']) - 1 - idx[-1] if len(idx) else 999)
    tl = np.array(tl); print(f'generations from the last population >= the living mean to the empty face: quantiles {q(tl)}')
    for frac in (0.75, 0.5, 0.25):
        tt = []
        for p in paths:
            idx = np.where(p['pops'] >= frac * pbar)[0]; tt.append(len(p['pops']) - 1 - idx[-1] if len(idx) else 999)
        print(f'  from the last population >= {frac:.2f} of the mean: quantiles {q(np.array(tt))}')
    # geometry: rows from the nearest edge (min coordinate // 2), plane coordinates
    mn = co.min(1); row = mn // 2; nrow = row.max() + 1
    e1 = np.array([1, -1, 0]) / np.sqrt(2); e2 = np.array([1, 1, -2]) / np.sqrt(6); xy = np.stack([co @ e1, co @ e2], 1); xy -= xy.mean(0)
    srt = np.sort(co, 1); corner = (srt[:, 1] <= 3)          # two small coordinates: at a corner
    live = np.mean([p['face'][:20].mean(0) for p in paths], 0)       # per-cell occupancy in the living state
    print('rows from the nearest edge: cells per row', [int((row == r).sum()) for r in range(nrow)], '; corner cells', int(corner.sum()))
    print('living occupancy by row:', np.round([live[row == r].mean() for r in range(nrow)], 3), ' corners', round(live[corner].mean(), 3))
    print('occupancy relative to the living state, by row (columns) and generations before the empty face (lines):')
    for s in (20, 14, 10, 8, 6, 5, 4, 3, 2, 1):
        occ = np.mean([p['face'][-1 - s] for p in paths], 0)
        print(f'  -{s:2d}: all {occ.mean() / live.mean():.3f} | ' + ' '.join(f'{occ[row == r].mean() / live[row == r].mean():.3f}' for r in range(nrow)) + f' | corners {occ[corner].mean() / live[corner].mean():.3f}')
    # lopsidedness: the centroid of the live cells at the first generation with population <= half the living mean,
    # against the same count of cells drawn from a living frame (random thinning of the path's own early frame)
    rng = np.random.default_rng(1); rg = np.sqrt((xy ** 2).sum(1).mean()); dd = []; d0 = []
    for p in paths:
        idx = np.where(p['pops'] <= 0.5 * pbar)[0]; idx = idx[idx > 20]
        if not len(idx): continue
        f = p['face'][idx[0]]; k = int(f.sum())
        if k < 3: continue
        dd.append(np.linalg.norm(xy[f].mean(0)) / rg)
        g = np.where(p['face'][5])[0]
        if len(g) >= k: d0.append(np.linalg.norm(xy[rng.choice(g, k, replace=False)].mean(0)) / rg)
    dd = np.array(dd); d0 = np.array(d0)
    print(f'lopsidedness at half the living mean (distance of the live cells\' centroid from the face centre / the face\'s radius of gyration): dying median {np.median(dd):.3f}, a living frame thinned to the same count {np.median(d0):.3f}; share of dying faces beyond the thinned 95th percentile: {(dd > np.percentile(d0, 95)).mean():.3f}')
    # do the two halves of the face fall together? halves by the median of the projection on three in-plane axes
    # (0, 60, 120 degrees); t_half = generations before the empty face of the last generation at which a half still
    # holds >= half its living population
    dts = []
    for p in paths:
        F = p['face'][-41:]; T = F.shape[0]; dv = []
        for ang in (0, np.pi / 3, 2 * np.pi / 3):
            pr = xy @ np.array([np.cos(ang), np.sin(ang)]); h1 = pr > np.median(pr); h2 = pr < np.median(pr); th = []
            for h in (h1, h2):
                lv = live[h].sum(); c = F[:, h].sum(1); idx = np.where(c >= 0.5 * lv)[0]; th.append(T - 1 - idx[-1] if len(idx) else T)
            dv.append(abs(th[0] - th[1]))
        dts.append((max(dv), np.mean(dv)))
    dts = np.array(dts, float)
    print(f'two halves of the face (three cuts): difference between the generations at which each half last holds half its living population: largest of the three cuts, quantiles {q(dts[:, 0])}; mean of the three, median {np.median(dts[:, 1]):.2f}; share of deaths with the largest difference <= 1 generation: {(dts[:, 0] <= 1).mean():.3f}')
    # order of emptying: for each cell the last generation it is alive (generations before the empty face); a plane fit
    # over the face (a front sweeping in one direction gives a gradient), against the same fit with cells shuffled
    r2 = []; r2n = []; span = []; byrow = np.zeros(nrow); slopes = []
    X = np.column_stack([np.ones(A), xy])
    for p in paths:
        F = p['face'][-31:]; T = F.shape[0]
        last = np.where(F.any(0), np.argmax(F[::-1], axis=0), 30).astype(float)   # generations before the empty face (30: not alive in the window)
        b, res, *_ = np.linalg.lstsq(X, last, rcond=None); fit = X @ b
        tot = ((last - last.mean()) ** 2).sum()
        if tot == 0: continue
        r2.append(1 - ((last - fit) ** 2).sum() / tot); slopes.append(np.linalg.norm(b[1:]))
        sh = rng.permutation(last); b2 = np.linalg.lstsq(X, sh, rcond=None)[0]; r2n.append(1 - ((sh - X @ b2) ** 2).sum() / tot)
        span.append(np.percentile(last, 90) - np.percentile(last, 10)); byrow += [last[row == r].mean() for r in range(nrow)]
    print(f'last generation alive, per cell (generations before the empty face): 10-90% spread within a face, median over paths {np.median(span):.1f}; mean by row from the edge', np.round(byrow / len(r2), 2))
    print(f'  share of its variance within a face explained by a plane (a one-directional sweep): median {np.median(r2):.3f}, mean {np.mean(r2):.3f}; cells shuffled: median {np.median(r2n):.3f}, mean {np.mean(r2n):.3f}; fitted gradient: median {np.median(slopes):.2f} generations per doubled unit (1 = one generation per half cube)')

if __name__ == '__main__':
    main()
