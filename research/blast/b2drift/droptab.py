#!/usr/bin/env python3
"""Pool the lines of research/scratch/blast/b2drift/drop.txt by (L, outside, inside, t): python3 droptab.py [file]"""
import sys, re, collections
fn = sys.argv[1] if len(sys.argv) > 1 else '../../scratch/blast/b2drift/drop.txt'
acc = collections.OrderedDict()
for line in open(fn):
    m = re.match(r'L (\d+) N (\d+) outside (\S+)\s+inside (\S+)\s+t\s+(\d+): P\(region dead\) (\S+)\s+P\(block bad\) (\S+)\s+P\(cross bad\) (\S+)\s+\(reps (\d+)\)', line)
    if not m:
        continue
    L, N, o, i, t = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4), int(m.group(5))
    r = int(m.group(9))
    a = acc.setdefault((L, o, i, t), [0, 0.0, 0.0, 0.0])
    a[0] += r
    for j in range(3):
        a[1 + j] += float(m.group(6 + j)) * r
print('L outside inside  t   reps   dead      block_bad  cross_bad   (counts)')
for (L, o, i, t), a in acc.items():
    print('%d %-6s %-5s %3d %6d  %.2e  %.2e   %.2e   (%d, %d, %d)' % (L, o, i, t, a[0], a[1] / a[0], a[2] / a[0], a[3] / a[0], round(a[1]), round(a[2]), round(a[3])))
