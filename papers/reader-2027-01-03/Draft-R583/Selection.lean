import Mathlib

namespace Selection

/-- A positive weighted sum saturates a common ceiling only termwise. -/
theorem all_equal {ι : Type*} [Fintype ι] (s x : ι → ℝ) (b : ℝ)
    (hs : ∀ i, 0 < s i) (hx : ∀ i, x i ≤ b)
    (eq : ∑ i, s i * x i = ∑ i, s i * b) (i : ι) : x i = b := by
  by_contra ne
  have t : ∑ j, s j * x j < ∑ j, s j * b := by
    apply Finset.sum_lt_sum
    · exact fun j _ => mul_le_mul_of_nonneg_left (hx j) (hs j).le
    · exact ⟨i,Finset.mem_univ _,mul_lt_mul_of_pos_left (lt_of_le_of_ne (hx i) ne) (hs i)⟩
  exact (ne_of_lt t) eq

theorem local_budget {ι : Type*} [Fintype ι] (s x l : ι → ℝ)
    (hs : ∀ i, 0 < s i) (hx : ∀ i, l i ≤ x i) (i : ι) :
    x i - l i ≤ (∑ j, s j * (x j-l j)) / s i := by
  rw [le_div_iff₀ (hs i), mul_comm]
  exact Finset.single_le_sum (f := fun j => s j * (x j - l j))
    (fun j _ => mul_nonneg (hs j).le (sub_nonneg.mpr (hx j))) (Finset.mem_univ i)

theorem distinct_caps (r : ℝ) (hr : 0 < r) (hr' : r < 1) (n : ℕ) :
    (1 - r^n) / (1 - r^(n+1)) < (1 - r^(n+1)) / (1 - r^(n+2)) := by
  have q : 0 < 1 - r^(n+1) := sub_pos.mpr (pow_lt_one₀ hr.le hr' (by omega))
  have p : 0 < 1 - r^(n+2) := sub_pos.mpr (pow_lt_one₀ hr.le hr' (by omega))
  rw [div_lt_div_iff₀ q p]
  have b : 0 < r^n * (1-r)^2 := mul_pos (pow_pos hr n)
    (pow_pos (sub_pos.mpr hr') _)
  rw [pow_succ, pow_succ]
  nlinarith

theorem balanced (a s : ℝ) (hs : s ≤ 1) (ha : 0 ≤ a) (hb : a ≤ 1)
    (h : 4*a*(1-a)*s=1) : a = 1/2 ∧ s=1 := by
  have h1 := mul_le_mul_of_nonneg_left hs (show 0 ≤ 4*a*(1-a) by
    exact mul_nonneg (by positivity) (sub_nonneg.mpr hb))
  have eq : a = 1/2 := by nlinarith [sq_nonneg (2*a-1)]
  constructor
  · exact eq
  · rw [eq] at h
    linarith

theorem weighted_minimum {ι : Type*} [Fintype ι] (s x l : ι → ℝ)
    (hs : ∀ i, 0 < s i) (hx : ∀ i, l i ≤ x i)
    (eq : ∑ j, s j * x j = ∑ j, s j * l j) (i : ι) : x i = l i := by
  have t := local_budget s x l hs hx i
  simp only [mul_sub, Finset.sum_sub_distrib, eq, sub_self, zero_div] at t
  exact le_antisymm (sub_nonpos.mp t) (hx i)

end Selection
#print axioms Selection.all_equal
#print axioms Selection.local_budget
#print axioms Selection.distinct_caps
#print axioms Selection.balanced
#print axioms Selection.weighted_minimum
