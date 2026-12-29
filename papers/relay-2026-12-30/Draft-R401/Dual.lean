import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R401. Bessel estimate to the projection inequality.
The index may include every letter and every energy row. -/
namespace Dual401

theorem productBound (x y z f : ℝ)
    (h : (1-z)*x^2 + z*y^2 ≤ z*(1-z))
    (hf : 4*f=(1+x)^2-y^2) : (z+x)^2 ≤ 4*z*f := by
  linarith [congrArg (z * ·) hf]

theorem linear (x y z f t : ℝ) (hz : 0 ≤ z) (hp : 0 ≤ f)
    (h : (1-z)*x^2 + z*y^2 ≤ z*(1-z))
    (hf : 4*f=(1+x)^2-y^2) : 2*t*(z+x) - t^2*z ≤ 4*f := by
  have p := productBound x y z f h hf
  rcases hz.eq_or_lt with e | e
  · subst z
    have hx : x = 0 := by nlinarith
    rw [hx]; linarith
  apply le_of_mul_le_mul_left _ e
  linarith [sq_nonneg (z+x-t*z)]

theorem projection {I : Type} [Fintype I] (x y z f : I → ℝ)
    (u v t : ℝ) (hz : ∀ i, 0 ≤ z i) (hp : ∀ i, 0 ≤ f i)
    (h : ∀ i, (1-z i)*x i^2 + z i*y i^2 ≤ z i*(1-z i))
    (hf : ∀ i, 4*f i=(1+x i)^2-y i^2)
    (h₁ : ∑ i, (z i+x i) = 2*u) (h₂ : ∑ i, z i = u+v)
    (hd : t*(u+v) = 2*u) (hs : 0 ≤ u+v) :
    u^2 ≤ (u+v) * (∑ i, f i) := by
  have r := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => linear (x i) (y i) (z i) (f i) t (hz i) (hp i) (h i) (hf i))
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum,
    h₁, h₂] at r
  have q := mul_le_mul_of_nonneg_left r hs
  linarith [congrArg (fun a => a^2) hd, congrArg (4*u * ·) hd]

end Dual401

#print axioms Dual401.productBound
#print axioms Dual401.linear
#print axioms Dual401.projection
