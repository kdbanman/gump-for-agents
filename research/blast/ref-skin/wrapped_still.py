#!/usr/bin/env python3
"""ref-skin: notes/skin.md section 3: "the wrapped faces (2,0),(0,2), (1,1),(0,3), (1,0),(0,3) have 56, 3 and 15
[one-layer still lifes with all coins tails]"; "on the thin face there is none".  Count the non-empty states of
the face layer that one oracle.step (array torus holding the periodic configuration, skin_ref.TorusStepper, d = 1,
every coin tails) sends to themselves.  Representatives built here: base_o + a E1 + b E2, a < H, b < D.

  python3 research/blast/ref-skin/wrapped_still.py
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from skin_ref import TorusStepper  # noqa: E402


def layer(H, D, j):
    out = []
    for a in range(H):
        for b in range(D):
            for base in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                p = (base[0] + 2 * a + 2 * b, base[1] - 2 * a, base[2] - 2 * b)
                out.append((p[0] - 2 * j, p[1], p[2]))
    return out


def main():
    for H, K, D, claim in ((1, 0, 1, 0), (2, 0, 2, 56), (1, 1, 3, 3), (1, 0, 3, 15)):
        real = layer(H, D, 0)
        coin = layer(H, D, 1) + layer(H, D, 2)
        st = TorusStepper(H, K, D, 1, real, coin)
        n = len(real)
        fixed = [x for x in range(1, 1 << n) if st.next(x, 0) == x]
        print(f"torus ({H},{K}),(0,{D}): {n} face cells; non-empty one-layer still lifes (coins tails): {len(fixed)} "
              f"(notes: {claim}); sizes {sorted(bin(x).count('1') for x in fixed)}")


if __name__ == "__main__":
    main()
