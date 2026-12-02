/- ref-skin: the successor's headline theorems (as built at the time of the run): statements and axioms.
  cd research/blast/lean/mathlib && lake env lean /home/user/gump-for-agents/research/blast/ref-skin/SuccAxioms.lean -/
import GumpMath.SkinTorus1014Fw
import GumpMath.SkinCorner
import GumpMath.SkinUniqueSmall
open Gump Gump.Skin
#print axioms Skin.closed_absorbing
#print axioms Skin.Layered.fw_closed
#print axioms Skin.fixed_lambda_one
#print axioms Skin.Data.frozen_spec
#print axioms Skin.ofTorus_firewall_iff
#print axioms Skin.ofHull_firewall_iff
#print axioms Skin.torus1014Fw_rate
#print axioms Skin.hull54_fw_lambda_one
#print axioms Skin.hull75_fw_lambda_one
#print axioms Skin.vcube_fixed
#print axioms Skin.ofHull4_fw_lambda_one
#check @Skin.ofHull4_fw_lambda_one
#check @Skin.vcube_fixed
