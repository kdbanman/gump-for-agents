#!/usr/bin/env python3
"""ffs2: tables from `rs R falls ...` output (see rs.c, fallsmode, for the definitions).

  python3 research/blast/ffs2/falls.py FILE [L1,L2,...]

Errors: standard errors from the scatter over falls (or passages), which are nearly independent events of the main
lanes; copies of one fall are never treated as independent."""
import sys, math, re, collections

f = sys.argv[1]
Ls = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [4, 6, 8, 10, 12, 14]
setup = {}; coindep = {}; red = collections.defaultdict(list); rep = {}; ctl = {}; selfok = []; falls = {}
fates = {}; nat = {}; deaths = []; summ = None; pops = {}; uncond = {}; realdep = {}; dfall = {}; dred = collections.defaultdict(list); hist2 = {}; dcoins = []; ctlhit = {}; entry = None
for l in open(f):
    t = l.split()
    if not t: continue
    k = t[0]
    if k == "FALLSETUP":
        for i in range(1, len(t) - 1, 2):
            try: setup[t[i]] = int(t[i + 1])
            except ValueError: pass
    elif k == "COINDEPTHS":
        for x in t[1:]:
            d, n, e = x.split(":"); coindep[int(d)] = (int(n), float(e))
    elif k == "FALL":
        fid = int(t[1]); i = t.index("F"); j = t.index("coins(lag:depth:live)")
        F = list(map(int, t[i + 1:j])); c = {}
        jp = t.index("pop(lag:depth:live)") if "pop(lag:depth:live)" in t else len(t)
        for x in t[j + 1:jp]:
            a, b, v = map(int, x.split(":")); c[(a, b)] = v
        falls[fid] = (F, c)
        if jp < len(t):
            pops[fid] = {(int(a), int(b)): int(v) for a, b, v in (x.split(":") for x in t[jp + 1:])}
    elif k == "REDRAW":
        (dred if int(t[1]) >= 2000000 else red)[int(t[3])].append((int(t[1]), int(t[5]), int(t[7]), int(t[9])))
    elif k == "DFALL":
        jp = t.index("pop(lag:depth:live)")
        dfall[int(t[1])] = dict(prev=int(t[7]), now=int(t[9]), isfall=int(t[11]),
                                pop={(int(a), int(b)): int(v) for a, b, v in (x.split(":") for x in t[jp + 1:])})
    elif k == "DCOINS":
        dcoins.append({(int(a), int(b)): int(v) for a, b, v in (x.split(":") for x in t[t.index("C(t-lag))") + 1:])})
    elif k == "HIST2":
        for x in t[4:]:
            a, b, v = x.split(":"); hist2[(int(a), int(b))] = float(v)
    elif k == "REPLAY":
        rep[int(t[1])] = (int(t[5]), int(t[9]))
    elif k == "CONTROL":
        ctl[int(t[1])] = (int(t[5]), int(t[9]))
        if "firsthit(k:n)" in t:
            ctlhit[int(t[1])] = {int(a): int(b) for a, b in (x.split(":") for x in t[t.index("firsthit(k:n)") + 1:])}
    elif k == "ENTRY":
        entry = (int(t[2]), int(t[4]))
    elif k == "SELF":
        selfok.append(int(t[5]) == 64 and int(t[9]) == 0)
    elif k == "SELFFAIL":
        selfok.append(False)
    elif k == "FATE":
        d = {t[i]: int(t[i + 1]) for i in range(2, len(t) - 1, 2)}
        fates[int(t[1])] = d
    elif k == "NAT":
        nat[int(t[1])] = t[2]
    elif k == "DEATH":
        deaths.append(list(map(int, t[t.index("F") + 1:])))
    elif k == "UNCOND":
        for x in t[t.index("lane-generation:") + 1:]:
            a, b = x.split(":"); uncond[int(a)] = float(b)
    elif k == "REALDEPTHS":
        for x in t[1:]:
            a, b = x.split(":"); realdep[int(a)] = int(b)
    elif k == "FALLSUM":
        summ = l.strip()
        expo = float(t[t.index("expo") + 1]); nfall = int(t[t.index("falls") + 1]); wd = float(t[t.index("watched_deaths") + 1])


def ms(xs):
    n = len(xs)
    if n == 0: return float("nan"), float("nan"), 0
    m = sum(xs) / n
    if n < 2: return m, float("nan"), n
    v = sum((x - m) ** 2 for x in xs) / (n - 1)
    return m, math.sqrt(v / n), n


print(f"# {f}")
print("# " + " ".join(f"{a}={setup[a]}" for a in ("R", "face", "D", "coins-read", "FHI", "FLO", "LFATE", "FREC") if a in setup))
print("# " + (summ or "no FALLSUM (run unfinished)"))
FHI, FLO, FREC = setup["FHI"], setup["FLO"], setup["FREC"]
if summ:
    ur = nfall / expo
    print(f"unconditional fall rate per exposure lane-generation: {ur:.4e} (1 in {1 / ur:.0f}); brute ln tau {math.log(expo / wd) if wd else float('nan'):.4f} +- {1 / math.sqrt(wd) if wd else float('nan'):.4f} ({wd:.0f} deaths)")
else:
    ur = None
print(f"SELF replays (must all be exact): {sum(selfok)} of {len(selfok)} exact")
print("redraw: lag k, falls tested, reproduction P(fall at t | X(t-k)) +- se, ratio to the unconditional rate, P(F'(t) <= F(t)), mean F'(t) - F(t)")
for k in sorted(red):
    m, s, n = ms([x[1] / 64 for x in red[k]])
    lo, _, _ = ms([x[2] / 64 for x in red[k]])
    dF = ms([x[3] - falls[x[0]][0][-1] for x in red[k] if x[0] in falls])[0]
    rr = f"{m / ur:.2f}" if ur else "-"
    print(f"  k {k}: n {n}  {m:.4f} +- {s:.4f}  (1 in {1 / m if m > 0 else float('inf'):.1f})  ratio {rr}  low {lo:.3f}  meanF'-F {dF:+.2f}")
if entry and ctlhit:
    print(f"ENTRY definition (fall = first entry to <= {entry[0]} since >= {entry[1]}); typical state (64 living lanes per fall, fresh coins): P(first entry at exactly step k)")
    for kk in range(1, 7):
        m = ms([h[kk] / 64 for h in ctlhit.values()])
        print(f"  k {kk}: {m[0]:.5f} +- {m[1]:.5f} (n {m[2]})")
ids = sorted(set(rep) & set(ctl))
if ids:
    a = ms([rep[i][0] / 64 for i in ids]); b = ms([ctl[i][0] / 64 for i in ids])
    dd = ms([(rep[i][0] - ctl[i][0]) / 64 for i in ids])
    print(f"replay of the fall's coins C(t-6..t-1) on 64 independent living states: fall rate {a[0]:.4e} +- {a[1]:.1e}; same states, fresh coins {b[0]:.4e} +- {b[1]:.1e}; difference {dd[0]:+.2e} +- {dd[1]:.1e}; ratio {a[0] / b[0] if b[0] > 0 else float('nan'):.2f} (n {a[2]} falls)")
    a2 = ms([rep[i][1] / 64 for i in ids]); b2 = ms([ctl[i][1] / 64 for i in ids])
    print(f"  P(F' <= F(t) of the fall) after the replay {a2[0]:.4f} +- {a2[1]:.4f}; fresh coins {b2[0]:.4f} +- {b2[1]:.4f}")
if falls and coindep:
    print("coins before a fall: lag, depth, coins n, mean live (expected), z of the mean, mean per-fall deficit in binomial sd")
    for lag in range(1, 7):
        for d in sorted(coindep):
            n, e = coindep[d]
            p = e / n; sd1 = math.sqrt(n * p * (1 - p))
            xs = [c[(lag, d)] for F, c in falls.values() if (lag, d) in c]
            m, s, nn = ms(xs)
            print(f"  lag {lag} depth {d}: n {n} mean {m:.3f} ({e:.3f})  z {(m - e) / (sd1 / math.sqrt(nn)):+.2f}  deficit {(m - e) / sd1:+.3f}")
    pre = ms([F[-2] for F, c in falls.values()]); post = ms([F[-1] for F, c in falls.values()])
    print(f"falls: mean F(t-1) {pre[0]:.2f}, F(t) {post[0]:.2f} (n {pre[2]})")
if pops and uncond:
    print("real layers before a fall: mean live cells by depth (rows) at lag 0..6 (columns), and the unconditional mean")
    for d in sorted(uncond):
        row = [ms([p[(lag, d)] for p in pops.values()]) for lag in range(0, 7)]
        print(f"  depth {d} ({realdep.get(d, '?')} cells): " + " ".join(f"{m:6.2f}" for m, s, n in row) + f"   uncond {uncond[d]:6.2f}   (se <= {max(s for m, s, n in row):.2f})")
if dfall and dred:
    nd = len(dfall); nf = sum(d["isfall"] for d in dfall.values())
    print(f"deaths' own falls (largest one-generation drop in the 25 generations before death): {nd} deaths, mean {ms([d['prev'] for d in dfall.values()])[0]:.2f} -> {ms([d['now'] for d in dfall.values()])[0]:.2f}; {nf} of them are falls by the definition")
    tot = sum(hist2.values()) if hist2 else 0
    def ulow(x):  # unconditional P(F(t) <= x) and P(F(t-1)-F(t) >= dr, F(t) <= x)
        return sum(v for (a, b), v in hist2.items() if b <= x) / tot
    def udrop(x, dr):
        return sum(v for (a, b), v in hist2.items() if b <= x and a - b >= dr) / tot
    print("  redraw of the death's fall from X(s-k): P(F'(s) <= F(s)) +- se; baseline: a random state's P(F <= F(s)), averaged; P(fall by definition | isfall)")
    for k in sorted(dred):
        xs = [(i, nf_, lo) for i, nf_, lo, mf in dred[k] if i in dfall]
        lo = ms([lo / 64 for i, nf_, lo in xs])
        base = ms([ulow(dfall[i]["now"]) for i, nf_, lo in xs])[0] if tot else float("nan")
        fa = ms([nf_ / 64 for i, nf_, lo in xs if dfall[i]["isfall"]])
        print(f"  k {k}: n {lo[2]}  low {lo[0]:.4f} +- {lo[1]:.4f}  baseline {base:.4f}  ratio {lo[0] / base if base > 0 else float('nan'):.1f}   fall (isfall subset, n {fa[2]}) {fa[0]:.4f} +- {fa[1]:.4f}")
    if uncond:
        print("  real layers before the death's fall: mean live cells by depth at lag 0..6 before s, and the unconditional mean")
        for d in sorted(uncond):
            row = [ms([x["pop"][(lag, d)] for x in dfall.values()]) for lag in range(0, 7)]
            print(f"  depth {d}: " + " ".join(f"{m:6.2f}" for m, s_, n in row) + f"   uncond {uncond[d]:6.2f}   (se <= {max(s_ for m, s_, n in row):.2f})")
if dcoins and coindep:
    print(f"coins before a watched death ({len(dcoins)} deaths): per depth, the mean deficit in binomial sd of one draw at lags 1..31 (C(t-lag), t = death), and z of the sum over lags 1-10 and 11-31")
    for d in sorted(coindep):
        n, e = coindep[d]; p = e / n; sd1 = math.sqrt(n * p * (1 - p))
        row = []
        for lag in range(1, 32):
            xs = [c[(lag, d)] for c in dcoins if (lag, d) in c]
            row.append((sum(xs) / len(xs) - e) / sd1 if xs else float("nan"))
        zz = []
        for lo, hi in ((1, 10), (11, 31)):
            xs = [sum(c[(lag, d)] for lag in range(lo, hi + 1)) for c in dcoins]
            m = sum(xs) / len(xs); ex = e * (hi - lo + 1); sdw = sd1 * math.sqrt(hi - lo + 1)
            zz.append((m - ex) / (sdw / math.sqrt(len(xs))))
        print(f"  depth {d}: " + " ".join(f"{x:+.2f}" for x in row) + f"   z(1-10) {zz[0]:+.2f}  z(11-31) {zz[1]:+.2f}")
if fates:
    # q(L): first passages to <= L since the last visit to >= FREC: events with now <= L < min
    print("q(L) = P(watched death before return to >= FREC | first passage to <= L); copies (64 per passage) and the main lane's own outcome (NAT)")
    for L in Ls:
        ev = [(i, d) for i, d in fates.items() if d["now"] <= L < d["min"]]
        if not ev: continue
        q = ms([d["watched"] / 64 for i, d in ev])
        oth = ms([d["other"] / 64 for i, d in ev])[0]; op = ms([d["open"] / 64 for i, d in ev])[0]
        nn = [nat[i] for i, d in ev if i in nat]
        nw = sum(1 for x in nn if x == "watched")
        nq = nw / len(nn) if nn else float("nan")
        nus = len(ev) / expo if summ else float("nan")
        prod = nus * q[0]
        brute = wd / expo if summ and wd else float("nan")
        # one-generation falls among the passages: F(t-1) >= FHI
        evf = [(i, d) for i, d in ev if d["prev"] >= FHI]
        qf = ms([d["watched"] / 64 for i, d in evf])
        print(f"  L {L}: passages {len(ev)} (rate {nus:.3e}); q {q[0]:.4e} +- {q[1]:.1e} (other {oth:.1e}, open {op:.1e}); NAT {nw}/{len(nn)} = {nq:.4f}; nu*q {prod:.3e} vs brute {brute:.3e}; one-generation falls from >= FHI among them {len(evf)}, their q {qf[0]:.4e} +- {qf[1]:.1e}")
if deaths:
    n = len(deaths)
    win = 25
    hit = 0; lags = []; pre = []; post = []
    for F in deaths:
        found = None
        for j in range(len(F) - 1, len(F) - 1 - win, -1):
            if F[j - 1] >= FHI and F[j] <= FLO:
                found = j; break
        if found is not None:
            hit += 1; lags.append(len(F) - 1 - found); pre.append(F[found - 1]); post.append(F[found])
    p = hit / n
    print(f"deaths with a fall in the last {win} generations: {hit}/{n} = {p:.3f} +- {math.sqrt(p * (1 - p) / n):.3f}; generations from that (last) fall to death: mean {ms(lags)[0]:.2f}, median {sorted(lags)[len(lags) // 2] if lags else '-'}; F {ms(pre)[0]:.1f} -> {ms(post)[0]:.1f}")
    # largest one-generation drop in the last 25 generations
    big = []; bl = []; bpre = []; bpost = []
    for F in deaths:
        j = max(range(len(F) - win, len(F)), key=lambda j: F[j - 1] - F[j])
        big.append(F[j - 1] - F[j]); bl.append(len(F) - 1 - j); bpre.append(F[j - 1]); bpost.append(F[j])
    print(f"  largest one-generation drop in the last {win}: mean {ms(big)[0]:.2f} cells, from {ms(bpre)[0]:.1f} to {ms(bpost)[0]:.1f}, mean {ms(bl)[0]:.1f} generations before death")
    mF = [sum(F[-1 - i] for F in deaths) / n for i in range(0, 41)]
    print("  mean F at lag 0..40 before death: " + " ".join(f"{x:.1f}" for x in mF))
