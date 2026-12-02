#!/usr/bin/env python3
"""The game of PROOF.md section 2 for segments of up to ~21 cells, through the C engine gamec.c (float64)
[computed, float64; not a proof].  Same geometry and conventions as game2.py (which it is checked against:
`python3 game18.py check`).

    python3 game18.py check                               gamec against game2 on 12-cell segments, 3 densities, 6 steps
    python3 game18.py nec w K Tmax rho1 rho2 [H]          f0 = 1[some half empty]: lo, nec, hi for T = 1..Tmax
                                                          on the tube (H,K) (H = 1 by default)
    python3 game18.py H w K T eps rho1 rho2               the largest H by deletion (game2.largest_H with this engine)
    python3 game18.py star w K T lo hi iters rho1 rho2    eps*(T) = the least eps for which some H gives S(w/2, T, H, eps),
                                                          by bisection on eps (the largest H for eps is a subset of the
                                                          largest H for any larger eps, so each run starts from the last)
"""
import os, sys, ctypes, subprocess, time
import numpy as np
import game2

HERE = os.path.dirname(os.path.abspath(__file__))
SO = os.path.join(HERE, '__pycache__', 'gamec.so')
if not os.path.exists(SO) or os.path.getmtime(SO) < os.path.getmtime(os.path.join(HERE, 'gamec.c')):
    os.makedirs(os.path.dirname(SO), exist_ok=True)
    subprocess.check_call(['cc', '-O3', '-march=native', '-shared', '-fPIC', '-o', SO, os.path.join(HERE, 'gamec.c')])
lib = ctypes.CDLL(SO)
I = np.ctypeslib.ndpointer(dtype=np.int32, flags='C_CONTIGUOUS')
D = np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
lib.step.argtypes = [ctypes.c_int] * 4 + [I, I, I, I, ctypes.c_int, I, ctypes.c_int, I, D, D, D]
lib.step.restype = ctypes.c_int


class CGame:
    def __init__(self, w, K, table, H=1):
        self.G = G = game2.Game(w, K, None, H=H, light=True)
        self.w, self.c, self.n, self.N, self.xs = w, G.c, G.n, G.N, G.xs
        self.Lc = np.array(G.Lcells, dtype=np.int32); self.Rc = np.array(G.Rcells, dtype=np.int32)
        self.Ic = np.array(G.interior, dtype=np.int32)
        inn = -np.ones((G.n, 6), dtype=np.int32)
        for i, l in enumerate(G.inn):
            inn[i, :len(l)] = l
        self.inn = inn.ravel().copy()
        self.incL = np.array(G.incL, dtype=np.int32).ravel().copy()
        self.incR = np.array(G.incR, dtype=np.int32).ravel().copy()
        for i in range(G.n):                      # k + increment <= 6 always (six neighbour slots)
            assert len(G.inn[i]) + len(G.outn[i]) == 6
        self.set_table(table)

    def set_table(self, table):
        self.tab = np.array([float(v) for row in table for v in row], dtype=np.float64)
        assert len(self.tab) == 14

    def step(self, V):
        out = np.empty(self.N)
        r = lib.step(self.n, len(self.Lc), len(self.Rc), len(self.Ic), self.Lc, self.Rc, self.Ic, self.inn,
                     len(self.G.incL), self.incL, len(self.G.incR), self.incR, self.tab,
                     np.ascontiguousarray(V, dtype=np.float64), out)
        assert r == 0
        return out


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        worst = 0
        for (K, r1, r2) in [(1, 0.44, 0.42), (1, 0.8, 0.3), (0, 0.7, 0.6)]:
            tab = game2.alive_table(r1, r2)
            A = game2.Game(4, K, tab); B = CGame(4, K, tab)
            hb = game2.half_bits(A)
            V = (((A.xs & ((1 << hb) - 1)) == 0) | ((A.xs >> hb) == 0)).astype(np.float64)
            W = V.copy()
            for T in range(6):
                V = A.step(V); W = B.step(W)
                worst = max(worst, np.abs(V - W).max())
        print('gamec against game2 (12 cells, tubes (1,1) and (1,0), three densities, 6 steps): largest difference %.2e'
              % worst)
    elif cmd == 'scan':
        # python3 game18.py scan w K Tmax rho1,... rho2,... [H]: game2.py's scan with the C engine (same output format)
        w, K, Tmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        r1s = [float(v) for v in sys.argv[5].split(',')]; r2s = [float(v) for v in sys.argv[6].split(',')]
        Hh = int(sys.argv[7]) if len(sys.argv) > 7 else 1
        C = None
        for r1 in r1s:
            for r2 in r2s:
                if C is None:
                    C = CGame(w, K, game2.alive_table(r1, r2), H=Hh)
                else:
                    C.set_table(game2.alive_table(r1, r2))
                hb = game2.half_bits(C.G)
                V = (((C.xs & ((1 << hb) - 1)) == 0) | ((C.xs >> hb) == 0)).astype(np.float64)
                best = (9, 0, 0, 0); rows = []
                for T in range(1, Tmax + 1):
                    V = C.step(V)
                    lo, nec, hi, harg = game2.scan_quantities(C.G, V)
                    rows.append(nec)
                    if nec < best[0]:
                        best = (nec, T, lo, hi)
                print('rho %.3f %.3f | best nec %.5f at T %d (lo %.5f, hi %.5f) | nec by T: %s' % (
                    r1, r2, best[0], best[1], best[2], best[3], ' '.join('%.3f' % v for v in rows)), flush=True)
    elif cmd == 'nec':
        w, K, Tmax, r1, r2 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
        Hh = int(sys.argv[7]) if len(sys.argv) > 7 else 1
        C = CGame(w, K, game2.alive_table(r1, r2), H=Hh)
        hb = game2.half_bits(C.G)
        V = (((C.xs & ((1 << hb) - 1)) == 0) | ((C.xs >> hb) == 0)).astype(np.float64)
        print('tube (%d,%d), %d cells, rho = (%g, %g): f0 = 1[some half empty]' % (Hh, K, C.n, r1, r2), flush=True)
        for T in range(1, Tmax + 1):
            t0 = time.time()
            V = C.step(V)
            m = game2.worst_given_half(C.G, V)
            print('T %2d  lo %.5f  nec %.5f  hi %.5f   (%.0f s)' % (T, V[1:].min(), m[1:].min(), V[1:].max(), time.time() - t0),
                  flush=True)
    elif cmd == 'star':
        w, K, T, lo, hi, iters = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
        r1, r2 = float(sys.argv[8]), float(sys.argv[9])
        C = CGame(w, K, game2.alive_table(r1, r2))
        C.G.step = C.step
        print('tube (1,%d), %d cells, u = %d, T = %d, rho = (%g, %g): bisection for eps*' % (K, C.n, w // 2, T, r1, r2), flush=True)
        Hm, V, it = game2.largest_H(C.G, T, hi)
        if not Hm.any():
            print('no H at eps = %g: eps* > %g' % (hi, hi)); sys.exit()
        best = (game2.worst_given_half(C.G, V)[Hm].max(), Hm)
        print('eps %.4f: |H| = %d, achieved %.5f (%d iterations)' % (hi, Hm.sum(), best[0], it), flush=True)
        for _ in range(iters):
            mid = (lo + hi) / 2
            H2, V2, it = game2.largest_H(C.G, T, mid, Hmask=best[1].copy())
            if H2.any():
                hi = mid; best = (game2.worst_given_half(C.G, V2)[H2].max(), H2)
                print('eps %.4f: |H| = %d, achieved %.5f (%d iterations)' % (mid, H2.sum(), best[0], it), flush=True)
            else:
                lo = mid
                print('eps %.4f: no H (%d iterations)' % (mid, it), flush=True)
        print('eps* in (%.4f, %.5f]; H achieving %.5f: %s' % (lo, best[0], best[0], ','.join(str(i) for i in np.flatnonzero(best[1]))), flush=True)
    elif cmd == 'H':
        w, K, T, eps, r1, r2 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
        C = CGame(w, K, game2.alive_table(r1, r2))
        C.G.step = C.step
        Hm, V, it = game2.largest_H(C.G, T, eps, verbose=True)
        m = game2.worst_given_half(C.G, V)
        print('largest H: %d half-states; max over H of the failure %.6f' % (Hm.sum(), m[Hm].max() if Hm.any() else float('nan')))
