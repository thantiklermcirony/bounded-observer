import Mathlib.Analysis.Normed.Ring.Basic
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith

namespace Transfer489

variable {R : Type} [NormedRing R]

theorem sandwich (x y z : R) (hx : ‖x‖ ≤ 1) (hz : ‖z‖ ≤ 1) :
    ‖x*y*z‖ ≤ ‖y‖ := by
  calc
    _ ≤ ‖x*y‖*‖z‖ := norm_mul_le _ _
    _ ≤ ‖x*y‖*1 := mul_le_mul_of_nonneg_left hz (norm_nonneg _)
    _ = ‖x*y‖ := mul_one _
    _ ≤ ‖x‖*‖y‖ := norm_mul_le _ _
    _ ≤ 1*‖y‖ := mul_le_mul_of_nonneg_right hx (norm_nonneg _)
    _ = _ := one_mul _

theorem defect (x y z : R) (hy : ‖y‖ ≤ 1/2) (hz : ‖z‖ ≤ 1) :
    ‖x*y*z‖ ≤ ‖x‖/2 := by
  have h1 := norm_mul_le (x*y) z
  have h2 := norm_mul_le x y
  linarith [mul_le_mul_of_nonneg_left hz (norm_nonneg (x*y)),
    mul_le_mul_of_nonneg_left hy (norm_nonneg x)]

theorem transport (H A V W G : R) (hv : ‖V‖ ≤ 1) (hw : ‖W‖ ≤ 1)
    (hg : ‖G‖ ≤ 1/2) (eps : ℝ) (left : ‖H*V-V*A‖ ≤ eps)
    (right : ‖W*H-A*W‖ ≤ eps) :
    ‖H*(V*G*W)-(V*G*W)*H‖ ≤ ‖A*G-G*A‖+eps := by
  have e : H*(V*G*W)-(V*G*W)*H =
      V*(A*G-G*A)*W + ((H*V-V*A)*G*W-V*G*(W*H-A*W)) := by noncomm_ring
  have a : ‖V*G*(W*H-A*W)‖ ≤ eps/2 := by
    have h : ‖V*G‖ ≤ 1/2 := by
      linarith [norm_mul_le V G,mul_le_mul_of_nonneg_right hv (norm_nonneg G)]
    linarith [norm_mul_le (V*G) (W*H-A*W),mul_le_mul_of_nonneg_right h (norm_nonneg (W*H-A*W))]
  rw [e]
  refine le_trans (norm_add_le _ _) (add_le_add (sandwich _ _ _ hv hw) ?_)
  apply le_trans (norm_sub_le _ _)
  linarith [defect (H*V-V*A) G W hg hw]

theorem compress (H A V W F : R) (hv : ‖V‖ ≤ 1) (hw : ‖W‖ ≤ 1)
    (hf : ‖F‖ ≤ 1/2) (eps : ℝ) (left : ‖H*V-V*A‖ ≤ eps)
    (right : ‖W*H-A*W‖ ≤ eps) :
    ‖A*(W*F*V)-(W*F*V)*A‖ ≤ ‖H*F-F*H‖+eps := by
  apply transport A H W V F hw hv hf eps
  · rwa [norm_sub_rev]
  · rwa [norm_sub_rev]

end Transfer489

#print axioms Transfer489.sandwich
#print axioms Transfer489.defect
#print axioms Transfer489.transport
#print axioms Transfer489.compress
