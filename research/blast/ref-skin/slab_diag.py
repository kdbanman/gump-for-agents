#!/usr/bin/env python3
"""ref-skin: a diagnostic copy of research/blast/density/slab.c (the wrapped-face rows): does the slab protocol let
lanes freeze, and how much exposure do frozen lanes add?  slab.c has no guard against a lane that never dies
(nzd.c has one: it resets a lane whose population stands still for 4,096 generations and prints "settled").

Writes research/scratch/blast/ref-skin/slab_diag.c = slab.c + per-lane tracking of the populations of layers 0-3
(face and the three real layers under it); a lane is "settled" once these four numbers have not changed for
4,096 generations. Prints, besides slab.c's line, the number of lanes settled at the end, the exposure counted in
settled stretches, and ln tau with that exposure removed (the estimate nzd.c's guard would give, to first order).
The original file is not modified.

  python3 research/blast/ref-skin/slab_diag.py
  cd research/scratch/blast/ref-skin && gcc -O3 -march=native -o slab_diag slab_diag.c -lm
  ./slab_diag slab_1_4_15.bin brute 7404 1000000 4 0.3779,0.3728,0.40311,0.4767
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "density", "slab.c")
OUT = os.path.join(HERE, "..", "..", "scratch", "blast", "ref-skin", "slab_diag.c")

s = open(SRC).read()
a = "  static int pop[NL], pop7[NL], pop1[NL]; static long age[NL]; static uint32_t arm[NL], pend[NL];"
assert a in s
s = s.replace(a, a + "\n  static int q1[NL], q2[NL], q3[NL], lp0[NL], lp1[NL], lp2[NL], lp3[NL]; static long still[NL]; "
                     "double Eset = 0; long nset_end = 0;"
                     "\n  static short ring12[NL][12]; static long r2[NL], r12[NL]; int rp = 0; double Eg = 0; long ng_end = 0;")
b = "    count(0, A, pop); count(7 * A, 8 * A, pop7); count(A, 2 * A, pop1);"
assert b in s
s = s.replace(b, b + "\n    count(A, 2 * A, q1); count(2 * A, 3 * A, q2); count(3 * A, 4 * A, q3);"
                     "\n    for (int l = 0; l < NL; l++) { if (pop[l] == lp0[l] && q1[l] == lp1[l] && q2[l] == lp2[l] && "
                     "q3[l] == lp3[l]) still[l]++; else still[l] = 0; lp0[l] = pop[l]; lp1[l] = q1[l]; lp2[l] = q2[l]; "
                     "lp3[l] = q3[l]; }"
                     "\n    for (int l = 0; l < NL; l++) { short p_ = (short)pop[l]; int i2 = (rp + 10) % 12; "
                     "r2[l] = (ring12[l][i2] == p_) ? r2[l] + 1 : 0; r12[l] = (ring12[l][rp] == p_) ? r12[l] + 1 : 0; "
                     "ring12[l][rp] = p_; }\n    rp = (rp + 1) % 12;")
c = "      if (counted) { E += 1; sp += pop[l];"
assert c in s
s = s.replace(c, "      if (counted && still[l] >= 4096) Eset += 1;\n"
                 "      if (counted && (r2[l] >= 4096 || r12[l] >= 4096)) Eg += 1;\n" + c)
d = "      if (d0 || d7) { if (counted) { if (d0) n0++; if (d7) n7++; if (d0 && d7) both++; } soup(l); age[l] = 0;"
assert d in s
s = s.replace(d, d + " still[l] = 0; r2[l] = r12[l] = 0;")
e = '  printf("\\nREC H %d :", H);'
assert e in s
s = s.replace(e, '  long nband = 0; for (int l = 0; l < NL; l++) if (still[l] >= 4096) { nset_end++; '
                 'if (q1[l] == 0 && q2[l] == 0 && q3[l] == 0) nband++; }\n'
                 '  printf(" SETTLED lanes_at_end %ld (band dead %ld) exposure_settled %.6e lntau_without %.4f", '
                 'nset_end, nband, Eset, n0 ? log((E - Eset) / n0) : 0.0);\n'
                 '  for (int l = 0; l < NL; l++) if (r2[l] >= 4096 || r12[l] >= 4096) ng_end++;\n'
                 '  printf(" FACEGUARD lanes_at_end %ld exposure %.6e lntau_without %.4f", ng_end, Eg, '
                 'n0 ? log((E - Eg) / n0) : 0.0);\n' + e)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w").write(s)
print("written", OUT)
