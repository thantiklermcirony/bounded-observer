import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Gate315

/- The last index n counts gaps. There are n+1 points. Only the upper
gap bounds are needed for the diameter argument. -/

theorem chain (x : ℕ → ℝ) (α : ℝ) (n : ℕ)
    (h : ∀ i < n, x (i+1) - x i ≤ 2*α) :
    x n - x 0 ≤ 2*(n : ℝ)*α := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hh := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have ht := h n (Nat.lt_succ_self n)
    rw [Nat.cast_succ]
    linarith

theorem diameter (x : ℕ → ℝ) (r α β : ℝ) (n : ℕ)
    (hl : x 0 ≤ -r+β) (hr : r-β ≤ x n)
    (h : ∀ i < n, x (i+1) - x i ≤ 2*α) :
    r ≤ β + (n : ℝ)*α := by
  linarith only [chain x α n h, hl, hr]

/-- Finite version. The first and last labels may coincide for n = 0. -/
theorem finite_diameter (n : ℕ) (x : Fin (n+1) → ℝ) (r α β : ℝ)
    (hl : x 0 ≤ -r+β) (hr : r-β ≤ x (Fin.last n))
    (h : ∀ i : Fin n, x i.succ - x i.castSucc ≤ 2*α) :
    r ≤ β + (n : ℝ)*α := by
  let y : ℕ → ℝ := fun i => if hi : i < n+1 then x ⟨i, hi⟩ else 0
  have hy (i : ℕ) (hi : i < n+1) : y i = x ⟨i, hi⟩ := dite_eq_left hi
  apply diameter y r α β n
  · rw [hy 0 (Nat.zero_lt_succ n)]
    exact hl
  · rw [hy n (Nat.lt_succ_self n)]
    exact hr
  · intro i hi
    rw [hy (i+1) (Nat.succ_lt_succ hi), hy i (Nat.lt_succ_of_lt hi)]
    exact h ⟨i, hi⟩

noncomputable def ratio : ℝ := 4864/3375
noncomputable def radius : ℝ := (Real.sqrt ratio - 1)/(Real.sqrt ratio + 1)

theorem radius_lower : 0.091113 < radius := by
  have hs : 1.2004936 < Real.sqrt ratio := by
    rw [Real.lt_sqrt (by norm_num)]
    norm_num [ratio]
  unfold radius
  rw [lt_div_iff₀ (by positivity)]
  linarith

theorem alpha_upper (α : ℝ) (h : α^2 ≤ 4*(1/10000000 : ℝ)*(1+1/10000000)) :
    α < 0.00063246 := by
  nlinarith

/-- With the specified outward rounding, 144 gaps are insufficient. -/
theorem minimum_gaps (n : ℕ) (r α β : ℝ)
    (h : r ≤ β + (n : ℝ)*α) (hr : 0.091113 < r)
    (ha : α < 0.00063246) (hb : β < 0.0000003) : 145 ≤ n := by
  by_contra hn
  have hh : n ≤ 144 := Nat.le_of_lt_succ (lt_of_not_ge hn)
  have hc : (n : ℝ) ≤ 144 := by exact_mod_cast hh
  have ht := mul_le_mul_of_nonneg_left ha.le (Nat.cast_nonneg (α := ℝ) n)
  linarith

/-- The point count includes both ends of the chain. -/
theorem minimum_points (n : ℕ) (x : Fin (n+1) → ℝ) (α β : ℝ)
    (hl : x 0 ≤ -radius+β) (hr : radius-β ≤ x (Fin.last n))
    (h : ∀ i : Fin n, x i.succ - x i.castSucc ≤ 2*α)
    (ha : α < 0.00063246) (hb : β < 0.0000003) : 146 ≤ n+1 :=
  Nat.succ_le_succ (minimum_gaps n radius α β
    (finite_diameter n x radius α β hl hr h) radius_lower ha hb)

/-- A six-term lower estimate of the exponential certifies the log bound. -/
theorem log_upper : Real.log ratio < 0.36547 := by
  rw [Real.log_lt_iff_lt_exp (by norm_num [ratio])]
  refine lt_of_lt_of_le ?_ (Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 0.36547) 6)
  norm_num [ratio, Finset.sum_range_succ, Nat.factorial]

theorem step_error (v : ℝ) (hv : 0 ≤ v) (hu : v < 0.36547) :
    (v/145)^2/64 < 1/10000000 := by
  nlinarith

theorem sufficient_spacing :
    (Real.log ratio/145)^2/64 < 1/10000000 :=
  step_error _ (Real.log_nonneg (by norm_num [ratio])) log_upper

theorem path_ceiling (u : ℝ) :
    2*u*(1-2*u) ≤ 1/4 ∧ (2*u*(1-2*u) = 1/4 ↔ u = 1/4) := by
  have h : 1/4 - 2*u*(1-2*u) = (2*u-1/2)^2 := by linarith
  refine ⟨by linarith [sq_nonneg (2*u-1/2)], ?_⟩
  rw [eq_comm, ← sub_eq_zero, h, sq_eq_zero_iff]
  constructor <;> intro e <;> linarith

#print axioms chain
#print axioms diameter
#print axioms finite_diameter
#print axioms radius_lower
#print axioms alpha_upper
#print axioms minimum_gaps
#print axioms minimum_points
#print axioms log_upper
#print axioms step_error
#print axioms sufficient_spacing
#print axioms path_ceiling

end Gate315
