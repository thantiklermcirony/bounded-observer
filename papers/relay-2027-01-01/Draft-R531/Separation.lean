import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside531.Separation
open Finset
variable {I : Type} [Fintype I]

theorem budget (a b c : ℝ) (h : |c| ≤ 1) :
    2*|a*b*c| ≤ a^2+b^2 := by
  rw [abs_mul]
  have h1 := mul_le_of_le_one_right (abs_nonneg (a*b)) h
  have h2 : 2*|a*b| ≤ a^2+b^2 := by
    rw [abs_mul]
    nlinarith [sq_nonneg (|a|-|b|),sq_abs a,sq_abs b]
  linarith

theorem collect (mass score special : I → ℝ) (k : ℝ)
    (unit : ∑ i, mass i = 1)
    (point : ∀ i, score i ≤ 2*special i + k*(mass i-special i)) :
    ∑ i, score i ≤ k + (2-k)*(∑ i, special i) := by
  apply le_trans (sum_le_sum (fun i _ => point i))
  rw [sum_add_distrib,← mul_sum,← mul_sum,sum_sub_distrib,unit]
  exact le_of_eq (by ring)

theorem recover (e l g h k : ℝ) (gap : k < 2) (pos : 0 ≤ h)
    (spectral : 1-2*e+(1-2*l) ≤ k+(2-k)*h)
    (sq : h^2 ≤ g) :
    (max 0 (1-2*(e+l)/(2-k)))^2 ≤ g := by
  have h1 : 1-h ≤ 2*(e+l)/(2-k) := by
    apply (le_div_iff₀ (by linarith : 0 < 2-k)).mpr
    nlinarith
  have h2 : max 0 (1-2*(e+l)/(2-k)) ≤ h := max_le pos (by linarith)
  exact (pow_le_pow_left₀ (le_max_left _ _) h2 2).trans sq

theorem phaseAverage (s t : I → ℝ) :
    (∑ i, ∑ j, s i*s j*(t i*t j)) = (∑ i, s i*t i)^2 := by
  rw [sq,sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  ring

theorem phaseGap (a x y : ℝ) :
    x^2+y^2+2*a*x*y ≤ (1+|a|)*(x^2+y^2) := by
  have b := mul_le_mul_of_nonneg_left (sq_nonneg (x-y)) (abs_nonneg a)
  have d := mul_le_mul_of_nonneg_left (sq_nonneg (x+y)) (abs_nonneg a)
  rcases le_total 0 a with h|h
  · rw [abs_of_nonneg h] at b ⊢
    nlinarith
  · rw [abs_of_nonpos h] at d ⊢
    nlinarith

theorem example32 (e l g h : ℝ) (pos : 0 ≤ h)
    (spectral : 1-2*e+(1-2*l) ≤ 25/16+(2-25/16)*h)
    (sq : h^2 ≤ g) (cost : e+l ≤ 1/200) : 9548/10000 < g := by
  have hav : 171/175 ≤ h := by linarith [spectral,cost]
  nlinarith

end Inside531.Separation

#print axioms Inside531.Separation.budget
#print axioms Inside531.Separation.collect
#print axioms Inside531.Separation.recover
#print axioms Inside531.Separation.phaseAverage
#print axioms Inside531.Separation.phaseGap
#print axioms Inside531.Separation.example32
