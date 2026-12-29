import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R402. Echo residual and the product-law error in finite real coordinates. -/
namespace Echo402

theorem residual {ι : Type} [Fintype ι] (v d : ι → ℝ) (u : ℝ)
    (unit : ∑ i, (d i)^2 = 1) (overlap : ∑ i, v i*d i = u) :
    (∑ i, (v i-u*d i)^2) = (∑ i, (v i)^2)-u^2 := by
  have h (i : ι) : (v i-u*d i)^2 = (v i)^2-2*u*(v i*d i)+u^2*(d i)^2 := by ring
  simp_rw [h]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    unit, overlap]
  ring

theorem exact {ι : Type} [Fintype ι] (v d : ι → ℝ) (u : ℝ)
    (unit : ∑ i, (d i)^2 = 1) (overlap : ∑ i, v i*d i = u)
    (score : ∑ i, (v i)^2 = u^2) : ∀ i, v i=u*d i := by
  have t := residual v d u unit overlap
  rw [score, sub_self] at t
  intro i
  have r := Finset.single_le_sum (f := fun j => (v j-u*d j)^2)
    (fun j _ => sq_nonneg (v j-u*d j)) (Finset.mem_univ i)
  rw [t] at r
  nlinarith

theorem noisy (q m e u h k : ℝ) (cal : q ≤ m+e) (small : |k| ≤ h) :
    q-2*u*(u-k)+u^2 ≤ m+e-u^2+2 * |u| * h := by
  have b := mul_le_mul_of_nonneg_left small (abs_nonneg u)
  rw [← abs_mul] at b
  linarith [le_abs_self (u*k)]

theorem seven (x : ℝ) (lo : -1 ≤ x) (hi : x ≤ 1) :
    let p := 1/2+x/5-x^2/10+2*x^3/5; -1/5 ≤ p ∧ p ≤ 1 := by
  dsimp only
  constructor
  · have t : 0 ≤ 4*x^2-5*x+7 := by nlinarith [sq_nonneg (8*x-5)]
    linarith [mul_nonneg (show 0 ≤ x+1 by linarith) t]
  · have t : 0 ≤ 4*x^2+3*x+5 := by nlinarith [sq_nonneg (8*x+3)]
    linarith [mul_nonneg (show 0 ≤ 1-x by linarith) t]

end Echo402

#print axioms Echo402.residual
#print axioms Echo402.exact
#print axioms Echo402.noisy
#print axioms Echo402.seven
