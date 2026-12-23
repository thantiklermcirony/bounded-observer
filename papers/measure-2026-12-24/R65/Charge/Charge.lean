import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CyclicRead
variable {E : Type*} [AddCommGroup E] [Module ℂ E]

/-- Three times the spectral projection for eigenvalue c. -/
def sector (U : E →ₗ[ℂ] E) (c : ℂ) (v : E) : E :=
  v + (c^2) • U v + c • U (U v)

theorem eigen (U : E →ₗ[ℂ] E) (c : ℂ) (v : E)
    (h : U (U (U v)) = v) (hc : c^3 = 1) :
    U (sector U c v) = c • sector U c v := by
  unfold sector
  simp only [map_add, map_smul, h, smul_add, smul_smul]
  rw [show c * c^2 = 1 by rw [← hc]; ring]
  module

theorem resolve (U : E →ₗ[ℂ] E) (w : ℂ) (v : E)
    (h : 1 + w + w^2 = 0) (hc : w^3 = 1) :
    sector U 1 v + sector U w v + sector U (w^2) v = (3:ℂ) • v := by
  have h4 : (w^2)^2 = w := calc
    _ = w^3*w := by ring
    _ = w := by rw [hc, one_mul]
  unfold sector
  rw [h4]
  calc
    _ = (3:ℂ) • v + (1+w+w^2) • U v + (1+w+w^2) • U (U v) := by module
    _ = (3:ℂ) • v := by rw [h, zero_smul, zero_smul, add_zero, add_zero]

/-- Identity after Fourier analysis in one sector.  d is the signal
phase divided by the measured memory phase. -/
theorem project (U P : E →ₗ[ℂ] E) (c d : ℂ) (v : E)
    (hp : ∀ y, P (U y) = c • P y) :
    P (v + d • U v + (d^2) • U (U v)) =
      (1 + d*c + (d*c)^2) • P v := by
  simp only [map_add, map_smul, hp]
  module

theorem correct (U P : E →ₗ[ℂ] E) (c d : ℂ) (v : E)
    (hp : ∀ y, P (U y) = c • P y) (h : d*c = 1) :
    P (v + d • U v + (d^2) • U (U v)) = (3:ℂ) • P v := by
  rw [project U P c d v hp, h]
  module

theorem wrong (U P : E →ₗ[ℂ] E) (c d : ℂ) (v : E)
    (hp : ∀ y, P (U y) = c • P y) (h : d*c ≠ 1) (hc : (d*c)^3 = 1) :
    P (v + d • U v + (d^2) • U (U v)) = 0 := by
  have hz : (d*c-1)*(1+d*c+(d*c)^2) = 0 := calc
    _ = (d*c)^3 - 1 := by ring
    _ = 0 := by rw [hc, sub_self]
  rw [project U P c d v hp, (mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr h),
    zero_smul]

/-- Combining two subsets of modes with nonnegative overlaps
that have been aligned by removing a phase. -/
theorem combine (a b : ℝ) (ha : a ≤ 1) (hb : b ≤ 1) :
    1-a*b ≤ (1-a)+(1-b) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

theorem mixedBudget (n t u : ℝ) (hn : 0 ≤ n) (ht : 0 ≤ t) (hu : 0 ≤ u) :
    (n*t+u)^2 ≤ 2*(n^2*t^2+u^2) ∧ 0 ≤ n*t+u := by
  constructor
  · nlinarith [sq_nonneg (n*t-u)]
  · exact add_nonneg (mul_nonneg hn ht) hu

end CyclicRead
#print axioms CyclicRead.eigen
#print axioms CyclicRead.resolve
#print axioms CyclicRead.project
#print axioms CyclicRead.correct
#print axioms CyclicRead.wrong
#print axioms CyclicRead.combine
#print axioms CyclicRead.mixedBudget
