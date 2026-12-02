#!/bin/sh
# tables.sh: the summary tables of the report from the counts under results/hist/ (no front file needed).
cd "$(dirname "$0")"
H=results/hist
WIN="3-8 4-8 5-9 6-10" XS="3 5 8" python3 summary.py 6 \
  "reviewed (a=3, every start 20..100)::$H/c12.a3" "a=1::$H/c12.a1h100" "a=2::$H/c12.a2h100" "a=5::$H/c12.a5h100" \
  "a=8::$H/c12.a8h100" "no barrier, 100 gen::$H/c12.a0h100" "ladder starts::$H/c12.a3ladder" \
  "just after an advance::$H/c12.a3advance" "just after a standstill::$H/c12.a3still" \
  "just after a retreat::$H/c12.a3retreat" "starts 20..60::$H/c12.a3t20" "starts 61..100::$H/c12.a3t61" \
  "c12L starts 101..280::$H/c12L_*.a3late" "t0=1..2 after the cut::$H/c12.age_1_2" "t0=3..4::$H/c12.age_3_4" \
  "t0=5..8::$H/c12.age_[57]_[68]" "t0=9..16::$H/c12.age_*_1[26]" "fresh cut t0=0 (c12+f12)::$H/[cf]12*.fresh3" \
  > results/protocols12.txt
WIN="3-8 4-8 5-9 6-10" XS="3 5 8" python3 summary.py 6 \
  "reviewed (a=3, every start 20..100)::$H/g12.a3" "a=1::$H/g12.a1h100" "a=2::$H/g12.a2h100" "a=5::$H/g12.a5h100" \
  "a=8::$H/g12.a8h100" "no barrier, 100 gen::$H/g12.a0h100" "ladder starts::$H/g12.a3ladder" \
  "just after an advance::$H/g12.a3advance" "just after a standstill::$H/g12.a3still" \
  "just after a retreat::$H/g12.a3retreat" "starts 20..60::$H/g12.a3t20" "starts 61..100::$H/g12.a3t61" \
  "fresh cut t0=0::$H/g12.fresh3" > results/protocols12_gump.txt
WIN="2-5 3-5 3-6" XS="2 3 4 5" python3 summary.py 12 \
  "front A (towards larger s), reviewed::$H/c16.a3" "front B (towards smaller s)::$H/c16m.a3" \
  "A no barrier::$H/c16.a0h100" "B no barrier::$H/c16m.a0h100" "A a=1::$H/c16.a1h100" \
  "A ladder starts::$H/c16.a3ladder" "B ladder starts::$H/c16m.a3ladder" "A fresh cut::$H/c16.fresh3" \
  "B fresh cut::$H/c16m.fresh3" "A pairs (A+A)::$H/c16.pair3" "B pairs (B+B)::$H/c16m.pair3" \
  "gump: front A::$H/g16.a3" "gump: front B::$H/g16m.a3" "gump: A no barrier::$H/g16.a0h100" \
  "gump: B no barrier::$H/g16m.a0h100" "chain + gump: front A::$H/[cg]16.a3" "chain + gump: front B::$H/[cg]16m.a3" \
  > results/protocols16.txt
WIN="3-8 5-10 6-10" XS="5 8 10" python3 summary.py 6 \
  "chain: band, two real fronts (b12)::$H/b12.band3" "chain: independent pairs (c12+c12L)::$H/c12.pair3,$H/c12L_*.pair3" \
  "gump: band, two real fronts (bg12)::$H/bg12.band3" "gump: independent pairs (g12+g12L)::$H/g12.pair3,$H/g12L_*.pair3" \
  "chain band a=6::$H/b12.band6" "chain pairs a=6::$H/c12.pair6" > results/bands12.txt
{
WIN="3-8 5-9 6-10 8-12 9-13 10-14" XS="8 10 12 13 14" python3 summary.py 6 \
  "chain: c12 (starts 20..100)::$H/c12.a3" "chain: c12L (starts 20..280)::$H/c12L_*.a3" \
  "chain: c12 + c12L::$H/c12.a3,$H/c12L_*.a3" "chain: c12L no barrier::$H/c12L_*.a0" "chain: c12L ladder starts::$H/c12L_*.a3ladder" \
  "gump: g12 (starts 20..100)::$H/g12.a3" "gump: g12L (starts 20..280)::$H/g12L_*.a3" "gump: g12 + g12L::$H/g12.a3,$H/g12L_*.a3" \
  "chain + gump::$H/[cg]12.a3,$H/[cg]12L_*.a3"
cat $H/c12.a3 $H/c12L_*.a3 | python3 fit.py 6 8 12 "chain, c12 + c12L, a=3: local slopes"
cat $H/g12.a3 $H/g12L_*.a3 | python3 fit.py 6 8 12 "gump, g12 + g12L, a=3: local slopes"
} > results/deep12.txt
{
WIN="3-8 5-9 6-10" XS="1 3 5 8" python3 summary.py 6 "front towards larger s (c12)::$H/c12.a3" \
  "front towards smaller s (c12m)::$H/c12m*.a3" "old tube, no new soup (o12)::$H/o12.a3" \
  "old tube, fresh cut::$H/o12.fresh3" "soup tube, fresh cut (c12+f12)::$H/[cf]12*.fresh3"
cat $H/c12m.onegen $H/o12.onegen 2>/dev/null | grep ONEGEN
} > results/mirror12.txt
