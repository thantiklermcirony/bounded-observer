import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside531.Ports
open Finset
variable {I : Type} [Fintype I]

theorem column (a b c : ℝ) (ha : a = 1 ∨ a = -1)
    (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) (bad : ¬(a=b ∧ b=c)) :
    ((a+b+c)/3)^2 = 1/9 := by
  rcases ha with h|h <;> rcases hb with k|k <;> rcases hc with l|l <;>
    subst a <;> subst b <;> subst c <;> norm_num at *

theorem tally (v d : I → ℝ) (localScore : ∀ i, v i ^ 2 = 1 - 8/9*d i) :
    ∑ i, v i ^ 2 = (Fintype.card I : ℝ) - 8/9*∑ i, d i := by
  simp only [localScore,sum_sub_distrib,← mul_sum,sum_const,card_univ,nsmul_eq_mul,mul_one]

theorem spectrum (v x : I → ℝ) (a q : ℝ) (qp : 0 ≤ q)
    (unit : a^2 + ∑ i, x i ^ 2 = 1) (norm : ∑ i, v i ^ 2 = q^2) :
    2*a*(∑ i, v i*x i) ≤ q := by
  have h := sum_mul_sq_le_sq_mul_sq (univ : Finset I) v x
  rw [norm,show ∑ i, x i ^ 2 = 1-a^2 by linarith] at h
  have g := mul_le_mul_of_nonneg_left h (sq_nonneg (2*a))
  have r : (2*a*(∑ i, v i*x i))^2 ≤ q^2 := by
    rw [mul_pow]
    apply le_trans g
    nlinarith [sq_nonneg (q*(1-2*a^2))]
  nlinarith

theorem bestAnchor (c t : ℝ) (hp : 0 < c) :
    min t ((1-t)*c) ≤ c/(1+c) := by
  apply (le_div_iff₀ (by linarith : 0 < 1+c)).mpr
  have a := min_le_left t ((1-t)*c)
  have b := min_le_right t ((1-t)*c)
  nlinarith

theorem total (p bad loss : I → ℝ) (gap : ℝ) (g : 0 < gap)
    (mass : ∀ i, 0 ≤ p i) (point : ∀ i, gap*bad i ≤ loss i) :
    (∑ i, p i*bad i) ≤ (∑ i, p i*loss i)/gap := by
  apply (le_div_iff₀ g).mpr
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  rw [mul_assoc,mul_comm (bad i) gap]
  exact mul_le_mul_of_nonneg_left (point i) (mass i)

theorem sixteen (q : ℝ) (norm : q^2 = 17/18) (pos : 0 ≤ q) :
    1389/100000 < ((1-q)/2)/(1+(1-q)/2) ∧
    ((1-q)/2)/(1+(1-q)/2) < 139/10000 := by
  have h : q < 1 := by nlinarith
  have d : 0 < 1+(1-q)/2 := by linarith
  rw [lt_div_iff₀ d,div_lt_iff₀ d]
  constructor <;> nlinarith

end Inside531.Ports

#print axioms Inside531.Ports.column
#print axioms Inside531.Ports.tally
#print axioms Inside531.Ports.spectrum
#print axioms Inside531.Ports.bestAnchor
#print axioms Inside531.Ports.total
#print axioms Inside531.Ports.sixteen
