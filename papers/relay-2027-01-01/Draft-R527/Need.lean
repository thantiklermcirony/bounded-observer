import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside527.Need

open Finset

theorem curvatureLo (r w : ℝ) (hr : 0 ≤ r) (hu : r ≤ 1/2)
    (hw : 1-3*r^2/2 ≤ w) :
    1-r+r^2 ≤ (1+2*r-2*r^2)*w := by
  have hx : 1+r ≤ 1+2*r-2*r^2 := by nlinarith
  have hp : 0 ≤ w := by nlinarith
  have h0 : 0 ≤ 2-5*r/2-3*r^2/2 := by nlinarith
  have hl : 1-r+r^2 ≤ (1+r)*(1-3*r^2/2) := by
    nlinarith only [mul_nonneg hr h0]
  exact hl.trans (mul_le_mul hx hw (by nlinarith) (by nlinarith))

theorem curvatureHi (r w : ℝ) (hw : w ≤ 1) (p : 0 ≤ w) :
    (1+2*r-2*r^2)*w ≤ 2*(1-r+r^2) := by
  have h1 : 1+2*r-2*r^2 ≤ 3/2 := by nlinarith [sq_nonneg (r-1/2)]
  have := mul_le_mul_of_nonneg_right h1 p
  nlinarith [sq_nonneg (r-1/2)]

theorem root (r x : ℝ) (px : 0 ≤ x) (unit : x^2 = 1-r^2) :
    1-3*r^2/2 ≤ x^3 := by
  have hp := mul_nonneg (sq_nonneg (x-1)) (show 0 ≤ 2*x+1 by linarith)
  nlinarith

theorem variance {I : Type} [Fintype I] (p q : I → ℝ) (m : ℝ)
    (norm : ∑ i, p i = 1) (mean : ∑ i, p i * q i = m) :
    ∑ i, p i * (q i-m)^2 = (∑ i, p i*q i^2)-m^2 := by
  have h (i : I) : p i*(q i-m)^2 = p i*q i^2 - p i*q i*(2*m)+p i*m^2 := by ring
  simp_rw [h]
  rw [sum_add_distrib,sum_sub_distrib,← sum_mul, ← sum_mul, norm, mean]
  ring

theorem advantage {I : Type} [Fintype I] (p q g : I → ℝ) (m y : ℝ)
    (norm : ∑ i, p i = 1) (mean : ∑ i, p i * q i = m)
    (jensen : (∑ i, p i * (g i-2*q i^2)) ≤ y-2*m^2) :
    (∑ i, p i*g i) - y ≤ 2 * ∑ i, p i*(q i-m)^2 := by
  simp_rw [mul_sub,mul_left_comm (p _) 2] at jensen
  rw [sum_sub_distrib, ← mul_sum] at jensen
  rw [variance p q m norm mean]
  linarith

theorem branchError (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) :
    min x (1-x) ≤ 2*x*(1-x) := by
  rcases le_total x (1-x) with h|h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

theorem deficit {I : Type} [Fintype I] (p q g : I → ℝ) (m k : ℝ)
    (pos : ∀ i, 0 ≤ p i) (norm : ∑ i, p i = 1)
    (mean : ∑ i, p i * q i = m)
    (lo : ∀ i, 0 ≤ q i) (hi : ∀ i, q i ≤ 1)
    (curv : ∀ i, g i ≤ 4+q i*k-q i*(1-q i)) :
    (∑ i, p i*min (q i) (1-q i)) ≤ 2*(4+m*k-∑ i, p i*g i) := by
  calc
    _ ≤ ∑ i, 2*(p i*4+p i*q i*k-p i*g i) := by
      apply sum_le_sum
      intro i _
      have ht : min (q i) (1-q i) ≤ 2*(4+q i*k-g i) := by
        linarith only [branchError (q i) (lo i) (hi i), curv i]
      linarith only [mul_le_mul_of_nonneg_left ht (pos i)]
    _ = _ := by rw [← mul_sum,sum_sub_distrib,sum_add_distrib, ← sum_mul,
                   ← sum_mul, mean, norm, one_mul]

end Inside527.Need

#print axioms Inside527.Need.curvatureLo
#print axioms Inside527.Need.curvatureHi
#print axioms Inside527.Need.root
#print axioms Inside527.Need.variance
#print axioms Inside527.Need.advantage
#print axioms Inside527.Need.branchError
#print axioms Inside527.Need.deficit
