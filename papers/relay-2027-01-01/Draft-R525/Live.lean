import Chance

namespace Inside525.Live

open Finset

theorem tangent (h r l q p : ℝ) (hr : 0 ≤ r) (hl : 0 ≤ l)
    (hp : 0 ≤ h) (cap : h ≤ q) (hit : h ≤ r*l) :
    2*p*h ≤ p^2*r + q*l := by
  have product := mul_le_mul cap hit hp (hp.trans cap)
  rcases eq_or_lt_of_le hr with eq|gt
  · have h0 : h = 0 := by rw [← eq,zero_mul] at hit; exact le_antisymm hit hp
    rw [h0,mul_zero,← eq,mul_zero,zero_add]
    exact mul_nonneg (hp.trans cap) hl
  · apply le_of_mul_le_mul_left _ gt
    nlinarith only [product,sq_nonneg (p*r-h)]

variable {I : Type*} [Fintype I]

theorem adaptive (h r l : I → ℝ) (q n : ℝ)
    (hr : ∀ i, 0 ≤ r i) (hl : ∀ i, 0 ≤ l i)
    (hp : ∀ i, 0 ≤ h i) (cap : ∀ i, h i ≤ q) (hit : ∀ i, h i ≤ r i * l i)
    (total : ∑ i, r i = 1) (room : ∑ i, l i = n) :
    (∑ i, h i)^2 ≤ q*n := by
  let p := ∑ i, h i
  have v := sum_le_sum (s := univ) (fun i _ =>
    tangent _ _ _ _ p (hr i) (hl i) (hp i) (cap i) (hit i))
  rw [sum_add_distrib,← mul_sum,← mul_sum,← mul_sum,total,room] at v
  unfold p at v
  nlinarith only [v]

theorem prearranged (h r l : I → ℝ) (q n : ℝ)
    (hl : ∀ i, 0 ≤ l i)
    (cap : ∀ i, r i ≤ q) (hit : ∀ i, h i ≤ r i * l i)
    (room : ∑ i, l i = n) :
    ∑ i, h i ≤ q*n := by
  rw [← room,mul_sum]
  exact sum_le_sum (fun i _ => (hit i).trans (mul_le_mul_of_nonneg_right (cap i) (hl i)))

theorem fixed (d m p : ℝ) (pos : 0 ≤ d) (span : m ≤ 1-d)
    (bound : p ≤ 1/4 + d*m/4) : p ≤ 5/16 := by
  nlinarith only [bound,mul_le_mul_of_nonneg_left span pos,sq_nonneg (d-1/2)]

theorem twoBits (F e : ℝ)
    (ineq : F ≤ (1/4 + e)*(28/15)) : 15*F-28*e ≤ 7 := by
  linarith only [ineq]

end Inside525.Live

#print axioms Inside525.Live.tangent
#print axioms Inside525.Live.adaptive
#print axioms Inside525.Live.prearranged
#print axioms Inside525.Live.fixed
#print axioms Inside525.Live.twoBits
