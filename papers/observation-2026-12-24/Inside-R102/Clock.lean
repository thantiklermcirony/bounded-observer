import Mathlib

namespace BO102
open Finset
open scoped InnerProductSpace
noncomputable section

variable {E K : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [Fintype K]

def defect (x : ℕ → K → E) (U : E → E) (w : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, w j * ∑ a : K, ‖U (x j a) - x (j+1) a‖ ^ 2

def score (x : ℕ → K → E) (U : E → E) (w : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, w j * ∑ a : K, RCLike.re ⟪U (x j a), x (j+1) a⟫_ℂ

theorem deficit (x : ℕ → K → E) (U : E → E) (w : ℕ → ℝ) (n : ℕ)
    (unit : ∀ j ≤ n, ∑ a : K, ‖x j a‖ ^ 2 = 1) (norms : ∀ v, ‖U v‖ = ‖v‖) :
    defect x U w n = 2 * ((∑ j ∈ range n, w j) - score x U w n) := by
  unfold defect score
  rw [← sum_sub_distrib, mul_sum]
  apply sum_congr rfl
  intro j hj
  have lj := mem_range.mp hj
  simp_rw [@norm_sub_sq ℂ E _ _, norms]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, unit j (by omega), unit (j+1) (by omega)]
  ring

omit [InnerProductSpace ℂ E] in
theorem zero_step (x : ℕ → K → E) (U : E → E) (w : ℕ → ℝ) (n : ℕ)
    (hw : ∀ j < n, 0 < w j) (h : defect x U w n = 0) :
    ∀ j < n, ∀ a : K, U (x j a) = x (j+1) a := by
  intro j hj a
  unfold defect at h
  have z := (sum_eq_zero_iff_of_nonneg (fun i hi =>
    mul_nonneg (hw i (mem_range.mp hi)).le
      (sum_nonneg (fun k _ => sq_nonneg ‖U (x i k) - x (i+1) k‖)))).mp h j (mem_range.mpr hj)
  have zz := (mul_eq_zero.mp z).resolve_left (hw j hj).ne'
  have q := (sum_eq_zero_iff_of_nonneg (fun k _ =>
    sq_nonneg ‖U (x j k) - x (j+1) k‖)).mp zz a (mem_univ a)
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp q))

omit [Fintype K] in
theorem diagonal (x : ℕ → K → E) (U : E → E) (n : ℕ)
    (iso : ∀ u v, ⟪U u, U v⟫_ℂ = ⟪u,v⟫_ℂ)
    (step : ∀ j < n, ∀ a, U (x j a) = x (j+1) a)
    (i j : ℕ) (hi : i ≤ n) (hj : j ≤ n) (a b : K) :
    ⟪x i a, x j b⟫_ℂ = ⟪x (i-j) a, x (j-i) b⟫_ℂ := by
  induction i generalizing j with
  | zero => simp
  | succ i ih =>
    cases j with
    | zero => simp
    | succ j =>
      rw [← step i (by omega) a, ← step j (by omega) b, iso, ih j (by omega) (by omega)]
      simp

theorem clock_test (x : ℕ → K → E) (U P : E → E) (w : ℕ → ℝ) (n : ℕ)
    (hw : ∀ j < n, 0 < w j)
    (iso : ∀ u v, ⟪U u, U v⟫_ℂ = ⟪u,v⟫_ℂ)
    (unit : ∀ j ≤ n, ∑ k : K, ‖x j k‖ ^ 2 = 1) (norms : ∀ v, ‖U v‖ = ‖v‖)
    (timing : score x U w n = ∑ j ∈ range n, w j)
    (symm : ∀ u v, ⟪P u,v⟫_ℂ = ⟪u,P v⟫_ℂ)
    (accept : ∀ a, P (x 0 a) = x 0 a)
    (reject : ∀ j, 0 < j → j ≤ n → ∀ b, P (x j b) = 0)
    (i j : ℕ) (hi : i ≤ n) (hj : j ≤ n) (a b : K) :
    ⟪x i a,x j b⟫_ℂ = if i = j then ⟪x 0 a,x 0 b⟫_ℂ else 0 := by
  have h : defect x U w n = 0 := by rw [deficit x U w n unit norms, timing, sub_self, mul_zero]
  rw [diagonal x U n iso (zero_step x U w n hw h) i j hi hj a b]
  split
  next eq => simp [eq]
  next ne =>
    rcases lt_or_gt_of_ne ne with less | more
    · rw [Nat.sub_eq_zero_of_le less.le, ← accept a, symm, reject (j-i) (by omega) (by omega) b,
        inner_zero_right]
    · rw [Nat.sub_eq_zero_of_le more.le, ← accept b, ← symm, reject (i-j) (by omega) (by omega) a,
        inner_zero_left]

theorem binary_limit (a b c d e : ℝ)
    (u : a^2+b^2=1) (v : c^2+d^2=1)
    (hi : e ≤ 1/2)
    (yes : 1-e ≤ a^2) (no : c^2 ≤ e) :
    (a*c+b*d)^2 ≤ 4*e*(1-e) := by
  have t : (a*d+b*c)^2 + (a*c-b*d)^2 = 1 := by
    calc
      _ = (a^2+b^2)*(c^2+d^2) := by ring
      _ = _ := by rw [u,v,one_mul]
  have r : (a*c+b*d)^2 + (a*d-b*c)^2 = 1 := by
    calc
      _ = (a^2+b^2)*(c^2+d^2) := by ring
      _ = _ := by rw [u,v,one_mul]
  have f : (a*d-b*c)*(a*d+b*c) = a^2-c^2 := by
    calc
      _ = a^2*(c^2+d^2)-c^2*(a^2+b^2) := by ring
      _ = _ := by rw [u,v,mul_one,mul_one]
  have z : (a^2-c^2)^2 ≤ (a*d-b*c)^2 := by
    rw [← f, mul_pow]
    exact mul_le_of_le_one_right (sq_nonneg _) (by nlinarith [sq_nonneg (a*c-b*d)])
  have ll : (1-2*e)^2 ≤ (a^2-c^2)^2 := by
    exact pow_le_pow_left₀ (by linarith) (by linarith) 2
  nlinarith

theorem first_edge (w : ℕ → ℝ) (h : ℕ → ℝ) (n : ℕ)
    (hw : ∀ j ≤ n, 0 ≤ w j)
    (unit : ∀ j ≤ n, h j ≤ 1) :
    (∑ j ∈ range (n+1), w j * h j) ≤
      (∑ j ∈ range (n+1), w j) - w 0 * (1-h 0) := by
  rw [sum_range_succ',sum_range_succ']
  have t : (∑ j ∈ range n, w (j+1) * h (j+1)) ≤ ∑ j ∈ range n, w (j+1) := by
    apply sum_le_sum
    intro j hj
    have l := mem_range.mp hj
    exact mul_le_of_le_one_right (hw _ (by omega)) (unit _ (by omega))
  linarith

#print axioms binary_limit
#print axioms first_edge
#print axioms deficit
#print axioms zero_step
#print axioms diagonal
#print axioms clock_test
end
end BO102
