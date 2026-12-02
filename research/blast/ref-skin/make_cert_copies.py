#!/usr/bin/env python3
"""ref-skin: single-file copies of a certified skin (data + theorem) for re-checking and corruption.

  python3 research/blast/ref-skin/make_cert_copies.py
  cd research/blast/lean/mathlib && for f in RefT1011_ok RefT1011_badVup RefT1011_badLup RefT1011_badN; do \
      lake env lean /home/user/gump-for-agents/research/blast/ref-skin/cert/$f.lean > .../cert/$f.out 2>&1; done

  _ok      the committed files, unchanged (positive control; also re-checks SkinTorus1011, whose built .olean is
           older than its source)
  _badVup  one hex digit of the upper vector changed (the state x = 7 entry)
  _badLup  the upper bound lowered by one unit in the 19th digit (below the true lambda)
  _badN    one coin index in the neighbour table changed (tabOK must fail)
  _badLlo  the lower bound raised by one unit in the 19th digit (above the true lambda)
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "lean", "mathlib", "GumpMath")


def combined(name):
    data = open(os.path.join(M, f"Skin{name}Data.lean")).read()
    thm = open(os.path.join(M, f"Skin{name}.lean")).read()
    thm = thm.replace(f"import GumpMath.Skin{name}Data\n", "")
    # imports first
    di = [l for l in data.splitlines() if l.startswith("import ")]
    ti = [l for l in thm.splitlines() if l.startswith("import ")]
    body_d = "\n".join(l for l in data.splitlines() if not l.startswith("import "))
    body_t = "\n".join(l for l in thm.splitlines() if not l.startswith("import "))
    return "\n".join(sorted(set(di + ti))) + "\n" + body_d + "\n" + body_t + "\n"


def main():
    os.makedirs(os.path.join(HERE, "cert"), exist_ok=True)
    src = combined("Torus1011")
    out = {"RefT1011_ok": src}
    # upper vector: change one hex digit inside Vup (near its high end = high states)
    m = re.search(r"def Vup : ℕ := 0x([0-9a-f]+)", src)
    hexs = m.group(1)
    k = 10
    newd = "0" if hexs[k] != "0" else "1"
    out["RefT1011_badVup"] = src.replace(m.group(0), "def Vup : ℕ := 0x" + hexs[:k] + newd + hexs[k + 1:])
    # bounds moved past the true lambda, statement literals moved with them (so only the row checks can object)
    out["RefT1011_badLup"] = src.replace("5976835774988624413", "5976835774988624412")
    out["RefT1011_badLlo"] = src.replace("5976835774988624412", "5976835774988624413")
    out["RefT1011_badN"] = src.replace("([0, 0, 1, 1, 2, 2], [3, 1, 2])", "([0, 0, 1, 1, 2, 2], [3, 1, 1])")
    for k, v in out.items():
        assert k == "RefT1011_ok" or v != src, k
        open(os.path.join(HERE, "cert", k + ".lean"), "w").write(v)
    print("written:", sorted(out))


if __name__ == "__main__":
    main()
