#!/usr/bin/env python3
"""ref-skin: the six-cell ring of SkinGeom.lean on hull faces, run with reference/oracle.py alone.

  python3 research/blast/ref-skin/still_ring.py

Skin `hull R d` built from the prose (skin_ref.hull_skin).  Each generation: oracle.step of the whole array,
then the real cells keep their new state, the coin cells get fresh coins of bias rho, every other cell is set
dead (it is dead in gump anyway: outside the hull by T2; deeper layers are never read by a real cell).
  A  the theorem's state: ring alive, every other real cell dead; rho in {0.42, 1.0, random per coin}; 1000
     generations x 5 seeds, R = 5, 7, 9, d = 4 and 5.  Also all-tails and all-heads patterns.
  B  outside the theorem: ring + random live cells (density 0.42) in the real layers under the face.
  C  d = 3: can some coin pattern disturb the ring? (the notes say three dead layers do not fit)
  D  the ring alone in an otherwise empty lattice (no coins): a still life of gump?
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import hull_skin, oracle  # noqa: E402


def ring(R):
    return [(R - 5, 1, 4), (R - 5, 2, 3), (R - 4, 0, 4), (R - 4, 2, 2), (R - 3, 0, 3), (R - 3, 1, 2)]


class Run:
    def __init__(self, R, d):
        self.R, self.d = R, d
        self.N = 2 * R + 10
        self.c = 2 * ((self.N // 2) // 2)
        self.m = oracle.masks(self.N)
        real, coin = hull_skin(R, d)
        self.face = sorted(real[0])
        self.real = sorted(set().union(*real))
        self.coin = sorted(coin[0] | coin[1])
        self.ix = lambda l: tuple(np.array([[(v + self.c) % self.N for v in p] for p in l]).T)
        self.rix = self.ix(self.real)
        self.cix = self.ix(self.coin)
        self.realmask = np.zeros((self.N,) * 3, bool); self.realmask[self.rix] = True

    def gen(self, h, rng, rho):
        h = h.copy()
        h[~self.realmask] = 0
        if callable(rho):
            heads = rho(rng, len(self.coin))
        else:
            heads = rng.random(len(self.coin)) < rho
        h[self.cix] = heads.astype(np.int8)
        n = oracle.step(h, self.m)
        n[~self.realmask] = 0
        return n

    def state(self, cells):
        h = np.zeros((self.N,) * 3, np.int8)
        if cells:
            h[self.ix(cells)] = 1
        return h


def exp_A():
    print("A. ring state (every other real cell dead) under fresh coins")
    for R in (5, 7, 9):
        for d in (4, 5):
            r = Run(R, d)
            rg = ring(R)
            assert all(p in r.face for p in rg), "ring not in the face"
            h0 = r.state(rg)
            ok = True
            for seed in range(5):
                rng = np.random.default_rng(seed)
                for rho in (0.42, 1.0, 0.0, lambda g, n: g.random(n) < g.random(n)):
                    h = h0
                    for t in range(1000 if not callable(rho) and rho == 0.42 else 200):
                        h = r.gen(h, rng, rho)
                        if not (h == h0).all():
                            ok = False
                            break
            print(f"  R={R} d={d}: face {len(r.face)} cells, real {len(r.real)}, coins {len(r.coin)}; "
                  f"ring fixed every generation: {ok}")


def exp_B():
    print("B. ring + random live cells (density 0.42) in the real layers below the face (not the theorem's state)")
    for R in (5, 7, 9):
        d = 4
        r = Run(R, d)
        rg = ring(R)
        below = [p for p in r.real if p not in r.face]
        kept = died = face_dead = 0
        trials = 40
        for seed in range(trials):
            rng = np.random.default_rng(100 + seed)
            cells = rg + [p for p in below if rng.random() < 0.42]
            h = r.state(cells)
            ringix = r.ix(rg)
            for t in range(300):
                h = r.gen(h, rng, 0.42)
            ring_on = bool(h[ringix].all())
            facecells = h[r.ix(r.face)].sum()
            kept += ring_on
            face_dead += facecells == 0
        print(f"  R={R} d=4: after 300 generations, ring intact in {kept}/{trials} runs, face dead in {face_dead}/{trials}")


def exp_C():
    print("C. d = 3 (two dead real layers only): does some coin pattern move the ring state?")
    for R in (5, 7, 9):
        r = Run(R, 3)
        rg = ring(R)
        h0 = r.state(rg)
        rng = np.random.default_rng(7)
        moved = 0
        for k in range(400):
            h = r.gen(h0, rng, 0.42 if k < 200 else 1.0)
            moved += not (h == h0).all()
        print(f"  R={R} d=3: {moved}/400 one-generation coin draws change the real state (200 at 0.42, 200 all heads)")


def exp_D():
    print("D. the ring alone in an empty lattice (no coins), oracle.step on an array torus")
    for R in (5, 7, 9, 11):
        N = 2 * R + 10
        c = 2 * ((N // 2) // 2)
        m = oracle.masks(N)
        h = np.zeros((N,) * 3, np.int8)
        for p in ring(R):
            h[tuple((v + c) % N for v in p)] = 1
        n = oracle.step(h, m)
        nn = oracle.step(n, m)
        print(f"  R={R}: step(ring) == ring: {(n == h).all()}, population {int(h.sum())}")
        # each ring cell's live-neighbour count, and the largest count among dead cells
        cnt = np.zeros(h.shape, np.int16)
        for a in range(3):
            pass
    # neighbour counts on the ring, from oracle.offsets
    rg = set(ring(5))
    cnts = [sum(tuple(p[i] + o[i] for i in range(3)) in rg for o in oracle.offsets([q % 2 for q in p].index(1)))
            for p in sorted(rg)]
    print(f"  live neighbours of each ring cell: {cnts}")
    best = 0
    for p in rg:
        for o in oracle.offsets([q % 2 for q in p].index(1)):
            q = tuple(p[i] + o[i] for i in range(3))
            if q in rg:
                continue
            n = sum(tuple(q[i] + oo[i] for i in range(3)) in rg for oo in oracle.offsets([v % 2 for v in q].index(1)))
            best = max(best, n)
    print(f"  most live neighbours of a dead cell next to the ring: {best}")


if __name__ == "__main__":
    exp_D()
    exp_A()
    exp_C()
    exp_B()
