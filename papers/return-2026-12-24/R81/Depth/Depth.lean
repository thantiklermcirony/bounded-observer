import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Depth
noncomputable section
open Finset

-- The time and spectrum indices are arbitrary. A trial polynomial gives
-- an upper bound at each query. Mixing times gives a bound for all spectra.
theorem ceiling {T E : Type*} [Fintype T] [Fintype E]
    (mu : E → ℝ) (w : T → ℝ) (r : T → E → ℝ) (g cap : ℝ)
    (m0 : ∀ j, 0 ≤ mu j) (m1 : ∑ j, mu j = 1)
    (w0 : ∀ i, 0 ≤ w i) (w1 : ∑ i, w i = 1)
    (query : ∀ i, g ≤ ∑ j, mu j*r i j)
    (frequency : ∀ j, ∑ i, w i*r i j ≤ cap) : g ≤ cap := by
  calc
    g = ∑ i, w i * g := by rw [← sum_mul,w1,one_mul]
    _ ≤ ∑ i, w i * ∑ j, mu j*r i j :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (query i) (w0 i)
    _ = ∑ j, mu j * ∑ i, w i*r i j := by
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ ∑ j, mu j * cap :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (frequency j) (m0 j)
    _ = cap := by rw [← sum_mul,m1,one_mul]

theorem fit {E : Type*} [Fintype E] (mu r a : E → ℝ)
    (m0 : ∀ j, 0 ≤ mu j) (orth : ∑ j, mu j*r j*a j = 0) :
    ∑ j, mu j*(r j)^2 ≤ ∑ j, mu j*(r j+a j)^2 := by
  calc
    _ = ∑ j, mu j*(r j)^2 + 2 * (∑ j, mu j*r j*a j) := by rw [orth]; ring
    _ ≤ _ := by
      rw [mul_sum,← sum_add_distrib]
      apply sum_le_sum
      intro j _
      linarith only [mul_nonneg (m0 j) (sq_nonneg (a j))]

theorem bernstein {E : Type*} [Fintype E] (b c : E → ℝ) (L : ℝ)
    (p : ∀ j, 0 ≤ b j) (h : ∑ j, b j=1) (lo : ∀ j, L ≤ c j) :
    L ≤ ∑ j, b j*c j := by
  have a : L=∑ j, b j*L := by rw [← sum_mul,h,one_mul]
  exact a.le.trans (sum_le_sum (fun j _ => mul_le_mul_of_nonneg_left (lo j) (p j)))

theorem scores (q : ℝ) (h : q^2 = 3/32) (pos : 0 ≤ q) :
    3/10 < q*(9848/10000) ∧ q*(8248/10000) < 3/10 := by
  have a : 306/1000 < q := by
    by_contra! bad
    nlinarith only [h,mul_nonneg (sub_nonneg.mpr bad) (show 0≤306/1000+q by linarith)]
  have b : q < 307/1000 := by
    by_contra! bad
    nlinarith only [h,mul_nonneg (sub_nonneg.mpr bad) (show 0≤307/1000+q by linarith)]
  constructor <;> linarith

theorem endpoint (n : ℕ) (u p : ℝ) (cap : 2^(2*n)*u ≤ 1)
    (eq : p = (2*(1/2:ℝ))^(2*n)*u) : p ≤ (1/2:ℝ)^(2*n) := by
  rw [eq, mul_pow, mul_right_comm, mul_comm]
  exact mul_le_of_le_one_right (by positivity) cap

theorem eight : ((1:ℝ)/2)^(2*8) = 1/65536 := by norm_num

end
end Depth

#print axioms Depth.ceiling
#print axioms Depth.fit
#print axioms Depth.bernstein
#print axioms Depth.scores
#print axioms Depth.endpoint
#print axioms Depth.eight
