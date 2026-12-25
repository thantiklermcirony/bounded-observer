import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RayRead
open Finset
noncomputable section

/-- A reciprocal mean is the optimal constant in a weighted squared error. -/
theorem harmonic {ι : Type} (s : Finset ι) (w d : ι → ℝ) (h a : ℝ)
    (unit : ∑ i ∈ s, w i = 1)
    (inv : h * (∑ i ∈ s, w i / d i) = 1)
    (nz : ∀ i ∈ s, d i ≠ 0) :
    ∑ i ∈ s, w i * (d i - a)^2 / d i =
    (∑ i ∈ s, w i * d i) - h + (a-h)^2 * (∑ i ∈ s, w i / d i) := by
  have eq : (∑ i ∈ s, w i * (d i - a)^2 / d i) =
      ∑ i ∈ s, (w i * d i - 2*a*w i + a^2*(w i / d i)) := by
    apply sum_congr rfl
    intro i hi
    have e := nz i hi
    field_simp
    ring
  rw [eq, sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, unit]
  linear_combination (2*a-h) * inv

/-- A bias of at most c times the variance keeps the estimated radius at most one. -/
theorem inside (c m a : ℝ) (hc : c < 1/2) (hm : 0 ≤ m) (hm' : m ≤ 1)
    (ha : a - m ≤ c * (1-m^2)) : a ≤ 1 := by
  have p : 0 ≤ 1-m^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hc.le p, sq_nonneg (1-m)]

/-- Two perpendicular readings give a relative bound after controlling the radial error. -/
theorem two (c m a : ℝ) (hc : 0 ≤ c) (hm : 0 ≤ m) (hm' : m ≤ 1)
    (ha : 0 ≤ a) (ha' : a ≤ 1) (lo : m-a ≤ c*(1-m^2)) (hi : a-m ≤ c*(1-m^2)) :
    (1-2*c)*(1-m^2) ≤ 1-a^2 ∧ 1-a^2 ≤ (1+2*c)*(1-m^2) := by
  have t : c*(1-m^2) * (a+m) ≤ c*(1-m^2) * 2 := by
    apply mul_le_mul_of_nonneg_left (by linarith)
    exact mul_nonneg hc (by nlinarith)
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right hi (add_nonneg ha hm)]
  · nlinarith [mul_le_mul_of_nonneg_right lo (add_nonneg ha hm)]

/-- Three projections of a centred planar vector at 120 degree spacings. -/
theorem three (x y t : ℝ) (ht : t^2=3) :
    x^2 + ((-x+t*y)/2)^2 + ((-x-t*y)/2)^2 = 3/2*(x^2+y^2) := by
  linear_combination y^2/2 * ht

end
end RayRead

#print axioms RayRead.harmonic
#print axioms RayRead.inside
#print axioms RayRead.two
#print axioms RayRead.three
