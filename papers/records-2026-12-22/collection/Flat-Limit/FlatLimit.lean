import Mathlib

namespace FlatLimit
noncomputable section
variable {ι κ : Type*} [Fintype ι] [Fintype κ]
open Finset Real

theorem scalar {c : ι → ℝ} (h : ∑ i, c i = 0) (x : ι → ℝ) :
    ∑ i, ∑ j, c i * c j * (x i - x j)^2 = -2*(∑ i, c i*x i)^2 := by
  have part (i : ι) : ∑ j, c i * c j * (x i - x j)^2 =
      c i * x i^2 * (∑ j, c j) + c i * (∑ j, c j*x j^2) -
        2*(c i*x i)*(∑ j, c j*x j) := by
    simp only [mul_sum, ←sum_add_distrib, ←sum_sub_distrib]
    apply sum_congr rfl
    intro j _
    ring
  simp only [part,h,mul_zero,zero_add,sum_sub_distrib,←sum_mul,←mul_sum]
  ring

theorem dimensions {c : ι → ℝ} (h : ∑ i, c i = 0) (x : ι → κ → ℝ) :
    ∑ i, ∑ j, c i * c j * (∑ k, (x i k - x j k)^2) ≤ 0 := by
  simp only [mul_sum]
  calc
    _ = ∑ k, ∑ i, ∑ j, c i*c j*(x i k-x j k)^2 := by
      rw [sum_comm (s := (univ : Finset κ))]
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
    _ ≤ 0 := by
      apply sum_nonpos
      intro k _
      rw [scalar h (fun i => x i k)]
      exact mul_nonpos_of_nonpos_of_nonneg (by norm_num) (sq_nonneg _)

theorem demand {A B e t : ℝ} (hb : 0 < B) (he : 0 ≤ e)
    (ht : 1 ≤ t) (scale : A=t^2*B)
    (fits : (1-e)^2*A ≤ (1+e)^2*B) :
    (t-1)/(t+1) ≤ e := by
  rw [scale,←mul_assoc,←mul_pow] at fits
  have z := le_of_mul_le_mul_right fits hb
  have p := le_of_sq_le_sq z (by linarith)
  apply (div_le_iff₀ (by linarith : 0 < t+1)).mpr
  linarith

theorem scaleExact {t : ℝ} (ht : 1 ≤ t) :
    (1-(t-1)/(t+1))*t = 1+(t-1)/(t+1) := by
  have hn : t+1 ≠ 0 := by linarith
  field_simp
  ring

/-- At interior contact the local two-sided tests certify every direction. -/
theorem extend {A B C t : ℝ} (ht : 0 < t) (h : A=0)
    (hp : A+2*t*B+t^2*C ≤ 0) (hm : A-2*t*B+t^2*C ≤ 0) :
    C ≤ 0 := by
  have : t^2*C ≤ 0 := by linarith
  exact nonpos_of_mul_nonpos_right this (by positivity)

theorem rightDeficit {a b c m d : ℝ}
    (ha : 1 < a) (hb : 1 < b) (hc : 2*m^2=1+c) (hc' : c=a*b)
    (hm : 0 < m) (hd : 2*m*d=a+b) :
    2*m*(m-d)=(a-1)*(b-1) ∧ d < m := by
  have e : 2*m*(m-d)=(a-1)*(b-1) := by nlinarith
  refine ⟨e,?_⟩
  have k : 0 < 2*m*(m-d) := by rw [e]; exact mul_pos (by linarith) (by linarith)
  by_contra! hl
  exact (not_lt.mpr (mul_nonpos_of_nonneg_of_nonpos (by positivity : 0 ≤ 2*m)
    (by linarith : m-d ≤ 0))) k

#print axioms scalar
#print axioms dimensions
#print axioms demand
#print axioms scaleExact
#print axioms extend
#print axioms rightDeficit
end
end FlatLimit
