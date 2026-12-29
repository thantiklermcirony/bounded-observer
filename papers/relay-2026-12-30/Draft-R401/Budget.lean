import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R401. Finite entropy lower bound from the spectral rows.
The index may include the source, an energy row and a preparation eigenvector.
The weights include the squared overlap divided by the source and device dimensions.
The supporting line may be chosen anywhere below the log cost. -/

namespace Budget401
open Real

theorem space (v w c : ℝ) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (hc : 0 ≤ c) (h : v + w ≤ 1) :
    v * (1 + c * w / (1 - w)) ≤ v + c * w := by
  rcases hv.eq_or_lt with e | e
  · subst v
    simpa using mul_nonneg hc hw
  have d : 0 < 1-w := by linarith
  rw [mul_add, mul_one, mul_div_assoc', add_le_add_iff_left, div_le_iff₀ d]
  nlinarith [mul_le_mul_of_nonneg_right (show v ≤ 1-w by linarith) (mul_nonneg hc hw)]

theorem tangent (x y : ℝ) (hx : 0 ≤ x) (hy : 0 < y) :
    x - y ≤ x * (log x - log y) := by
  rcases hx.eq_or_lt with e | e
  · subst x; simp [hy.le]
  have t := mul_le_mul_of_nonneg_right (log_le_sub_one_of_pos (div_pos hy e)) e.le
  rw [log_div hy.ne' e.ne', sub_mul, sub_mul, div_mul_cancel₀ _ e.ne'] at t
  linarith

theorem cost {I : Type} [Fintype I] (h x y : I → ℝ)
    (hh : ∀ i, 0 ≤ h i) (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 < y i)
    (mass : ∑ i, h i * x i = 1) (room : ∑ i, h i * y i ≤ 1) :
    (∑ i, h i * x i * log (y i)) ≤ ∑ i, h i * x i * log (x i) := by
  have b := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (tangent (x i) (y i) (hx i) (hy i)) (hh i))
  simp only [mul_sub, ← mul_assoc, Finset.sum_sub_distrib] at b
  linarith

theorem envelope {I : Type} [Fintype I] (h x y w : I → ℝ) (a b : ℝ)
    (hh : ∀ i, 0 ≤ h i) (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 < y i)
    (mass : ∑ i, h i * x i = 1) (room : ∑ i, h i * y i ≤ 1)
    (line : ∀ i, a * w i + b ≤ log (y i)) :
    a * (∑ i, h i * x i * w i) + b ≤ ∑ i, h i * x i * log (x i) := by
  apply le_trans _ (cost h x y hh hx hy mass room)
  have t := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (line i) (mul_nonneg (hh i) (hx i)))
  simp only [mul_add, mul_left_comm (h _ * x _) a, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul, mass, one_mul] at t
  exact t

end Budget401

#print axioms Budget401.space
#print axioms Budget401.tangent
#print axioms Budget401.cost
#print axioms Budget401.envelope
