#!/usr/bin/env python3
"""Are the Lean objects the catalogue's? The cell lists in the Lean data files (commit 2acf2af) against the
catalogue's JSON files in this repository, as sets. No Lean is run.

    python3 -B research/audit/blastlean/object_tie.py
"""
import json, os, sys
import leanlib as L

S = os.path.join(L.ROOT, 'research', 'signals')
ok = True


def chk(name, good, extra=''):
    global ok
    ok &= bool(good)
    print(f'{name}: {"same" if good else "DIFFERENT"} {extra}')


def st(x):
    return set(map(tuple, x))


lc = json.load(open(os.path.join(S, 'objects', 'line-C.json')))
chk('line-C capA = Line.capA', st(lc['capA']) == set(L.lean_list('LineData.lean', 'capA')), '(18 cells)')
chk('line-C gun = Line.gun', st(lc['gun']) == set(L.lean_list('LineData.lean', 'gun')), '(15 cells)')
chk('line-C unit = Tape.cellsOf C', st(lc['unit']) == set(L.CELLS['C']), '(5 cells, transliterated)')
ck = json.load(open(os.path.join(S, 'objects', 'clock-C.json')))
chk('clock-C capL = Clock.capL', st(ck['capL']) == set(L.lean_list('ClockData.lean', 'capL')))
chk('clock-C capR = Clock.capR', st(ck['capR']) == set(L.lean_list('ClockData.lean', 'capR')))
chk('clock-C unit = Tape.cellsOf C', st(ck['unit']) == set(L.CELLS['C']))
chk('clock-C ignite = (1,0,4), the cell litList adds at unit N/2', tuple(ck['ignite']) == (1, 0, 4), f'(file: {ck["ignite"]})')
dv = json.load(open(os.path.join(S, 'objects', 'divider-C8.json')))
chk('divider-C8 osc = Divider.osc', st(dv['osc']) == set(L.lean_list('LineDividerData.lean', 'osc')), '(24 cells)')
chk('divider-C8 capA, gun = line-C', st(dv['capA']) == st(lc['capA']) and st(dv['gun']) == st(lc['gun']))
c9 = json.load(open(os.path.join(S, 'push9', 'objects', 'call9.json')))
r0 = c9['runs'][0]
chk('call9 run 0 extra = Call.line', st(r0['extra']) == set(L.lean_list('CallData.lean', 'line')), '(162 cells)')
chk('call9 run 0 ops[3] made live = Call.callCells', r0['ops'][3][1] == [] and st(r0['ops'][3][2]) == set(L.lean_list('CallData.lean', 'callCells')),
    f'(at generation {r0["ops"][3][0]} of the run, an even generation; Lean puts it at 0)')
chk('call9 crossing unit 4 + crossings[0] = Call.cross = 35', 4 + r0['crossings'][0] == 35)
chk('call9 stators + sites = Unzip.hexCells 15 in bit order',
    [tuple(c) for c in c9['stators'] + c9['sites']] == L.hex_cells(15))
print('object_tie:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
