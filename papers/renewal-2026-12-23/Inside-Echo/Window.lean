import Mathlib

namespace Window

theorem recombine (n s c m : ℝ) (nonzero : s ≠ 0) (co : c ≠ 0) (mm : m ≠ 0)
    (cs : s^2 + c^2=1) :
    (n/(2*m*s))^2 + (n/(2*m*c))^2 = (n/(m*(2*s*c)))^2 := by
  field_simp
  linear_combination n^2 * cs

theorem resolved (n θ m : ℝ) (nonzero : Real.sin θ ≠ 0) (co : Real.cos θ ≠ 0) (mm : m ≠ 0) :
    (n/(2*m*Real.sin θ))^2 + (n/(2*m*Real.cos θ))^2 =
     (n/(m*Real.sin (2*θ)))^2 := by
  rw [Real.sin_two_mul, recombine n _ _ m nonzero co mm (Real.sin_sq_add_cos_sq θ)]

theorem plateau (m n d : ℝ) (mm : 0 < m) (num : n^2 ≤ 1) (den : 1/2 ≤ d^2) :
    1-1/m^2 ≤ 1-(n/(m*d))^2/2 := by
  have pos : 0 < d^2 := by linarith
  rw [div_pow,mul_pow]
  have u : n^2 / d^2 ≤ 2 := (div_le_iff₀ pos).mpr (by linarith)
  field_simp
  linarith

theorem optimal {ι : Type*} [Fintype ι] (p : ι → ℝ) (h : ∑ i, p i = 1) :
    1 ≤ (Fintype.card ι:ℝ) * ∑ i, (p i)^2 := by
  simpa [h] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : ι => (1:ℝ)) p

theorem excess {ι : Type*} [Fintype ι] (p : ι → ℝ) (h : ∑ i, p i = 1)
    (m : ℝ) (n : (Fintype.card ι:ℝ)=m) (z : m ≠ 0) :
    (∑ i, (p i - 1/m)^2) = (∑ i, (p i)^2) - 1/m := by
  simp_rw [sub_sq,Finset.sum_add_distrib,Finset.sum_sub_distrib, ←Finset.sum_mul,
    ←Finset.mul_sum, h,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,n]
  field_simp
  ring

theorem link (m j : ℝ) (d : 0 < 2*j-1) (g : 0 < j) :
    (j^4/((2*j)*(2*j-1))) * ((m+j)*(m-j)/((2*j+1)*(2*j))) =
        j^2*(m^2-j^2)/(4*(4*j^2-1)) := by
  have p : 0 < 2*j+1 := by linarith
  rw [show 4*j^2-1=(2*j-1)*(2*j+1) by ring]
  field_simp
  ring

end Window

#print axioms Window.recombine
#print axioms Window.resolved
#print axioms Window.plateau
#print axioms Window.optimal
#print axioms Window.excess
#print axioms Window.link
