#!/usr/bin/env python3
"""Fits of ln tau_face = a + c A + alpha ln A to the loop^2 12 tubes' lifetimes (the project's anchors: BRIEF-COMMON.md,
BRIEF-2026-12-02.md; 78 cells from research/wrap/data/runs.csv).  python3 research/blast/ffsw/tubefit.py [gpu|cpu|none]"""
import sys
import numpy as np
which = sys.argv[1] if len(sys.argv) > 1 else 'none'
pts = [(78, 16.0932, 0.0093), (84, 17.3175, 0.0031), (96, 19.7405, 0.0059), (108, 22.1557, 0.0121), (126, 25.7572, 0.0320), (132, 26.9057, 0.0584)]
if which == 'gpu': pts.append((120, 24.5086, 0.0169))
if which == 'cpu': pts.append((120, 24.594, 0.040))
pts.sort(); A, y, s = map(np.array, zip(*pts))
print('points:', ', '.join(f'{a}: {v:.4f} +- {e:.4f}' for a, v, e in pts))
def fit(cols):
    X = np.stack(cols, 1); W = X / s[:, None]; p = np.linalg.lstsq(W, y / s, rcond=None)[0]
    cov = np.linalg.inv(W.T @ W); chi = (((X @ p - y) / s) ** 2).sum(); return p, np.sqrt(np.diag(cov)), chi
for name, cols in (('alpha = 0', [np.ones_like(A, float), A]), ('alpha = 1', None), ('alpha free', [np.ones_like(A, float), A, np.log(A)])):
    if cols is None:
        X = np.stack([np.ones_like(A, float), A], 1); W = X / s[:, None]; p = np.linalg.lstsq(W, (y - np.log(A)) / s, rcond=None)[0]
        chi = (((X @ p + np.log(A) - y) / s) ** 2).sum(); er = np.sqrt(np.diag(np.linalg.inv(W.T @ W)))
        f = lambda a: p[0] + p[1] * a + np.log(a)
        print(f'{name}: a = {p[0]:.3f}, c = {p[1]:.5f} +- {er[1]:.5f}, chi2 = {chi:.2f} on {len(A) - 2} dof; at 120: {f(120):.3f}; 162: {f(162):.2f}, 198: {f(198):.2f}, 240: {f(240):.2f}')
    else:
        p, er, chi = fit(cols); f = lambda a: p[0] + p[1] * a + (p[2] * np.log(a) if len(p) > 2 else 0)
        print(f'{name}: a = {p[0]:.3f}, c = {p[1]:.5f} +- {er[1]:.5f}' + (f', alpha = {p[2]:.2f} +- {er[2]:.2f}' if len(p) > 2 else '') + f', chi2 = {chi:.2f} on {len(A) - len(p)} dof; at 120: {f(120):.3f}; 162: {f(162):.2f}, 198: {f(198):.2f}, 240: {f(240):.2f}')
