import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R398. An averaged test for retention, and sequential projection inequalities.
The hypotheses separate the physical record law from the finite sum estimates. -/
noncomputable section
open scoped RealInnerProductSpace
open Finset
namespace Stay398

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem gramSum {ι : Type*} (s : Finset ι) (v : ι → E) :
    (∑ i ∈ s, ∑ j ∈ s, (inner ℝ (v i) (v j))) = ‖∑ i ∈ s, v i‖ ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, sum_inner]
  exact sum_congr rfl (fun i _ => (inner_sum ..).symm)

theorem differenceCount {ι : Type*} (s : Finset ι) (v : ι → E)
    (p : ι → ι → ℝ) (hp : ∀ i j, 2*p i j = 1 - (inner ℝ (v i) (v j))) :
    2 * (∑ i ∈ s, ∑ j ∈ s, p i j) = (s.card : ℝ)^2 - ‖∑ i ∈ s, v i‖ ^ 2 := by
  simp_rw [mul_sum, hp, sum_sub_distrib]
  rw [gramSum]
  simp [sq, nsmul_eq_mul]

theorem differenceBound {ι : Type*} (s : Finset ι) (v : ι → E)
    (p : ι → ι → ℝ) (hp : ∀ i j, 2*p i j = 1 - (inner ℝ (v i) (v j))) :
    2 * (∑ i ∈ s, ∑ j ∈ s, p i j) ≤ (s.card : ℝ)^2 := by
  rw [differenceCount s v p hp]
  exact sub_le_self _ (sq_nonneg _)

theorem measuredTwice (p : ℝ) : p*(1-p) ≤ 1/4 := by
  nlinarith [sq_nonneg (p-1/2)]

theorem unmeasuredTwice (p q : ℝ) (h : q ≤ 4*p*(1-p)) (hp : 3/4 < p) :
    q < 3/4 := by
  nlinarith [mul_pos (sub_pos.mpr hp) (sub_pos.mpr (show (1:ℝ)/4 < p by linarith))]

omit [InnerProductSpace ℝ E]

theorem telescoping (r w : ℕ → E)
    (h : ∀ j, ‖r j‖^2 = ‖w j‖^2 + ‖r (j+1)‖^2) (n : ℕ) :
    (∑ j ∈ range n, ‖w j‖^2) + ‖r n‖^2 = ‖r 0‖^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, add_assoc, ← h n, ih]

theorem projectedBound (r w : ℕ → E)
    (h : ∀ j, ‖r j‖^2 = ‖w j‖^2 + ‖r (j+1)‖^2) (n : ℕ) :
    (∑ j ∈ range n, ‖w j‖^2) ≤ ‖r 0‖^2 := by
  have eq := telescoping r w h n
  linarith [sq_nonneg ‖r n‖]

theorem projectionError (x : ℕ → E) (e : ℕ → ℝ)
    (h : ∀ j, ‖x j - x (j+1)‖ ≤ e j) (n : ℕ) :
    ‖x 0 - x n‖ ≤ ∑ j ∈ range n, e j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    rw [← sub_add_sub_cancel (x 0) (x n) (x (n+1))]
    exact le_trans (norm_add_le _ _) (add_le_add ih (h n))

end Stay398

#print axioms Stay398.gramSum
#print axioms Stay398.differenceCount
#print axioms Stay398.differenceBound
#print axioms Stay398.measuredTwice
#print axioms Stay398.unmeasuredTwice
#print axioms Stay398.telescoping
#print axioms Stay398.projectedBound
#print axioms Stay398.projectionError
