import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Room
noncomputable section

theorem vacuum {e x y l u m : ℝ} (narrow : u-l < m)
    (hx : x ≤ u) (hy : l ≤ y) (cost : e = x-y) (gap : e = 0 ∨ m ≤ e) :
    e = 0 := by
  rcases gap with h|h
  · exact h
  · linarith

theorem counter {x : ℝ} (hx : 0 ≤ x) :
    0 ≤ 2*x/(1+x^2) ∧ 2*x/(1+x^2) ≤ 1 ∧ 2*x/(1+x^2) ≤ 2*x := by
  have h : 0 < 1+x^2 := by positivity
  refine ⟨by positivity, (div_le_iff₀ h).mpr ?_, (div_le_iff₀ h).mpr ?_⟩
  · nlinarith [sq_nonneg (x-1)]
  · nlinarith [mul_nonneg hx (sq_nonneg x)]

theorem deficit (x : ℝ) :
    1-2*x/(1+x^2) = (x-1)^2/(1+x^2) := by
  have : 1+x^2 ≠ 0 := by positivity
  field_simp
  ring

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem select (A B : E →ₗ[ℂ] E) (o w : E) (h : inner ℂ o o = 1)
    (adj : ∀ u v, inner ℂ u (B v) = inner ℂ (A u) v)
    (band : ∃ c : ℂ, B w = c • o) :
    B w = inner ℂ (A o) w • o := by
  obtain ⟨c,hc⟩ := band
  rw [← adj, hc, inner_smul_right, h, mul_one]

theorem reject (A B : E →ₗ[ℂ] E) (o w : E) (h : inner ℂ o o = 1)
    (adj : ∀ u v, inner ℂ u (B v) = inner ℂ (A u) v)
    (band : ∃ c : ℂ, B w = c • o) (orth : inner ℂ (A o) w = 0) :
    B w = 0 := by
  rw [select A B o w h adj band,orth,zero_smul]

def raise (A B : E →ₗ[ℂ] E) (v : E) := A (v - A (B v))
def lower (A B : E →ₗ[ℂ] E) (v : E) := B v - A (B (B v))

theorem twoState (A B : E →ₗ[ℂ] E) (o w : E) (a : A o = w)
    (b : B w = o) (c : B o = 0) :
    raise A B o = w ∧ lower A B o = 0 ∧ raise A B w = 0 ∧ lower A B w = o := by
  simp [raise,lower,b,c,a]

end
end Room

#print axioms Room.vacuum
#print axioms Room.counter
#print axioms Room.deficit
#print axioms Room.select
#print axioms Room.reject
#print axioms Room.twoState
