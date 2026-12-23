import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R63. Scalar implications. This file assumes the spectral reduction and the
cosine envelope in README.md. It does not formalize the analytical optimum,
the Einstein equations, the matrix dynamics, or the final apparatus. -/

namespace ReaderCost

/-- Average the bound on 1-cos θ. u is cos θ, e is dimensionless action. -/
theorem mean_bound {α : Type*} (s : Finset α) (p u e : α → ℝ) (g c : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hn : ∑ i ∈ s, p i = 1)
    (ht : ∀ i ∈ s, 1-u i ≤ g * e i)
    (hc : ∑ i ∈ s, p i * u i ≤ c) :
    1-c ≤ g * ∑ i ∈ s, p i * e i := by
  calc
    1-c ≤ 1-∑ i ∈ s, p i*u i := sub_le_sub_left hc 1
    _ = ∑ i ∈ s, (p i - p i * u i) := by rw [Finset.sum_sub_distrib, hn]
    _ ≤ ∑ i ∈ s, g*(p i*e i) := by
      apply Finset.sum_le_sum
      intro i hi
      linarith only [mul_le_mul_of_nonneg_left (ht i hi) (hp i hi)]
    _ = _ := (Finset.mul_sum ..).symm

/-- Balanced opposite phases. u and v are their common real part
and opposite imaginary components, p is the combined excited population. -/
theorem three_levels {u v p c g x : ℝ}
    (hp : p*(1-u)=1-c) (hx : g*x=1-u) :
    (1-p)+p/2*u+p/2*u=c ∧ p/2*v+p/2*(-v)=0 ∧ g*(p*x)=1-c := by
  refine ⟨?_,?_,?_⟩
  · linarith only [hp]
  · ring
  · rw [show g*(p*x)=p*(g*x) by ring, hx,hp]

/-- Combine a mean bound with 2G sqrt(1-χ) E ≤ χ R.
Here b is the factor 2G sqrt(1-χ) and r denotes χ R. -/
theorem size_bound {c g d e b r : ℝ} (hb : 0 ≤ b) (hg : 0 ≤ g) (hd : 0 ≤ d)
    (h1 : 1-c ≤ g*(d*e)) (h2 : b*e ≤ r) :
    b*(1-c) ≤ g*(d*r) := by
  calc
    _ ≤ b*(g*(d*e)) := mul_le_mul_of_nonneg_left h1 hb
    _ = g*(d*(b*e)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h2 hd) hg

/-- The lapse perturbation p ↦ p+u in the zero-radial-pressure model.
The rational identity is expressed after clearing both denominators. -/
theorem shell (x p u : ℝ) :
    x^2*(p+u)*(1+2*x*p) - x^2*p*(1+2*x*(p+u)) = x^2*u := by ring

theorem positive_density {m s d : ℝ} (hs : 0 < s) (hd : d ≤ s/65536)
    (hm : s/64-300*d ≤ m) : 0 < m := by
  linarith

theorem small_pressure {p x : ℝ} (hx : x < 1/30) (hp : 4*(1-x)*p=x) :
    p < 1/116 := by
  by_contra! he
  have h : 0 ≤ (1-x)*(p-1/116) :=
    mul_nonneg (by linarith only [hx]) (by linarith only [he])
  linarith only [hx,hp,h]

#print axioms mean_bound
#print axioms three_levels
#print axioms size_bound
#print axioms shell
#print axioms positive_density
#print axioms small_pressure

end ReaderCost
