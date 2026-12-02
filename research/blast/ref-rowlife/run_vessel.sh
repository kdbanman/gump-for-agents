#!/bin/sh
# what the vessel holds dead: output vessel.out
cd "$(dirname "$0")"
{
for L in 1 2 3 4 5 8 12; do python3 objects.py potential line $L; done
for N in 1 2 3 4 6; do python3 objects.py potential row $N; done
python3 objects.py outside line 2
python3 objects.py outside line 3
python3 objects.py outside line 4
python3 objects.py outside row 1
python3 objects.py outside row 2
python3 objects.py wall line 6 2000 0.9284 0.9284
python3 objects.py wall line 6 2000 0.9 0.98765
python3 objects.py wall row 6 2000 0.965 0.965
python3 objects.py wall row 6 2000 0.98 0.98
python3 objects.py wall row 6 2000 0.44 0.42
python3 objects.py free line 8 1000 0.9283 0.9283
python3 objects.py free row 4 1000 0.965 0.965
python3 objects.py fullcoins line 6
python3 objects.py fullcoins row 3
python3 objects.py twoH line 3 24
python3 objects.py twoH row 2 24
python3 objects.py twoH line 2 16
python3 objects.py bearable row 3
python3 objects.py bearable line 5
} > vessel.out 2>&1
