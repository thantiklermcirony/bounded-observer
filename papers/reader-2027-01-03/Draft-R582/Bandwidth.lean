import Mathlib

namespace PassiveClock
open Finset
/-! Energies may already be multiplied by the experimental duration. The two
    endpoint energies are included. Counts r here denote m-1 spectators. -/
theorem gap (r u v a b : ℝ) (comparison : a+r*v ≤ b+r*u) :
    r*(v-u) ≤ b-a := by linarith

theorem interval_sum (n : ℕ) (lo hi : ℕ → ℝ) :
    hi n - lo 0 = (∑ i ∈ range (n+1), (hi i-lo i)) +
      ∑ i ∈ range n, (lo (i+1)-hi i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ (fun i => lo (i+1)-hi i) n]
    linarith

theorem bound (n : ℕ) (pos : 0 < n) (lo hi : ℕ → ℝ) (w r u v : ℝ)
    (hr : 0 ≤ r) (hu : w ≤ v-u)
    (front : lo 0 ≤ hi 0) (back : lo n ≤ hi n)
    (inside : ∀ i, 0 < i → i < n → w ≤ hi i-lo i)
    (pairs : ∀ i, i < n → hi i+r*v ≤ lo (i+1)+r*u) :
    ((n:ℝ)*(r+1)-1)*w ≤ hi n-lo 0 := by
  have edge : ∑ i ∈ range n, r*w ≤ ∑ i ∈ range n, (lo (i+1)-hi i) := by
    apply Finset.sum_le_sum
    intro i h
    exact (mul_le_mul_of_nonneg_left hu hr).trans
      (gap r u v (hi i) (lo (i+1)) (pairs i (mem_range.mp h)))
  have middle : ∑ i ∈ range (n-1), w ≤
      ∑ i ∈ range (n-1), (hi (i+1)-lo (i+1)) := by
    apply Finset.sum_le_sum
    intro i h
    have t := mem_range.mp h
    exact inside (i+1) (by omega) (by omega)
  have j : ∑ i ∈ range n, (hi i-lo i) =
      (∑ i ∈ range (n-1), (hi (i+1)-lo (i+1))) + (hi 0-lo 0) := by
    simpa only [Nat.sub_add_cancel pos] using
      (sum_range_succ' (fun i => hi i-lo i) (n-1))
  simp only [sum_const, card_range, nsmul_eq_mul, Nat.cast_sub pos, Nat.cast_one] at middle edge
  rw [interval_sum, sum_range_succ, j]
  linarith

theorem attain_passivity (m h k p q : ℝ) (hm : 0 ≤ m)
    (order : h+1 ≤ k) (low : 0 ≤ p) (high : q ≤ m) :
    m*h-p ≤ m*k-q := by
  nlinarith

theorem next_copy (m : ℝ) :
    m*(m+1) - (m*(m+2)-(m+1)) = 1 := by ring

end PassiveClock
#print axioms PassiveClock.gap
#print axioms PassiveClock.interval_sum
#print axioms PassiveClock.bound
#print axioms PassiveClock.attain_passivity
#print axioms PassiveClock.next_copy
