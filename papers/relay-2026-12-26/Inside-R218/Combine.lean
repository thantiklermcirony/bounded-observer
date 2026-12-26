import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum

namespace Combine218

-- s is the positive spectral certificate. x and m already have their chosen signs.
-- r and t are squared departures of the drift and shape matrices from the plane.
theorem certificate {A D C K H η u v s r t ε m x y : ℝ}
    (ha : 0 ≤ A) (hd : 0 ≤ D) (hs : 0 ≤ s) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (wa : D*K+C+1 ≤ A) (wd : C+1 ≤ D*v) (wh : D*η ≤ u/2)
    (cm : s-H*ε ≤ m)
    (cx : v*r-η*t-K*(s+ε) ≤ x)
    (cy : u*t-C*(r+s+ε) ≤ y) :
    s+r+(u/2)*t ≤ A*m+D*x+y+(A*H+D*K+C)*ε := by
  linarith only [mul_le_mul_of_nonneg_left cm ha, mul_le_mul_of_nonneg_left cx hd,
    cy, mul_le_mul_of_nonneg_right wa hs, mul_le_mul_of_nonneg_right wd hr,
    mul_le_mul_of_nonneg_right wh ht]

theorem fixedWeights {C u v : ℝ} (hc : 0 ≤ C) (hu : 0 < u) (hv : 0 < v)
    (K : ℝ → ℝ) (hk : ∀ η, 0 < η → 0 ≤ K η) (L : ℝ) (hl : 0 ≤ L) :
    ∃ D η A : ℝ, 0 < D ∧ 0 < η ∧ 0 < A ∧ L ≤ A ∧
    D*K η+C+1 ≤ A ∧ C+1 ≤ D*v ∧ D*η ≤ u/2 := by
  let D := (C+1)/v
  have hd : 0 < D := div_pos (by linarith) hv
  let η := (u/2)/D
  have he : 0 < η := div_pos (by linarith) hd
  have hp := mul_nonneg hd.le (hk η he)
  refine ⟨D,η,D*K η+C+1+L,hd,he,by linarith,by linarith,by linarith,?_,?_⟩
  · exact le_of_eq (div_mul_cancel₀ _ hv.ne').symm
  · exact le_of_eq (mul_div_cancel₀ _ hd.ne')

theorem stable {u s r t ε W c : ℝ} (budget : W ≤ ε)
    (lower : s+r+(u/2)*t ≤ W+c*ε) :
    s+r+(u/2)*t ≤ (1+c)*ε := by
  linarith

theorem exact_zero {u s r t : ℝ} (hu : 0 < u)
    (hs : 0 ≤ s) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (bound : s+r+(u/2)*t ≤ 0) : s=0 ∧ r=0 ∧ t=0 := by
  have h := mul_nonneg (show 0 ≤ u/2 by linarith) ht
  have hz : t=0 := by
    by_contra hn
    have hp := mul_pos (show 0 < u/2 by linarith) (lt_of_le_of_ne ht (Ne.symm hn))
    linarith
  exact ⟨by linarith,by linarith,hz⟩

theorem absorb (a b η : ℝ) (hp : 0 < η) : 2*a*b ≤ η*a^2 + b^2/η := by
  apply (mul_le_mul_iff_left₀ hp).mp
  rw [add_mul,div_mul_cancel₀ _ hp.ne']
  nlinarith only [sq_nonneg (η*a-b)]

theorem smooth_bound {x y z c e : ℝ} (h : x ≤ y+z) (h₁ : y ≤ c*e)
    (h₂ : z ≤ x/2) : x ≤ 2*c*e := by
  linarith

end Combine218

#print axioms Combine218.certificate
#print axioms Combine218.fixedWeights
#print axioms Combine218.stable
#print axioms Combine218.exact_zero
#print axioms Combine218.absorb
#print axioms Combine218.smooth_bound
