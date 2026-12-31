import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside529.Budget

open Finset

theorem affine {I : Type} (add : I → I → I) (zero : I)
    (right : ∀ i, add i zero=i) (left : ∀ i, add zero i=i)
    (a b c : I → ℝ) (hz : a zero^2=1) (unit : ∀ i, c i^2=1)
    (agree : ∀ i j, b i=a (add i j)*c j) (s t : I) :
    a (add s t)=a zero*a s*a t := by
  have h1 := agree zero t
  have h2 := agree zero zero
  have h3 := agree s zero
  rw [left] at h1 h2
  rw [right] at h3
  calc
    _ = b s*c t := by rw [agree s t,mul_assoc,← sq,unit,mul_one]
    _ = (a s*c zero)*c t := by rw [h3]
    _ = a zero*a s*a t := by
      have hc : c zero*c t=a zero*a t := by
        have hb : a t*c t=a zero*c zero := h1.symm.trans h2
        linear_combination -a zero*c t*hb - c zero*c t*hz + a zero*a t*(unit t)
      rw [mul_assoc,hc]
      ring

theorem readers (n z d : ℕ) (h : z ≤ 1) (cost : 2*n ≤ d+z) :
    2*n-1 ≤ d := by omega

theorem conditional (joint total marginals h p : ℝ)
    (eq : total=marginals-joint)
    (low : 3*h+joint-h+2*(1-p) ≤ marginals) :
    2*h+2*(1-p) ≤ total := by linarith

theorem twoSteps (u q e d : ℝ)
    (read : 3/2*u ≤ d) (bad : e ≤ u) (sequence : q ≤ 6*e) :
    q ≤ 4*d := by linarith

theorem blind (y1 y2 y3 g j : ℝ) (h1 : y1 ≤ g) (h2 : y2 ≤ j) (h3 : y3 ≤ j) :
    (y1+y2+y3)/3 ≤ (2*j+g)/3 := by linarith

theorem lower (x : ℝ) (h : 96/100 ≤ x) :
    7*(11/100) < 2*x^4-x^2 := by
  have hx : (96/100:ℝ)^2 ≤ x^2 := by nlinarith
  nlinarith only [hx,mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hx)]

theorem trial (x q u d : ℝ) (h : 96/100 ≤ x) (k : d ≤ 4) (hq : 0 ≤ q)
    (power : x^4 ≤ d*q) (decomp : 8*q=x^2+7*u) :
    11/100 < u := by
  linarith only [lower x h,power,decomp,mul_le_mul_of_nonneg_right k hq]

end Inside529.Budget

#print axioms Inside529.Budget.affine
#print axioms Inside529.Budget.readers
#print axioms Inside529.Budget.conditional
#print axioms Inside529.Budget.twoSteps
#print axioms Inside529.Budget.blind
#print axioms Inside529.Budget.lower
#print axioms Inside529.Budget.trial
