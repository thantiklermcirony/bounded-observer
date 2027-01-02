import Mathlib

namespace LocalCompression
open Finset

theorem transverse (A C L P R : ℝ) (eq : 2*A*C + A^2 = R+L) :
    -(2*A+C)*A + (R-P)/2 = -(3*A^2+L+P)/2 := by
  linarith

theorem volume (A C V : ℝ) :
    (2*A+C)^2*V - ((A^2+2*C*A)*V)*3 = (A-C)^2*V := by
  ring

theorem keyRatio (Y K r F d : ℝ) (h : F=Y*(1+2*r))
    (dy : d=(F-3*Y)/2-K) : Y*(r-1)=d+K := by
  linarith

theorem damping (r s : ℝ) (hr : 83/100 ≤ r)
    (hs : s ≤ 45/400) : 1/2 < r - s*(2+r) := by
  nlinarith [mul_nonneg (show 0 ≤ 45/400-s by linarith)
    (show 0 ≤ 2+r by linarith)]

theorem barrier (E W : ℝ) (caps : (1-45/400)*E ≤ W)
    (start : W ≤ (1+36/400)*(14/100)) : E < 18/100 := by
  linarith

theorem halfInteger (i k s : ℤ) :
    (k+s) - (i+1)/2 = (k-i/2)+s-i%2 := by
  omega

theorem splitCoefficients (a b x y : ℝ) (unit : a^2+b^2=1) :
    (a*x+b*y)^2 + (-b*x+a*y)^2 = x^2+y^2 := by
  linear_combination (x^2+y^2)*unit

theorem affinity {ι : Type*} [Fintype ι] (a b x : ι → ℝ)
    (ha : ∑ i, (a i)^2 = 1) (hb : ∑ i, (b i)^2 = 1) :
    (∑ i, x i*((a i)^2-(b i)^2))^2 ≤
      (2-2*∑ i, a i*b i)*(2*∑ i, (x i)^2*((a i)^2+(b i)^2)) := by
  have pair : ∀ i, x i*((a i)^2-(b i)^2) =
      (a i-b i)*(x i*(a i+b i)) := by intro i; ring
  have norm : ∑ i, (a i-b i)^2 = 2-2*∑ i, a i*b i := by
    have ex : ∀ i, (a i-b i)^2=(a i)^2+(b i)^2-2*(a i*b i) := by intro i; ring
    simp_rw [ex, sum_sub_distrib, sum_add_distrib, ← mul_sum, ha, hb]
    ring
  simp_rw [pair]
  rw [← norm]
  refine le_trans (sum_mul_sq_le_sq_mul_sq univ (fun i => a i-b i)
    (fun i => x i*(a i+b i))) ?_
  apply mul_le_mul_of_nonneg_left _ (sum_nonneg (fun i _ => sq_nonneg _))
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  nlinarith [mul_nonneg (sq_nonneg (x i)) (sq_nonneg (a i-b i))]

theorem coverage (M a e v R : ℝ)
    (h : v*(M-a)*(M-1) ≤ e*(M^2*a+R*(M-a)*(M-1))) :
    (v-e*R)*(M-1)*M ≤ a*((v-e*R)*(M-1)+e*M^2) := by
  linarith

end LocalCompression

#print axioms LocalCompression.transverse
#print axioms LocalCompression.volume
#print axioms LocalCompression.keyRatio
#print axioms LocalCompression.damping
#print axioms LocalCompression.barrier
#print axioms LocalCompression.halfInteger
#print axioms LocalCompression.splitCoefficients
#print axioms LocalCompression.affinity
#print axioms LocalCompression.coverage
