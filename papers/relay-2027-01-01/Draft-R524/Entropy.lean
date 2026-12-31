import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Inside524.Entropy

open Real Finset

variable {Ω : Type*} [Fintype Ω]

theorem point (p q z : ℝ) (hp : 0 ≤ p) (hq : 0 < q)
    (hn : 0 ≤ z) (safe : 0 < p → 0 < z) :
    p * log z + p - q*z ≤ p * log (p/q) := by
  rcases eq_or_lt_of_le hp with h|h
  · subst p
    simp only [zero_mul,add_zero,sub_nonpos]
    exact mul_nonneg hq.le hn
  have hz := safe h
  have a := Real.log_le_sub_one_of_pos (show 0 < z/(p/q) by positivity)
  rw [Real.log_div hz.ne' (by positivity)] at a
  have step := mul_le_mul_of_nonneg_left a hp
  rw [mul_sub, mul_sub, show p * (z/(p/q)) = q*z by field_simp] at step
  linarith

theorem witness (p q z : Ω → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i)
    (hn : ∀ i, 0 ≤ z i) (safe : ∀ i, 0 < p i → 0 < z i) (total : ∑ i, p i = 1)
    (budget : ∑ i, q i * z i ≤ 1) :
    ∑ i, p i * log (z i) ≤ ∑ i, p i * log (p i/q i) := by
  have bound := sum_le_sum (s := univ) (fun i _ => point (p i) (q i) (z i) (hp i) (hq i) (hn i) (safe i))
  rw [sum_sub_distrib,sum_add_distrib,total] at bound
  linarith only [bound,budget]

theorem support (p q e : Ω → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i)
    (he : ∀ i, 0 ≤ e i) (safe : ∀ i, 0 < p i → e i = 1)
    (total : ∑ i, p i = 1) (N : ℝ) (big : 0 < N)
    (budget : N * (∑ i, q i * e i) ≤ 1) :
    log N ≤ ∑ i, p i * log (p i/q i) := by
  have t := witness p q (fun i => e i * N) hp hq
    (fun i => mul_nonneg (he i) big.le) (fun i h => by rw [safe i h, one_mul]; exact big)
    total (by simp only [← mul_assoc,← sum_mul]; rwa [mul_comm])
  have pointwise (i : Ω) : p i * log (e i * N) = p i * log N := by
    rcases eq_or_lt_of_le (hp i) with h|h
    · rw [← h,zero_mul,zero_mul]
    · rw [safe i h,one_mul]
  simp only [pointwise,← sum_mul,total,one_mul] at t
  exact t

end Inside524.Entropy

#print axioms Inside524.Entropy.point
#print axioms Inside524.Entropy.witness
#print axioms Inside524.Entropy.support
