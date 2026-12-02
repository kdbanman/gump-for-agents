#!/bin/sh
# exhaustive for small sizes, random samples above; output objects.out
cd "$(dirname "$0")"
{
python3 objects.py geom
for L in 1 2 3 4; do python3 objects.py line $L; done
for L in 5 6 7 8 9 10 11 12; do python3 objects.py line $L 3000; done
for N in 1 2; do python3 objects.py row $N; done
for N in 3 4 5 6; do python3 objects.py row $N 3000; done
} > objects.out 2>&1
