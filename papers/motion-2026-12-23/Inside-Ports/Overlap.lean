import Mathlib
open Finset
namespace Overlap

-- A Schur bound for the real Gram matrix after the columns have been weighted.
-- The matrix in the paper has real entries. Apply to real and imaginary parts.
theorem schur {ι : Type} [Fintype ι] (G : ι → ι → ℝ)
    (symm : ∀ i j, G i j = G j i) (rows : ∀ i, ∑ j, |G i j| ≤ 1)
    (x : ι → ℝ) :
    ∑ i, ∑ j, G i j*x i*x j ≤ ∑ i, (x i)^2 := by
  have h (w y z : ℝ) : w*y*z ≤ (|w| * y^2 + |w| * z^2)/2 := by
    rcases le_total 0 w with g|g
    · rw [abs_of_nonneg g]
      nlinarith [mul_nonneg g (sq_nonneg (y-z))]
    · rw [abs_of_nonpos g]
      nlinarith [mul_nonneg (neg_nonneg.mpr g) (sq_nonneg (y+z))]
  have a : (∑ i, ∑ j, |G i j| * (x i)^2) ≤ ∑ i, (x i)^2 := by
    apply sum_le_sum
    intro i _
    rw [← sum_mul]
    simpa using mul_le_mul_of_nonneg_right (rows i) (sq_nonneg (x i))
  have b : (∑ i, ∑ j, |G i j| * (x j)^2) ≤ ∑ i, (x i)^2 := by
    rw [sum_comm]
    conv_lhs => enter [2, i, 2, j]; rw [symm j i]
    exact a
  apply le_trans (sum_le_sum (fun i _ => sum_le_sum (fun j _ => h (G i j) (x i) (x j))))
  simp_rw [← sum_div,sum_add_distrib]
  linarith

theorem row (p q m v : ℝ) (pos : 0 < m) (eq : m^2 = p^2+q^2+2*p*q*v) :
    ((1/2+(p^2+q^2)/m)/(1+m)) + (1/2)/(1+m) +
       (2*p*q*v/m)/(1+m) = 1 := by
  field_simp
  nlinarith

theorem upper (m score cost : ℝ) (mass : cost=4*(1+m))
    (bound : score ≤ (1+m)/16*cost) : score ≤ ((1+m)/2)^2 := by
  rw [mass] at bound
  linarith

theorem attain (m : ℝ) : 4*((1+m)/4)^2 = ((1+m)/2)^2 := by ring

theorem midpoint (x : ℝ) (pos : 0 ≤ x) (eq : x^2=5/8) :
    80153/100000 < ((1+x)/2)^2 ∧ ((1+x)/2)^2 < 80154/100000 := by
  have low : 79056/100000 < x := by nlinarith
  have high : x < 79057/100000 := by nlinarith
  constructor <;> nlinarith

end Overlap
#print axioms Overlap.schur
#print axioms Overlap.row
#print axioms Overlap.upper
#print axioms Overlap.attain
#print axioms Overlap.midpoint
