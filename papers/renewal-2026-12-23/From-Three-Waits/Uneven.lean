import Mathlib
noncomputable section
namespace Uneven

/-- A pair of independent repeats of the same randomized difference
estimates the square of its mean, without adding within-setting variance. -/
theorem twins {I : Type*} [Fintype I] (w x : I → ℝ) :
    (∑ i, ∑ j, (w i * w j) * (x i * x j)) = (∑ i, w i * x i)^2 := by
  rw [sq,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem reverse (a : ℝ) (z : ℂ) :
    (((a + z.re)-(a-z.re))^2 + ((a-z.im)-(a+z.im))^2)/4 = ‖z‖^2 := by
  rw [Complex.sq_norm,Complex.normSq_apply]
  ring

/-- Effective number of nonzero entries, or positive eigenvalues,
given the sum and the unnormalized second moment. -/
theorem support {I : Type*} [Fintype I] (x : I → ℝ) (s : Finset I)
    (seen : ∀ i, i ∉ s → x i = 0)
    (m r v : ℝ) (hm : 0 < m) (hr : 0 < r) (hv : 0 ≤ v)
    (first : ∑ i, x i = m*r)
    (second : ∑ i, x i^2 = m*(r^2+v)) :
    m*r^2/(r^2+v) ≤ s.card := by
  have e : ∑ i ∈ s, x i = m*r := by
    rw [← first]
    exact Finset.sum_subset (Finset.subset_univ s) (fun i _ h => seen i h)
  have f : ∑ i ∈ s, x i^2 = m*(r^2+v) := by
    rw [← second]
    exact Finset.sum_subset (Finset.subset_univ s)
      (fun i _ h => by simp [seen i h])
  have c : (∑ i ∈ s, (1:ℝ)*x i)^2 ≤ (∑ _i ∈ s, (1:ℝ)^2)*(∑ i ∈ s, x i^2) :=
    Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1:ℝ)) x
  simp only [one_mul,one_pow,Finset.sum_const,nsmul_eq_mul,mul_one,e,f] at c
  rw [div_le_iff₀ (by positivity : 0 < r^2+v)]
  apply le_of_mul_le_mul_left _ hm
  linarith

theorem range {n j z l : ℝ} (size : z+l+j=n)
    (a : 0 ≤ z) (b : 0 ≤ l) (u : 0 ≤ j)
    (nz : z = 0 ∨ 1 ≤ z) (nl : l = 0 ∨ 1 ≤ l) :
    z*l + j*(j-1) ≤ n*(n-1) := by
  have h : 0 ≤ z*(z-1) := by rcases nz with h|h <;> nlinarith
  have k : 0 ≤ l*(l-1) := by rcases nl with k|k <;> nlinarith
  rw [← size]
  nlinarith [mul_nonneg a b,mul_nonneg u a,mul_nonneg u b]

/-- TV for the three legal outcomes, in terms of the two signed
deviations and the compensating stay probability. -/
theorem tv {p q t e U D m : ℝ}
    (ht : 0 ≤ t) (he : 0 ≤ e) (step : U+D ≤ m)
    (a : |p| ≤ t*e*U) (b : |q| ≤ t*e*D) :
    (|p| + |q| + |-(p+q)|)/2 ≤ t*e*m := by
  rw [abs_neg]
  nlinarith [abs_add_le p q,mul_le_mul_of_nonneg_left step (mul_nonneg ht he)]

end Uneven

#print axioms Uneven.twins
#print axioms Uneven.reverse
#print axioms Uneven.support
#print axioms Uneven.range
#print axioms Uneven.tv
