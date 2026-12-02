import GumpMath.SkinGeom
import GumpMath.SkinTorus1011
import GumpMath.SkinTorus1012
import GumpMath.SkinTorus1013
import GumpMath.SkinHull11
import GumpMath.SkinKill
import GumpMath.SkinKillCert
import GumpMath.SkinDepth
import GumpMath.SkinTorus1014Fw
import GumpMath.SkinHullFrozen
import GumpMath.SkinCorner
import GumpMath.SkinUnique
import GumpMath.SkinUniqueSmall
import GumpMath.SkinTorus1014FwUnique
import GumpMath.SkinDice
import GumpMath.SkinDeaf
import GumpMath.SkinDeafB
import GumpMath.SkinDepthSmall
import GumpMath.SkinMarg
import GumpMath.SkinDiceAll
import GumpMath.SkinMarg2
import GumpMath.SkinMarg2More
open Gump Gump.Skin
#print axioms Skin.weight_cylinder
#print axioms Skin.P_eq_filter
#print axioms Skin.skin_rows_sum_one
#print axioms Skin.skin_kernel_nonneg
#print axioms Skin.empty_of_three
#print axioms Skin.Layered.dead_above
#print axioms Skin.Layered.empty_absorbing
#print axioms Skin.Layered.face_closed
#print axioms Skin.Layered.next_of_firewall
#print axioms Skin.Layered.still_of_firewall
#print axioms Skin.Layered.coin_nbrs_le_three
#print axioms Skin.exists_dominant
#print axioms Skin.skin_face_death
#print axioms Skin.log_lifetime
#print axioms Skin.Data.next_eq
#print axioms Skin.qsd_le
#print axioms Skin.surv_le
#print axioms Skin.dominant_ge
#print axioms Skin.Data.rate
#print axioms Skin.Data.surv
#print axioms Skin.ofTorus_layered
#print axioms Skin.ofTorus_empty
#print axioms Skin.ofTorus_face_closed
#print axioms Skin.ofTorus_three
#print axioms Skin.mem_octCells
#print axioms Skin.ofHull_layered
#print axioms Skin.ofHull_empty
#print axioms Skin.ofHull_face_closed
#print axioms Skin.ofHull_three
#print axioms Skin.ring_still
#print axioms Skin.ringCfg_iff
#print axioms Skin.ofHull_ring_fixed
#print axioms Skin.ringState_living
#print axioms Skin.ofHull_ring_forever
#print axioms Skin.ofHull_lambda_one
#print axioms Skin.torus1011_rate
#print axioms Skin.torus1012_rate
#print axioms Skin.torus1013_rate
#print axioms Skin.hull11_rate
#print axioms Skin.closed_absorbing
#print axioms Skin.killedBy_death
#print axioms Skin.fixed_survival
#print axioms Skin.fixed_lambda_one
#print axioms Skin.killedBy_fixed
#print axioms Skin.Data.frozen_spec
#print axioms Skin.Layered.band_closed
#print axioms Skin.Layered.deaf
#print axioms Skin.Layered.fw_closed
#print axioms Skin.Data.rateK
#print axioms Skin.low_bits_iff
#print axioms Skin.countP_offsets_dot
#print axioms Skin.count_layers
#print axioms Skin.ofTorus_cfg_layer
#print axioms Skin.ofHull_cfg_layer
#print axioms Skin.ofTorus_firewall
#print axioms Skin.ofHull_firewall
#print axioms Skin.ofTorus_fw_closed
#print axioms Skin.ofHull_fw_closed
#print axioms Skin.ofTorus_no_firewall
#print axioms Skin.ofHull_no_firewall
#print axioms Skin.ofTorus_firewall_iff
#print axioms Skin.ofHull_firewall_iff
#print axioms Skin.torus1014Fw_rate
#print axioms Skin.hull54_fw_lambda_one
#print axioms Skin.hull75_fw_lambda_one
#print axioms Skin.vcube_still
#print axioms Skin.vcube_fixed
#print axioms Skin.vcube_living
#print axioms Skin.ofHull4_fw_lambda_one
#print axioms Gump.Chain.KilledChain.OneClass.qsd_unique
#print axioms Gump.Chain.KilledChain.OneClass.dominant
#print axioms Skin.Data.oneClass_of
#print axioms Skin.torus1011U_unique
#print axioms Skin.torus1011U_unique_lambda
#print axioms Skin.torus1012U_unique
#print axioms Skin.torus1012U_unique_lambda
#print axioms Skin.torus1013U_unique
#print axioms Skin.torus1013U_unique_lambda
#print axioms Skin.hull11U_unique
#print axioms Skin.hull11U_unique_lambda
#print axioms Skin.torus1014FwU_unique
#print axioms Skin.torus1014FwU_unique_lambda
#print axioms Skin.Pd_marg
#print axioms Skin.Pd_rows
#print axioms Skin.hull1_dice
#print axioms Skin.hull1_ne
#print axioms Skin.deaf_closed
#print axioms Skin.deaf_of_fixed
#print axioms Skin.Layered.deaf_of_band
#print axioms Skin.deafKill_closed
#print axioms Skin.fw_le_deaf
#print axioms Skin.vcube_deaf
#print axioms Skin.ofHull_no_firewall_of
#print axioms Skin.ofHull_band_levels
#print axioms Skin.ofHull_firewall_iff5
#print axioms Skin.torus1_dice
#print axioms Skin.torus1_ne
#print axioms Skin.sum_heads
#print axioms Skin.Data.marg_binom
#print axioms Skin.aliveProb_eq
#print axioms Skin.Data.marg_dice
#print axioms Skin.pd_eq_faceP
#print axioms Skin.hull3_pd_dice
#print axioms Skin.torus113_pd_dice
#print axioms Skin.torus103_pd_dice
#print axioms Skin.sum_heads2
#print axioms Skin.Data.marg_two
#print axioms Skin.pd_eq_faceP2
#print axioms Skin.hull3_pd_dice2
#print axioms Skin.torus113_pd_dice2
#print axioms Skin.torus103_pd_dice2
#print axioms Skin.hull5_pd_dice2
#print axioms Skin.hull7_pd_dice2
#print axioms Skin.torus202_pd_dice2
#print axioms Skin.ring_deaf
#print axioms Skin.hull54_deaf
#print axioms Skin.hull75_deaf
#print axioms Skin.next_mod
#print axioms Skin.deaf_iff_upTo
#print axioms Skin.deafKillB_eq
