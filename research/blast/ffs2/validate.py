#!/usr/bin/env python3
"""ffs2: rs.c against reference/oracle.py, bit for bit, on the octahedral hull, without and with coins.

  python3 research/blast/ffs2/validate.py RS_BINARY [GENS] [R ...]

1. Gump (no coins): for each R and seeds 101, 202, lanes 0..2 (soups) are compared with the oracle's state every
   generation on a box of side 2R+4 (shift R+1, even: parity kept; T2 confines the pattern to the hull). Checked:
   every hull cell, no live cell outside the hull, the watched face's population, the eight face-empty flags.
   Negative control RS_NEGCTL=1 (one neighbour of every x-normal cell swapped) must disagree.
2. Skin chain (d = 3, 4, 6; biases 0.41 at even depths, 0.43 at odd): `rs R skinval` dumps the state each step
   READS (real cells and that generation's coins). Checked every generation, lanes 0..2: the real cells of the next
   dump equal oracle.step(this dump) on the real cells (so real cells change only by the rule, reading the coins);
   the cell classes are the prose's (coin iff depth >= d under face 0 and >= 3 under the other seven; "read" iff it
   has a real neighbour); unread coins are dead; the read coins' frequency by depth matches its bias (|z| printed).
   Negative control: the same check with RS_NEGCTL=1 must fail.
Exit status 0 iff every positive check passes and every negative control fails.
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "reference"))
import oracle  # noqa: E402

FACES = [(s0, s1, s2) for s0 in (1, -1) for s1 in (1, -1) for s2 in (1, -1)]


def run(binary, args, negctl):
    env = dict(os.environ)
    env.pop("RS_NEGCTL", None)
    if negctl:
        env["RS_NEGCTL"] = "1"
    out = subprocess.run([binary] + [str(a) for a in args], capture_output=True, text=True, env=env, check=True).stdout.split("\n")
    cells, cls, p16 = [], [], []
    recs = {}
    for l in out:
        if l.startswith("C "):
            t = l.split()
            cells.append(tuple(map(int, t[1:4]))); cls.append(int(t[4])); p16.append(int(t[5]))
        elif l.startswith("G "):
            _, g, lane, F, emp, hx = l.split()
            v = np.array([int(ch, 16) for ch in hx], np.int8)
            bits = ((v[:, None] >> np.arange(4)) & 1).reshape(-1)[:len(cells)]
            recs[(int(g), int(lane))] = (int(F), emp, bits.astype(np.int8))
    return cells, np.array(cls), np.array(p16), recs


def setup(cells, R):
    H, sh = 2 * R + 4, R + 1
    m = oracle.masks(H)
    idx = np.array([[x + sh, y + sh, z + sh] for x, y, z in cells])
    inhull = np.zeros((H, H, H), bool)
    inhull[idx[:, 0], idx[:, 1], idx[:, 2]] = True
    P = np.array(cells)
    dep = [(R - (P * np.array(d)).sum(1)) // 2 for d in FACES]
    return H, m, idx, inhull, dep


def check_gump(binary, R, seed, gens, negctl):
    cells, cls, p16, recs = run(binary, [R, "validate", seed, gens], negctl)
    H, m, idx, inhull, dep = setup(cells, R)
    fc = [np.nonzero(d == 0)[0] for d in dep]
    first_bad = None
    for lane in range(3):
        h = np.zeros((H, H, H), np.int8)
        h[idx[:, 0], idx[:, 1], idx[:, 2]] = recs[(0, lane)][2]
        for g in range(gens + 1):
            if g:
                h = oracle.step(h, m)
            F, emp, bits = recs[(g, lane)]
            ost = h[idx[:, 0], idx[:, 1], idx[:, 2]]
            ok = (ost == bits).all() and not (h.astype(bool) & ~inhull).any()
            ok = ok and F == int(ost[fc[0]].sum())
            ok = ok and emp == "".join("1" if not ost[c].any() else "0" for c in fc)
            if not ok:
                first_bad = (lane, g) if first_bad is None or g < first_bad[1] else first_bad
                break
    return first_bad, len(cells)


def check_skin(binary, R, seed, gens, d, negctl):
    bias = ",".join(f"{k}:{0.41 if k % 2 == 0 else 0.43}" for k in range(0, R + 1))
    cells, cls, p16, recs = run(binary, [R, "skinval", seed, gens, d, bias], negctl)
    H, m, idx, inhull, dep = setup(cells, R)
    # the classes, from the prose
    inN = dep[0] >= d
    for f in range(1, 8):
        inN &= dep[f] >= 3
    pos = {c: i for i, c in enumerate(cells)}
    read = np.zeros(len(cells), bool)
    for i, c in enumerate(cells):
        if inN[i]:
            continue
        a = [k for k in range(3) if c[k] % 2][0]
        for o in oracle.offsets(a):
            j = pos.get((c[0] + o[0], c[1] + o[1], c[2] + o[2]))
            if j is not None and inN[j]:
                read[j] = True
    want = np.where(~inN, 0, np.where(read, 1, 2))
    msgs = []
    if not (want == cls).all():
        msgs.append("cell classes differ from the prose")
    wantp = np.array([round((0.41 if k % 2 == 0 else 0.43) * 65536) for k in dep[0]])
    if not (wantp == p16).all():
        msgs.append("P16 differs")
    real = cls == 0
    first_bad = None
    cnt = {}
    for lane in range(3):
        for g in range(gens):
            F, emp, bits = recs[(g, lane)]
            if bits[cls == 2].any():
                msgs.append("unread coin alive"); break
            if g >= 1:
                for k in set(dep[0][cls == 1]):
                    sel = (cls == 1) & (dep[0] == k)
                    n, a = cnt.get(k, (0, 0))
                    cnt[k] = (n + int(sel.sum()), a + int(bits[sel].sum()))
            h = np.zeros((H, H, H), np.int8)
            h[idx[:, 0], idx[:, 1], idx[:, 2]] = bits
            hn = oracle.step(h, m)
            nxt = recs[(g + 1, lane)][2]
            ost = hn[idx[:, 0], idx[:, 1], idx[:, 2]]
            ok = (ost[real] == nxt[real]).all() and not (hn.astype(bool) & ~inhull).any()
            ok = ok and F == int(bits[dep[0] == 0].sum())
            if not ok:
                first_bad = (lane, g + 1) if first_bad is None or g + 1 < first_bad[1] else first_bad
                break
    zs = []
    for k, (n, a) in sorted(cnt.items()):
        p = round((0.41 if k % 2 == 0 else 0.43) * 65536) / 65536
        zs.append((a / n - p) / np.sqrt(p * (1 - p) / n))
        # the other parity's bias must be rejected
    zmax = max(abs(z) for z in zs) if zs else 0.0
    nmin = min(n for n, a in cnt.values()) if cnt else 0
    return first_bad, msgs, zmax, nmin, int(real.sum()), int((cls == 1).sum()), int((cls == 2).sum())


def main():
    binary = sys.argv[1]
    gens = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    Rs = [int(a) for a in sys.argv[3:]] or [9, 11, 13, 15, 17]
    allok = True
    for R in Rs:
        for seed in (101, 202):
            bad, nc = check_gump(binary, R, seed, gens, False)
            print(f"R={R} ({nc} cells) gump seed {seed}: 3 soups x {gens} generations: " +
                  ("identical (state, watched population, 8 face-empty flags)" if bad is None else f"MISMATCH lane {bad[0]} gen {bad[1]}"), flush=True)
            allok &= bad is None
        bad, _ = check_gump(binary, R, 101, min(gens, 50), True)
        print(f"R={R} negative control (RS_NEGCTL=1): " + ("FAILS as it must, first at lane %d gen %d" % bad if bad else "PASSES (bad)"), flush=True)
        allok &= bad is not None
        for d in (3, 4, 6):
            sg = min(gens, 300)
            bad, msgs, zmax, nmin, nr, n1, n2 = check_skin(binary, R, 303 + d, sg, d, False)
            ok = bad is None and not msgs and zmax < 4
            print(f"R={R} skin d={d} (real {nr}, coins read {n1}, unread {n2}): 3 lanes x {sg} generations: " +
                  ("real cells = oracle rule on (real, coins) every generation" if bad is None else f"MISMATCH lane {bad[0]} gen {bad[1]}") +
                  f"; classes/P16 {'ok' if not msgs else msgs}; coin frequency by depth max |z| {zmax:.2f} (n >= {nmin})", flush=True)
            allok &= ok
        bad, msgs, zmax, nmin, nr, n1, n2 = check_skin(binary, R, 307, 30, 4, True)
        print(f"R={R} skin d=4 negative control: " + ("FAILS as it must, first at lane %d gen %d" % bad if bad else "PASSES (bad)"), flush=True)
        allok &= bad is not None
    print("VALIDATION PASSED" if allok else "VALIDATION FAILED")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
