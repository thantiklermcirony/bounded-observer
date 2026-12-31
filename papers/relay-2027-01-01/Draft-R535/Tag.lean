import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Module

open scoped RealInnerProductSpace
open Finset

namespace Inside535.Tag

variable {I L H : Type*} [Fintype I] [Fintype L] [SeminormedAddCommGroup H]

theorem sector (c r : I → ℝ) (y : I → H) (B : ℝ)
    (budget : (∑ i, c i ^ 2) ≤ B)
    (step : ∀ i, ‖y i‖ ≤ c i * r i) :
    ‖∑ i, y i‖ ^ 2 ≤ B * ∑ i, r i ^ 2 := by
  have e : ‖∑ i, y i‖ ≤ ∑ i, c i * r i :=
    (norm_sum_le _ _).trans (sum_le_sum (fun i _ => step i))
  exact ((sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans e)).mpr e).trans
    ((sum_mul_sq_le_sq_mul_sq univ c r).trans
      (mul_le_mul_of_nonneg_right budget (by positivity)))

theorem protectedReturn (c r : L → I → ℝ) (y : L → I → H) (B : ℝ)
    (mass : ∑ l, ∑ i, r l i ^ 2 = 1)
    (budget : ∀ l, (∑ i, c l i ^ 2) ≤ B)
    (step : ∀ l i, ‖y l i‖ ≤ c l i * r l i) :
    (∑ l, ‖∑ i, y l i‖ ^ 2) ≤ B := by
  refine (sum_le_sum (s := univ) (fun l _ =>
    sector (c l) (r l) (y l) B (budget l) (step l))).trans ?_
  rw [← mul_sum,mass,mul_one]

/-- Numerator of the change on a pair of equally good programmes.
The two accepted amplitudes have a common normalizer sqrt (1 + r^2). -/
def change (a b w r : ℝ) : ℝ :=
  a * (1+r*w)^2 + b * (1-r*w)^2 - (a+b)*(1+r^2)

theorem expand (a b w r : ℝ) :
    change a b w r = 2*(a-b)*w*r - (a+b)*(1-w^2)*r^2 := by
  unfold change
  ring

theorem profitable (a b w : ℝ) (gap : b < a) (low : 0 ≤ b) (overlap : 0 < w) :
    ∃ r : ℝ, 0 < change a b w r := by
  have h : 0 < a+b := by linarith
  let r := (a-b)*w/(a+b)
  have hr : 0 < r := div_pos (mul_pos (sub_pos.mpr gap) overlap) h
  have he : (a+b)*r = (a-b)*w := by
    unfold r
    field_simp
  refine ⟨r, ?_⟩
  rw [expand]
  have he' : 2*(a-b)*w*r = 2*(a+b)*r^2 := by
    calc
      _ = 2*((a-b)*w)*r := by ring
      _ = _ := by rw [← he]; ring
  rw [he']
  have hh : 0 < (a+b)*(1+w^2)*r^2 := by positivity
  linarith

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem distinctRecords (u v : E) (a b : ℝ) (gap : b < a) (low : 0 ≤ b)
    (sound : ∀ r : ℝ, change a b ‖inner ℂ u v‖ r ≤ 0) :
    inner ℂ u v = 0 := by
  by_contra h
  obtain ⟨r,p⟩ := profitable a b _ gap low (norm_pos_iff.mpr h)
  exact (not_lt_of_ge (sound r)) p

theorem minimum [FiniteDimensional ℂ E] (u : L → E) (unit : ∀ l, ‖u l‖ = 1)
    (sound : ∀ l k, l ≠ k → ∃ a b : ℝ, b < a ∧ 0 ≤ b ∧
      ∀ r : ℝ, change a b ‖inner ℂ (u l) (u k)‖ r ≤ 0) :
    Fintype.card L ≤ Module.finrank ℂ E := by
  have h : Orthonormal ℂ u := by
    refine ⟨unit, ?_⟩
    intro l k neq
    obtain ⟨a,b,h₁,h₂,h₃⟩ := sound l k neq
    exact distinctRecords _ _ a b h₁ h₂ h₃
  exact h.linearIndependent.fintype_card_le_finrank

theorem sequenceFloor [FiniteDimensional ℂ E] (n : ℕ)
    (u : (Fin n → Fin 12) → E) (unit : ∀ l, ‖u l‖ = 1)
    (sound : ∀ l k, l ≠ k → ∃ a b : ℝ, b < a ∧ 0 ≤ b ∧
      ∀ r : ℝ, change a b ‖inner ℂ (u l) (u k)‖ r ≤ 0) :
    12^n ≤ Module.finrank ℂ E := by
  simpa using minimum u unit sound

end Inside535.Tag

#print axioms Inside535.Tag.sector
#print axioms Inside535.Tag.protectedReturn
#print axioms Inside535.Tag.expand
#print axioms Inside535.Tag.profitable
#print axioms Inside535.Tag.distinctRecords
#print axioms Inside535.Tag.minimum
#print axioms Inside535.Tag.sequenceFloor
