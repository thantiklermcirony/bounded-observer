import Mathlib

namespace Links365
open Finset Real

/-- The compressed writer effect is half identity inside the known sector.
Even the expectation of a remote observable factors through the write. -/
theorem fresh {M : Type*} [Ring M] [StarRing M] (p k g y : M)
    (hp : star p = p) (hg : p * g = g)
    (cal : p * star k * k * p + p * star k * k * p = p)
    (sep : Commute y k) (locality : Commute p y) :
    star (k*g) * y * (k*g) + star (k*g) * y * (k*g) = star g * y * g := by
  have l : star g * p = star g := by
    simpa only [star_mul,hp] using congrArg star hg
  have c : y * k = k * y := sep.eq
  have cp : p * y = y * p := locality.eq
  have aux : star g * (p * star k * k * p) * (y*g) =
      star (k*g) * y * (k*g) := by
    rw [star_mul]
    simp only [mul_assoc]
    rw [← mul_assoc p y, cp, mul_assoc y p, hg, ← mul_assoc y k, c]
    simp only [← mul_assoc,l]
  rw [← aux, ← add_mul, ← mul_add, cal,l,mul_assoc]

theorem relay_product {n : ℕ} (x : ℕ → ℝ) (s : ℕ → ℝ)
    (start : x 0 ≤ 1) (pos : ∀ i < n, 0 ≤ s i)
    (link : ∀ i < n, x (i+1) ≤ x i * s i) :
    x n ≤ ∏ i ∈ range n, s i := by
  induction n with
  | zero => simpa using start
  | succ n ih =>
    have t := ih (fun i h => pos i (Nat.lt_succ_of_lt h))
      (fun i h => link i (Nat.lt_succ_of_lt h))
    rw [prod_range_succ]
    exact (link n (Nat.lt_succ_self n)).trans
      (mul_le_mul_of_nonneg_right t (pos n (Nat.lt_succ_self n)))

theorem layers {I E : Type*} [Fintype I] [Fintype E]
    (w : I → ℝ) (a cost : E → ℝ) (hits : I → E → ℝ)
    (pw : ∀ i, 0 ≤ w i) (pa : ∀ e, 0 ≤ a e)
    (cut : ∀ i, π / 4 ≤ ∑ e, hits i e * a e)
    (length : ∀ e, ∑ i, w i * hits i e ≤ cost e) :
    (∑ i, w i) * (π / 4) ≤ ∑ e, cost e * a e := by
  rw [sum_mul]
  calc
    _ ≤ ∑ i, w i * ∑ e, hits i e * a e :=
      sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (cut i) (pw i))
    _ = ∑ e, (∑ i, w i * hits i e) * a e := by
      simp_rw [mul_sum, ← mul_assoc, sum_mul]
      rw [sum_comm]
    _ ≤ _ := sum_le_sum (fun e _ => mul_le_mul_of_nonneg_right (length e) (pa e))

#print axioms fresh
#print axioms relay_product
#print axioms layers
end Links365
