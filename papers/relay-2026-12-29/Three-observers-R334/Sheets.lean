import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Linarith

/-!
R334. Counting vertices by incidence and supplied area comparisons.

S is a finite vertex set and F is a finite set of faces. Incidence means
membership of a vertex in a face. All geometric facts about packing,
coverage and area are hypotheses. No embedding is constructed here.
-/

namespace Sheets334
open Finset

variable {V W : Type*} (S : Finset V) (F : Finset W)
  (incident : V → W → Prop) [∀ v f, Decidable (incident v f)]

/-- Count the same incidence pairs in the two possible orders. -/
theorem doubleCount :
    ∑ v ∈ S, (F.filter (incident v)).card =
      ∑ f ∈ F, (S.filter (fun v => incident v f)).card := by
  simp only [Finset.card_filter]
  rw [Finset.sum_comm]

/-- At least three distinct faces per vertex and at most three selected
vertices per face. Faces may contain vertices outside S. -/
theorem vertices
    (hv : ∀ v ∈ S, 3 ≤ (F.filter (incident v)).card)
    (hf : ∀ f ∈ F, (S.filter (fun v => incident v f)).card ≤ 3) :
    S.card ≤ F.card := by
  have h : S.card * 3 ≤ F.card * 3 := by
    calc
      _ = ∑ _v ∈ S, (3 : ℕ) := by simp
      _ ≤ ∑ v ∈ S, (F.filter (incident v)).card := sum_le_sum hv
      _ = ∑ f ∈ F, (S.filter (fun v => incident v f)).card := doubleCount S F incident
      _ ≤ ∑ _f ∈ F, (3 : ℕ) := sum_le_sum hf
      _ = _ := by simp
  omega

/-- A lower bound per face and an upper bound on their total area give
the quadratic upper estimate for the selected vertex count. -/
theorem areaUpper
    (hv : ∀ v ∈ S, 3 ≤ (F.filter (incident v)).card)
    (hf : ∀ f ∈ F, (S.filter (fun v => incident v f)).card ≤ 3)
    (area : W → ℝ) {a C r : ℝ} (ha : 0 < a)
    (least : ∀ f ∈ F, a ≤ area f)
    (budget : ∑ f ∈ F, area f ≤ C*(r+1)^2) :
    (S.card : ℝ) ≤ C*(r+1)^2/a := by
  have h : (S.card : ℝ) ≤ F.card := by exact_mod_cast vertices S F incident hv hf
  apply (le_div_iff₀ ha).mpr
  calc
    _ ≤ (F.card : ℝ)*a := mul_le_mul_of_nonneg_right h ha.le
    _ = ∑ _f ∈ F, a := by simp
    _ ≤ ∑ f ∈ F, area f := sum_le_sum least
    _ ≤ _ := budget

/-- Rearrange the supplied disk area inequality. -/
theorem areaLower {R L : ℝ} (hL : 0 < L)
    (cover : Real.pi*R^2 ≤ (S.card : ℝ)*Real.pi*L^2) :
    (R/L)^2 ≤ (S.card : ℝ) := by
  rw [div_pow, div_le_iff₀ (pow_pos hL 2)]
  apply le_of_mul_le_mul_left _ Real.pi_pos
  linarith

#print axioms doubleCount
#print axioms vertices
#print axioms areaUpper
#print axioms areaLower

end Sheets334
