import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein
import BoundedObserver.Verdict

/-!
# The one-horizon dial on [0, 1)

Capstone v2.1, Theorem 8. A projective law that rests at 0 and has its one horizon at 1 is
`(a + b - (1 + α) a b) / (1 - α a b)` for some `α ≤ 1`. Bliss independence is `α = 0`, Loewe
additivity is `α = 1`, and `α = -1` is the Einstein formula restricted to [0, 1).

This file proves the algebra of the family. It does not prove that the family is exhaustive
(that part of Theorem 8 rests on the projective classification) and it says nothing about which
point of the dial a given pair of drugs occupies.

Main results:

* `dial_nonneg`, `dial_lt_one`: the law keeps [0, 1).
* `dial_ratio`: `(1 - α e) / (1 - e)` is multiplicative, so its logarithm is additive.
* `dial_bliss`, `bliss_survival_mul`: at `α = 0`, the surviving fractions multiply.
* `loewe_odds_add`: at `α = 1`, odds add.
* `dial_neg_one`: at `α = -1`, the formula is Einstein composition.
* `dcombine_mem`: no finite sequence of effects below 1 combines to 1.
* `dial_ruler`, `dialRap_onto`, `dial_not_lawful`: the verdict for `α < 1`. The dial has a ruler,
  the logarithm of `(1 - α e) / (1 - e)`, which runs from 0 at no effect to infinity at the
  horizon. It is not a chart, because the state of no effect is a floor that is occupied. This is
  the monoid case, capstone Theorem 2.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- The one-horizon family of capstone Theorem 8. -/
def dial (α a b : ℝ) : ℝ := (a + b - (1 + α) * a * b) / (1 - α * a * b)

theorem dial_den_pos {α a b : ℝ} (hα : α ≤ 1) (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b)
    (hb1 : b < 1) : 0 < 1 - α * a * b := by
  have hab0 : 0 ≤ a * b := mul_nonneg ha0 hb0
  have hab1 : a * b < 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr ha1.le) hb0]
  nlinarith [mul_nonneg (sub_nonneg.mpr hα) hab0]

theorem one_sub_dial {α a b : ℝ} (h : 1 - α * a * b ≠ 0) :
    1 - dial α a b = (1 - a) * (1 - b) / (1 - α * a * b) := by
  unfold dial
  rw [eq_div_iff h, sub_mul, div_mul_cancel₀ _ h]
  ring

theorem one_sub_alpha_dial {α a b : ℝ} (h : 1 - α * a * b ≠ 0) :
    1 - α * dial α a b = (1 - α * a) * (1 - α * b) / (1 - α * a * b) := by
  unfold dial
  alg

/-- The horizon at 1 is not reached by combining two effects. -/
theorem dial_lt_one {α a b : ℝ} (hα : α ≤ 1) (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b)
    (hb1 : b < 1) : dial α a b < 1 := by
  have h := dial_den_pos hα ha0 ha1 hb0 hb1
  have e := one_sub_dial h.ne'
  have hpos : 0 < (1 - a) * (1 - b) / (1 - α * a * b) :=
    div_pos (mul_pos (sub_pos.mpr ha1) (sub_pos.mpr hb1)) h
  linarith

theorem dial_nonneg {α a b : ℝ} (hα : α ≤ 1) (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b)
    (hb1 : b < 1) : 0 ≤ dial α a b := by
  have h := dial_den_pos hα ha0 ha1 hb0 hb1
  have hnum : 0 ≤ a + b - (1 + α) * a * b := by
    nlinarith [mul_nonneg ha0 (sub_nonneg.mpr hb1.le), mul_nonneg hb0 (sub_nonneg.mpr ha1.le),
      mul_nonneg (sub_nonneg.mpr hα) (mul_nonneg ha0 hb0)]
  unfold dial
  exact div_nonneg hnum h.le

/-- The additive coordinate of the dial: the ratio `(1 - α e) / (1 - e)` is multiplicative. -/
theorem dial_ratio {α a b : ℝ} (hα : α ≤ 1) (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b)
    (hb1 : b < 1) :
    (1 - α * dial α a b) / (1 - dial α a b) =
      (1 - α * a) / (1 - a) * ((1 - α * b) / (1 - b)) := by
  have hd : 1 - α * a * b ≠ 0 := (dial_den_pos hα ha0 ha1 hb0 hb1).ne'
  have a' : 1 - a ≠ 0 := (sub_pos.mpr ha1).ne'
  have b' : 1 - b ≠ 0 := (sub_pos.mpr hb1).ne'
  rw [one_sub_alpha_dial hd, one_sub_dial hd]
  alg

/-- `α = 0` is Bliss independence. -/
theorem dial_bliss (a b : ℝ) : dial 0 a b = a + b - a * b := by
  unfold dial
  alg

/-- At the Bliss point the surviving fractions multiply. -/
theorem bliss_survival_mul (a b : ℝ) : 1 - dial 0 a b = (1 - a) * (1 - b) := by
  rw [dial_bliss]
  ring

/-- `α = 1` is Loewe additivity for Hill slope 1: odds add. -/
theorem loewe_odds_add {a b : ℝ} (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b) (hb1 : b < 1) :
    dial 1 a b / (1 - dial 1 a b) = a / (1 - a) + b / (1 - b) := by
  have hd : 1 - 1 * a * b ≠ 0 := (dial_den_pos (le_refl 1) ha0 ha1 hb0 hb1).ne'
  have hd' : 1 - a * b ≠ 0 := by
    have e : 1 - 1 * a * b = 1 - a * b := by ring
    rw [← e]
    exact hd
  have a' : 1 - a ≠ 0 := (sub_pos.mpr ha1).ne'
  have b' : 1 - b ≠ 0 := (sub_pos.mpr hb1).ne'
  rw [one_sub_dial hd]
  unfold dial
  alg

/-- `α = -1` is the Einstein formula. -/
theorem dial_neg_one (a b : ℝ) : dial (-1) a b = eadd a b := by
  unfold dial eadd
  congr 1 <;> ring

/-- Combine a finite sequence of effects, starting from no effect. -/
def dcombine (α : ℝ) (l : List ℝ) : ℝ := l.foldr (dial α) 0

theorem dcombine_nil (α : ℝ) : dcombine α [] = 0 := rfl

theorem dcombine_cons (α a : ℝ) (t : List ℝ) :
    dcombine α (a :: t) = dial α a (dcombine α t) := rfl

/-- Capstone Theorem 2 for the dial: no finite sequence of effects, each below 1, combines to 1. -/
theorem dcombine_mem {α : ℝ} (hα : α ≤ 1) (l : List ℝ) (hl : ∀ a ∈ l, 0 ≤ a ∧ a < 1) :
    0 ≤ dcombine α l ∧ dcombine α l < 1 := by
  induction l with
  | nil =>
    rw [dcombine_nil]
    exact ⟨le_refl 0, by norm_num⟩
  | cons a t ih =>
    have ha := hl a (List.mem_cons.mpr (Or.inl rfl))
    have ht : ∀ w ∈ t, 0 ≤ w ∧ w < 1 := fun w hw => hl w (List.mem_cons.mpr (Or.inr hw))
    obtain ⟨h1, h2⟩ := ih ht
    rw [dcombine_cons]
    exact ⟨dial_nonneg hα ha.1 ha.2 h1 h2, dial_lt_one hα ha.1 ha.2 h1 h2⟩

/-! ### Verdict -/

/-- The dial's own coordinate: the logarithm of the ratio `(1 - α e) / (1 - e)`. -/
def dialRap (α e : ℝ) : ℝ := log ((1 - α * e) / (1 - e))

theorem dial_ratio_pos {α e : ℝ} (hα : α ≤ 1) (he0 : 0 ≤ e) (he1 : e < 1) :
    0 < (1 - α * e) / (1 - e) := by
  have h1 : 0 < 1 - e := sub_pos.mpr he1
  have h2 : 0 < 1 - α * e := by nlinarith [mul_nonneg (sub_nonneg.mpr hα) he0]
  exact div_pos h2 h1

/-- The dial is addition in its own coordinate. -/
theorem dialRap_dial {α a b : ℝ} (hα : α ≤ 1) (ha0 : 0 ≤ a) (ha1 : a < 1) (hb0 : 0 ≤ b)
    (hb1 : b < 1) : dialRap α (dial α a b) = dialRap α a + dialRap α b := by
  unfold dialRap
  rw [dial_ratio hα ha0 ha1 hb0 hb1,
    log_mul (dial_ratio_pos hα ha0 ha1).ne' (dial_ratio_pos hα hb0 hb1).ne']

/-- The dial's coordinate increases with the effect. -/
theorem dialRap_lt {α a b : ℝ} (hα : α < 1) (ha0 : 0 ≤ a) (hb1 : b < 1) (hab : a < b) :
    dialRap α a < dialRap α b := by
  have ha1 : a < 1 := lt_trans hab hb1
  have pa : 0 < 1 - a := sub_pos.mpr ha1
  have pb : 0 < 1 - b := sub_pos.mpr hb1
  unfold dialRap
  apply log_lt_log (dial_ratio_pos hα.le ha0 ha1)
  rw [div_lt_div_iff₀ pa pb]
  nlinarith [mul_pos (sub_pos.mpr hα) (sub_pos.mpr hab)]

/-- Capstone Theorem 2 for the dial: every nonnegative number is the coordinate of an effect
below 1. The horizon at 1 sits at infinity in the dial's own coordinate. -/
theorem dialRap_onto {α θ : ℝ} (hα : α < 1) (hθ : 0 ≤ θ) :
    ∃ e : ℝ, 0 ≤ e ∧ e < 1 ∧ dialRap α e = θ := by
  have ht : 1 ≤ exp θ := one_le_exp hθ
  have hden : 0 < exp θ - α := by linarith
  have hone : 1 - α ≠ 0 := (sub_pos.mpr hα).ne'
  have c : (exp θ - 1) / (exp θ - α) * (exp θ - α) = exp θ - 1 := div_mul_cancel₀ _ hden.ne'
  have h1 : 1 - (exp θ - 1) / (exp θ - α) = (1 - α) / (exp θ - α) := by
    rw [eq_div_iff hden.ne']
    linear_combination -c
  have h2 : 1 - α * ((exp θ - 1) / (exp θ - α)) = (1 - α) * exp θ / (exp θ - α) := by
    rw [eq_div_iff hden.ne']
    linear_combination (-α) * c
  refine ⟨(exp θ - 1) / (exp θ - α), div_nonneg (by linarith) hden.le, ?_, ?_⟩
  · rw [div_lt_one hden]
    linarith
  · unfold dialRap
    rw [h2, h1, div_div_div_cancel_right₀ hden.ne', mul_div_cancel_left₀ _ hone, log_exp]

/-- Verdict for the dial with `α < 1`, part 1: it has a ruler on [0, 1). -/
theorem dial_ruler {α : ℝ} (hα : α < 1) : Ruler (Set.Ico (0 : ℝ) 1) (dial α) (dialRap α) where
  closed := by
    intro a ha b hb
    exact ⟨dial_nonneg hα.le ha.1 ha.2 hb.1 hb.2, dial_lt_one hα.le ha.1 ha.2 hb.1 hb.2⟩
  additive := by
    intro a ha b hb
    exact dialRap_dial hα.le ha.1 ha.2 hb.1 hb.2
  strictMono := by
    intro a ha b hb hab
    exact dialRap_lt hα ha.1 hb.2 hab

/-- Verdict for the dial, part 2: on [0, 1) it is not lawful in the sense of capstone Theorem 1,
whatever the value of `α`. The state of no effect is a floor that is occupied, so the coordinate
cannot cover the whole line. -/
theorem dial_not_lawful (α : ℝ) : ¬ Lawful (Set.Ico (0 : ℝ) 1) (dial α) :=
  not_lawful_of_least (m := 0) ⟨le_refl 0, by norm_num⟩ (fun _ ha => ha.1)

end BoundedObserver
