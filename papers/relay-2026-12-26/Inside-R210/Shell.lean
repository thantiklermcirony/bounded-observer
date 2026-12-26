import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Shell210
noncomputable section

variable {a b c E m A u d v r₁ r₂ : ℝ}

theorem rest_positive (h : 1 = a * E^2) : 0 < a := by
  by_contra! hn
  have h0 := mul_nonpos_of_nonpos_of_nonneg hn (sq_nonneg E)
  linarith

-- A sparse unbounded sequence of radii already tests the leading coefficient.
theorem radial_coefficient
    (h : ∀ R : ℝ, 0 ≤ R → ∃ r : ℝ, R ≤ r ∧ 0 ≤ m^2 + r^2 * A) :
    0 ≤ A := by
  by_contra! hn
  have hpos : 0 < -A := neg_pos.mpr hn
  obtain ⟨r, hr, he⟩ := h (Real.sqrt (m^2 / (-A) + 1)) (Real.sqrt_nonneg _)
  have hs := (Real.sqrt_le_iff.mp hr).2
  have lt : m^2 / (-A) < r^2 := by linarith
  have hm := (div_lt_iff₀ hpos).mp lt
  linarith

theorem real_ray
    (h : ∀ R : ℝ, 0 ≤ R → ∃ r : ℝ, R ≤ r ∧ ∃ y : ℝ, y^2 = m^2 + r^2 * A) :
    0 ≤ A := by
  apply radial_coefficient (m := m)
  intro R hR
  obtain ⟨r, hr, y, hy⟩ := h R hR
  exact ⟨r, hr, hy ▸ sq_nonneg y⟩

-- Taking both signs forces the sum d + |u|. At a positive radius this
-- combined bound also guarantees positivity of the square-root argument.
theorem both_sheets (hd : 0 < d)
    (plus : ∀ r : ℝ, 0 ≤ r → r*d ≤ Real.sqrt (m^2 + r^2*A) + r*u)
    (minus : ∀ r : ℝ, 0 ≤ r → r*d ≤ Real.sqrt (m^2 + r^2*A) - r*u) :
    (d + |u|)^2 ≤ A ∧ u^2 < A := by
  have hs : 0 ≤ A - (d + |u|)^2 := by
    apply radial_coefficient (m := m)
    intro R hR
    let r := R+1
    have hr : 0 < r := by unfold r; linarith
    refine ⟨r, by unfold r; linarith, ?_⟩
    have h : r*(d + |u|) ≤ Real.sqrt (m^2 + r^2*A) := by
      rcases le_total 0 u with hu | hu
      · rw [abs_of_nonneg hu]
        linarith only [minus r hr.le]
      · rw [abs_of_nonpos hu]
        linarith only [plus r hr.le]
    have hp : 0 < r*(d + |u|) := by positivity
    have hx := Real.sqrt_pos.mp (hp.trans_le h)
    have hsq := pow_le_pow_left₀ hp.le h 2
    rw [Real.sq_sqrt hx.le, mul_pow] at hsq
    linarith only [hsq]
  have hi : u^2 < (d + |u|)^2 :=
    by nlinarith [sq_abs u, mul_nonneg hd.le (abs_nonneg u)]
  exact ⟨sub_nonneg.mp hs, hi.trans_le (sub_nonneg.mp hs)⟩

-- Subtracting a times the monic polynomial leaves an affine polynomial
-- with two distinct zeros, so its slope and intercept both vanish.
theorem two_roots (hne : r₁ ≠ r₂)
    (h₁ : r₁^2 - 2*u*r₁ - v = 0) (h₂ : r₂^2 - 2*u*r₂ - v = 0)
    (g₁ : a*r₁^2 + b*r₁ + c = 0) (g₂ : a*r₂^2 + b*r₂ + c = 0) :
    b = -2*a*u ∧ c = -a*v := by
  have hz : (r₁ - r₂) * (b + 2*a*u) = 0 := by
    linear_combination g₁ - g₂ - a*h₁ + a*h₂
  have hb := (mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr hne)
  constructor
  · linarith only [hb]
  · linear_combination g₁ - a*h₁ - r₁*hb

end
end Shell210

#print axioms Shell210.rest_positive
#print axioms Shell210.radial_coefficient
#print axioms Shell210.real_ray
#print axioms Shell210.both_sheets
#print axioms Shell210.two_roots
