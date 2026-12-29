import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R401. Row variance and the finite bandwidth penalty. -/
namespace Loss401

theorem row (v w a b : ℝ) (h : a+b=1) :
    a^2*v+b^2*w-v*w =
    (a*v-b*w)^2 + (1-v-w)*(a^2*v+b^2*w) := by
  have ha : a = 1-b := by linarith
  rw [ha]
  ring

theorem bound (v w a b : ℝ) (h : a+b=1) (hv : 0 ≤ v)
    (hs : v+w ≤ 1) (hb : b^2 ≤ a^2) :
    b^2*((1-v-w)*(v+w)) ≤ a^2*v+b^2*w-v*w := by
  rw [row v w a b h]
  have t := mul_nonneg (show 0 ≤ 1-v-w by linarith)
    (mul_nonneg (sub_nonneg.mpr hb) hv)
  linarith [sq_nonneg (a*v-b*w)]

theorem total {I : Type} [Fintype I] (v w : I → ℝ)
    (a b k : ℝ) (h : a+b=1) (hv : ∀ i, 0 ≤ v i)
    (hs : ∀ i, v i + w i ≤ 1) (hb : b^2 ≤ a^2)
    (blank : ∑ i, v i = k) (target : b * (∑ i, w i) = a*k) :
    b^2*(∑ i, (1-v i-w i)*(v i+w i)) ≤ a*k - ∑ i, v i*w i := by
  have t := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => bound (v i) (w i) a b h (hv i) (hs i) hb)
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, ← Finset.mul_sum, blank] at t
  linarith [congrArg (b * ·) target, congrArg (a*k * ·) h]

theorem price (leak rate wtSq piSq loss b k : ℝ)
    (base : b^2 * leak ≤ k * loss)
    (comm : 2*rate ≤ wtSq*leak) (speed : k*piSq ≤ 4*rate)
    (hk : 0 < k) (ht : 0 < wtSq) :
    b^2 * piSq ≤ 2*wtSq*loss := by
  apply le_of_mul_le_mul_left _ hk
  linarith [mul_le_mul_of_nonneg_left base ht.le,
    mul_le_mul_of_nonneg_left comm (sq_nonneg b),
    mul_le_mul_of_nonneg_left speed (sq_nonneg b)]

end Loss401

#print axioms Loss401.row
#print axioms Loss401.bound
#print axioms Loss401.total
#print axioms Loss401.price
