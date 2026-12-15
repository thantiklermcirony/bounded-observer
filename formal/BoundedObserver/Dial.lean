import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein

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

end BoundedObserver
