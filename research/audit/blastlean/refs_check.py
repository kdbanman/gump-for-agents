#!/usr/bin/env python3
"""The file:line references of REVIEW-blast-lean.md: each named declaration is on the line the review gives
(sources at commit 2acf2af, read from the checkout leanlib.py names). No Lean is run.

    python3 -B research/audit/blastlean/refs_check.py
"""
import os, sys
import leanlib as L

G, M = 'Gump/', 'mathlib/GumpMath/'
REFS = [
    ('Pt', G + 'Basic.lean', 15), ('isCell', G + 'Basic.lean', 33), ('axis', G + 'Basic.lean', 39), ('offsets', G + 'Basic.lean', 43),
    ('rule', G + 'Basic.lean', 64), ('step', G + 'Basic.lean', 68),
    ('mem_offsets_iff', G + 'Spec.lean', 29), ('offsets_nodup', G + 'Spec.lean', 54), ('isCell_iff', G + 'Spec.lean', 58),
    ('rule_iff', G + 'Spec.lean', 83), ('nbrs_isCell', G + 'Spec.lean', 88),
    ('layer_histogram', G + 'Layers.lean', 39), ('run_dead', G + 'Sealed.lean', 34), ('union', G + 'Sealed.lean', 40),
    ('confinement', G + 'Sealed.lean', 93), ('firewall', G + 'Sealed.lean', 101), ('slab_closed', G + 'Sealed.lean', 111),
    ('hull', G + 'Sealed.lean', 140), ('firewall_separates', G + 'Sealed.lean', 177),
    ('no_finite_sealed', G + 'Thickness.lean', 199), ('slab_not_sealed_of_finite', G + 'Thickness.lean', 271),
    ('sealed_iff_run_dead', G + 'Thickness.lean', 386), ('core_iff_not_bp', G + 'ThickCore.lean', 91),
    ('skeleton_mono', G + 'ThickCore.lean', 156), ('stepFin_config', G + 'FiniteCorrect.lean', 119),
    ('lift_tstep', G + 'Torus.lean', 45), ('lift_trun', G + 'Torus.lean', 71), ('light_cone', G + 'Speed.lean', 42),
    ('run_or_far', G + 'TapeSuper.lean', 19), ('eventually_periodic', G + 'Periodic.lean', 161),
    ('no_spaceship', G + 'Periodic.lean', 255), ('bstep_spec', G + 'Bits.lean', 379), ('tape_run', G + 'Tape.lean', 165),
    ('line_orbit', G + 'Line.lean', 364), ('lit_clock_small', G + 'Clock.lean', 462), ('lit_clock', G + 'ClockLit.lean', 558),
    ('lit_clock_exact', G + 'ClockLitOdd.lean', 235), ('signal_run', G + 'TapeSignals.lean', 317),
    ('stretch_stands', G + 'Unzip.lean', 187), ('unzip_law_sharp', G + 'UnzipProof.lean', 407),
    ('line_rest', G + 'CallLine.lean', 131), ('call_law_a', G + 'CallUnionLocal.lean', 421), ('call_law', G + 'CallUnionLocal.lean', 458),
    ('reader_run', G + 'ClockReader.lean', 97), ('reader9_run', G + 'CallReader.lean', 139), ('beam_period', G + 'LineBeam.lean', 234),
    ('divider_period', G + 'LineDivider.lean', 376), ('meet_U_K0', G + 'TapeMeet.lean', 154),
    ('meet_UH', G + 'TapeMeetFronts.lean', 72), ('meet_EH', G + 'TapeMeetFronts.lean', 159), ('meet_EK', G + 'TapeMeetFronts.lean', 236),
    ('P', M + 'DiceDef.lean', 93), ('ρ1', M + 'DiceDef.lean', 174),
    ('energy_identity', M + 'Threshold.lean', 220), ('period_two_of_no_O1', M + 'Threshold.lean', 294),
    ('hull_period_two_of_no_O1', M + 'Threshold.lean', 366), ('budget', M + 'Threshold.lean', 432),
    ('Irreducible', M + 'ChainPerron.lean', 32), ('exists_pos_eigenvector', M + 'ChainPerron.lean', 72),
    ('left_eigen_unique', M + 'ChainPerron.lean', 210), ('qsd_exists_unique', M + 'ChainPerron.lean', 292),
    ('tilt_identity', M + 'ChainTilt.lean', 308), ('tilt_identity_exists', M + 'ChainExist.lean', 193),
    ('hull_full_every', M + 'LinkHullGen.lean', 684), ('wrapped_theorems_all', M + 'LinkWrappedAll.lean', 172),
    ('wrapped_full_all', M + 'LinkWrappedAll.lean', 193), ('lntau_le_hull_all', M + 'DiceHullAll.lean', 272),
    ('lntau_le_torus', M + 'DiceTorusReg.lean', 307), ('hull3_tau', M + 'DiceHull3.lean', 59),
    ('hull3_full', M + 'LinkFaces.lean', 20), ('patch13_full', M + 'LinkFaces.lean', 112), ('thm3a', M + 'ChainSSM.lean', 101),
    ('price_of_pointwise', M + 'ChainTiltLimit.lean', 80), ('price_exists_of_sub', M + 'ChainPrice.lean', 34),
    ('attribute [instance]', M + 'ChainSSM.lean', 45), ('Add Pt', G + 'Basic.lean', 21),
]
bad = 0
for name, f, line in REFS:
    lines = open(os.path.join(L.LEAN, f), encoding='utf-8').read().split('\n')
    if name not in lines[line - 1]:
        bad += 1
        print('MISSING', name, f, line, '|', lines[line - 1][:80])
print(f'refs_check: {len(REFS)} references, {bad} not on the line given:', 'PASS' if bad == 0 else 'FAIL')
sys.exit(1 if bad else 0)
