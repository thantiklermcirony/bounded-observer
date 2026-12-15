import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Verdict

/-!
# Extension test: winner-takes-all as the edge of a lawful family

In December 2026 four public cell screens were scored against several composition laws. Pairs of
perturbations did not add in the log-odds chart, and in one drug screen the pair behaved like the
larger single effect alone: winner-takes-all.

Capstone v2.1, Proposition 1, already has a place for this. Maximum-like laws are Case II: lawful,
associative, but not strictly monotone, so they erase distinctions and have no rapidity.

This file makes that precise and adds one thing. The maximum is the limit of a one-parameter
family of laws that *are* conjugate to addition, the soft maximum with sharpness `β`.

Main results:

* `smax_assoc`, `exp_smax`: the soft maximum is associative and is addition in the chart
  `exp (β x)`.
* `max_le_smax`, `smax_le_max_add`: `max x y ≤ smax β x y ≤ max x y + log 2 / β`. As `β` grows the
  soft maximum closes on the maximum.
* `max_not_cancellative`: the maximum itself is not cancellative. It is outside conditions C1 to C4.
* `smax_ruler`, `smax_not_lawful`: verdict for the soft maximum. It has a ruler but no neutral
  state, so it is one-sided accumulation, not the regular law of capstone Theorem 1.
* `max_no_ruler`, `max_not_lawful`: verdict for the maximum. No coordinate turns it into addition.

The mathematics here is proved. That any cell screen sits on this family is an open bet, not a
result.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- The soft maximum with sharpness `β`. -/
def smax (β x y : ℝ) : ℝ := log (exp (β * x) + exp (β * y)) / β

theorem mul_smax {β : ℝ} (hβ : β ≠ 0) (x y : ℝ) :
    β * smax β x y = log (exp (β * x) + exp (β * y)) := by
  unfold smax
  alg

/-- The soft maximum is addition in the chart `exp (β x)`. -/
theorem exp_smax {β : ℝ} (hβ : β ≠ 0) (x y : ℝ) :
    exp (β * smax β x y) = exp (β * x) + exp (β * y) := by
  have hpos : 0 < exp (β * x) + exp (β * y) := by positivity
  rw [mul_smax hβ, exp_log hpos]

/-- Grouping does not matter for the soft maximum. -/
theorem smax_assoc {β : ℝ} (hβ : β ≠ 0) (x y z : ℝ) :
    smax β (smax β x y) z = smax β x (smax β y z) := by
  have h1 := exp_smax hβ x y
  have h2 := exp_smax hβ y z
  show log (exp (β * smax β x y) + exp (β * z)) / β =
    log (exp (β * x) + exp (β * smax β y z)) / β
  rw [h1, h2, add_assoc]

theorem le_smax_left {β : ℝ} (hβ : 0 < β) (x y : ℝ) : x ≤ smax β x y := by
  have hx : 0 < exp (β * x) := exp_pos _
  have hy : 0 < exp (β * y) := exp_pos _
  have hlog : log (exp (β * x)) ≤ log (exp (β * x) + exp (β * y)) :=
    log_le_log hx (by linarith)
  rw [log_exp] at hlog
  have hm : β * x ≤ β * smax β x y := by
    rw [mul_smax hβ.ne']
    exact hlog
  exact le_of_mul_le_mul_left hm hβ

theorem le_smax_right {β : ℝ} (hβ : 0 < β) (x y : ℝ) : y ≤ smax β x y := by
  have hx : 0 < exp (β * x) := exp_pos _
  have hy : 0 < exp (β * y) := exp_pos _
  have hlog : log (exp (β * y)) ≤ log (exp (β * x) + exp (β * y)) :=
    log_le_log hy (by linarith)
  rw [log_exp] at hlog
  have hm : β * y ≤ β * smax β x y := by
    rw [mul_smax hβ.ne']
    exact hlog
  exact le_of_mul_le_mul_left hm hβ

/-- The soft maximum is never below the maximum. -/
theorem max_le_smax {β : ℝ} (hβ : 0 < β) (x y : ℝ) : max x y ≤ smax β x y :=
  max_le (le_smax_left hβ x y) (le_smax_right hβ x y)

/-- The soft maximum exceeds the maximum by at most `log 2 / β`. -/
theorem smax_le_max_add {β : ℝ} (hβ : 0 < β) (x y : ℝ) :
    smax β x y ≤ max x y + log 2 / β := by
  have hx : exp (β * x) ≤ exp (β * max x y) :=
    exp_le_exp.mpr (mul_le_mul_of_nonneg_left (le_max_left x y) hβ.le)
  have hy : exp (β * y) ≤ exp (β * max x y) :=
    exp_le_exp.mpr (mul_le_mul_of_nonneg_left (le_max_right x y) hβ.le)
  have hsum : exp (β * x) + exp (β * y) ≤ 2 * exp (β * max x y) := by linarith
  have hpos : 0 < exp (β * x) + exp (β * y) := by positivity
  have hlog : log (exp (β * x) + exp (β * y)) ≤ log (2 * exp (β * max x y)) :=
    log_le_log hpos hsum
  have n2 : (2 : ℝ) ≠ 0 := by norm_num
  rw [log_mul n2 (exp_pos _).ne', log_exp] at hlog
  have hb : β ≠ 0 := hβ.ne'
  have e : β * (max x y + log 2 / β) = log 2 + β * max x y := by
    alg
  have hm : β * smax β x y ≤ β * (max x y + log 2 / β) := by
    rw [mul_smax hb, e]
    exact hlog
  exact le_of_mul_le_mul_left hm hβ

/-- The maximum is not cancellative: `max 1 0 = max 1 (-1)` although `0 ≠ -1`. A law of this kind
erases a distinction and has no rapidity. It is Case II of capstone Proposition 1. -/
theorem max_not_cancellative : ∃ a b c : ℝ, max a b = max a c ∧ b ≠ c := by
  refine ⟨1, 0, -1, ?_, by norm_num⟩
  rw [max_eq_left (by norm_num : (0 : ℝ) ≤ 1), max_eq_left (by norm_num : (-1 : ℝ) ≤ 1)]

/-- Combining through the soft maximum always moves the state up. -/
theorem lt_smax_left {β : ℝ} (hβ : 0 < β) (x y : ℝ) : x < smax β x y := by
  have hx : 0 < exp (β * x) := exp_pos _
  have hy : 0 < exp (β * y) := exp_pos _
  have hlog : log (exp (β * x)) < log (exp (β * x) + exp (β * y)) :=
    log_lt_log hx (by linarith)
  rw [log_exp] at hlog
  have hm : β * x < β * smax β x y := by
    rw [mul_smax hβ.ne']
    exact hlog
  exact lt_of_mul_lt_mul_left hm hβ.le

/-! ### Verdicts -/

/-- Verdict for the soft maximum, part 1: it has a ruler. In the coordinate `exp (β x)` it is
addition, so order and grouping cannot matter and no distinction is erased. -/
theorem smax_ruler {β : ℝ} (hβ : 0 < β) :
    Ruler Set.univ (smax β) (fun x => exp (β * x)) where
  closed := fun _ _ _ _ => Set.mem_univ _
  additive := by
    intro a _ b _
    exact exp_smax hβ.ne' a b
  strictMono := by
    intro a _ b _ hab
    exact exp_lt_exp.mpr (mul_lt_mul_of_pos_left hab hβ)

/-- Verdict for the soft maximum, part 2: it is not lawful in the sense of capstone Theorem 1.
It has no neutral state, because every combination moves the state up. It is one-sided
accumulation. -/
theorem smax_not_lawful {β : ℝ} (hβ : 0 < β) : ¬ Lawful Set.univ (smax β) := by
  apply not_lawful_of_no_neutral
  intro e _
  exact ⟨0, Set.mem_univ _, (lt_smax_left hβ 0 e).ne'⟩

/-- Verdict for the maximum, winner-takes-all: no ruler. No coordinate of any kind turns it into
addition, because it erases a distinction. -/
theorem max_no_ruler : ¬ HasRuler Set.univ (fun a b : ℝ => max a b) := by
  apply no_ruler_of_not_cancel (a := 1) (b := 0) (c := -1) (Set.mem_univ _) (Set.mem_univ _)
    (Set.mem_univ _)
  · show max (1 : ℝ) 0 = max 1 (-1)
    rw [max_eq_left (by norm_num : (0 : ℝ) ≤ 1), max_eq_left (by norm_num : (-1 : ℝ) ≤ 1)]
  · norm_num

/-- So the maximum is not lawful either. -/
theorem max_not_lawful : ¬ Lawful Set.univ (fun a b : ℝ => max a b) :=
  not_lawful_of_no_ruler max_no_ruler

end BoundedObserver
