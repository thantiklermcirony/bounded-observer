import Mathlib

/-! Scalar parts of the local record bounds. The spin and propagation proofs are in the paper. -/
namespace Local385
open Real
noncomputable section

theorem exposure (q y : ℝ) (h : y^2 ≤ q)
    (detect : 9/1000 ≤ 2/10^8 + 18*y + 48128*q) :
    5/10^8 < q := by
  by_contra! small
  have z : y ≤ 23/100000 := by
    apply le_of_sq_le_sq _ (by norm_num)
    linarith
  linarith

theorem spatial (q d a t c m : ℝ) (ht : 0 ≤ t) (ha : 0 < a) (hm : 0 < m)
    (need : c^4*d^4 < q) (available : q ≤ a^3*t^4) (ports : q ≤ m*t) :
    c*d < a^(3/4 : ℝ)*t ∧ c^4*d^4/m < t := by
  constructor
  · by_contra! h
    have ht' := pow_le_pow_left₀ (show 0 ≤ a^(3/4 : ℝ)*t by positivity) h 4
    rw [mul_pow,mul_pow,← Real.rpow_mul_natCast ha.le] at ht'
    norm_num at ht'
    linarith
  · apply (div_lt_iff₀ hm).mpr
    linarith

theorem trade (D m M : ℝ) (hD : 0 < D) (hm : 0 < m)
    (lo : min m (D^3) ≤ M) (hi : M ≤ m) (cap : M ≤ 2*D^3) :
    D^4 / M ≤ max D (D^4 / m) ∧
    M * max D (D^4 / m) ≤ 2*D^4 := by
  have hp : 0 < M := lt_of_lt_of_le (lt_min hm (pow_pos hD _)) lo
  constructor
  · rcases le_total m (D^3) with h|h
    · rw [min_eq_left h] at lo
      rw [le_antisymm hi lo]
      exact le_max_right _ _
    · rw [min_eq_right h] at lo
      apply le_trans _ (le_max_left _ _)
      apply (div_le_iff₀ hp).mpr
      nlinarith [mul_le_mul_of_nonneg_left lo hD.le]
  · rw [mul_max_of_nonneg _ _ hp.le]
    apply max_le
    · nlinarith [mul_le_mul_of_nonneg_right cap hD.le]
    · rw [← mul_div_assoc]
      apply (div_le_iff₀ hm).mpr
      nlinarith [mul_le_mul_of_nonneg_right hi (show 0 ≤ D^4 by positivity),
        show 0 ≤ D^4*m by positivity]

theorem clock (M R n : ℝ) (hm : 0 < M) (hr : 0 < R)
    (hn : 10^15*M*R^2 ≤ n) :
    (10^13*M) * (R/2500) * (R/1000) / n ≤ 4/10^9 := by
  have h : 0 < n := lt_of_lt_of_le (by positivity) hn
  apply (div_le_iff₀ h).mpr
  linarith

theorem localGap (ideal spread energy slow fastOut slowOut : ℝ)
    (turn : 218/10000 ≤ ideal)
    (h₁ : spread ≤ 904/100000) (h₂ : energy ≤ 219/100000)
    (h₃ : slow ≤ 354/1000000)
    (h₄ : ideal ≤ fastOut + spread + energy + 3/1000000)
    (h₅ : slowOut ≤ slow + 3/1000000) :
    1/100 < fastOut - slowOut ∧ 1/10000 < fastOut^2 ∧ slowOut < 36/100000 := by
  have h : 1/100 < fastOut := by linarith
  refine ⟨by linarith, ?_, by linarith⟩
  nlinarith

end
end Local385
#print axioms Local385.exposure
#print axioms Local385.spatial
#print axioms Local385.trade
#print axioms Local385.clock
#print axioms Local385.localGap
