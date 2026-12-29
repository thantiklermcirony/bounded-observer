import Mathlib

namespace Score388
open Finset

/-- Pick a changed site as the first one. For at least one more active site,
    exactly half the remaining sign patterns are even, by pairing them. -/
theorem parity {ι : Type*} [Fintype ι] (s : ι → ℝ) (p : Equiv.Perm ι)
    (odd : ∀ x, s (p x) = -s x) (a b : ℝ) :
    ∑ x, (a + s x * b) = (Fintype.card ι : ℝ)*a := by
  have e := Equiv.sum_comp p s
  simp_rw [odd,sum_neg_distrib] at e
  have z : ∑ x, s x = 0 := by linarith
  rw [sum_add_distrib,← sum_mul,z,zero_mul,add_zero,sum_const,card_univ,nsmul_eq_mul]

theorem mixed (x y : ℝ) :
    ((x+y)^2+(x-y)^2)/4 = (x^2+y^2)/2 := by ring

theorem stable_site (d c : ℝ) (nz : d ≠ 0) :
    d*(c/d)-c/2=c/2 ∧ d*(c/d)-c=0 := by
  field_simp
  constructor <;> ring

theorem read_product (u v : ℝ) (hu : u^2 = 1) (d : ℝ) :
    (1-u*v)/2 + (1+u*v)/2*(d*u-1) = d/2*(u+v)-u*v := by
  linear_combination d*v/2*hu

theorem no_contact {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    ∑ i ∈ s, w i = 0 ↔ ∀ i ∈ s, w i = 0 :=
  sum_eq_zero_iff_of_nonneg hw

theorem gap (v a b g : ℝ) (hg : 0 < g) (bias : |a-v| ≤ g/8)
    (sampling : |b-a| ≤ g/8) : (v = 0 → b < g/2) ∧ (g ≤ v → g/2 < b) := by
  rw [abs_le] at bias sampling
  constructor <;> intro <;> linarith

theorem moments (s t p : ℝ) (x y z : ℝ)
    (m1 : x = p*s+(1-p)*t)
    (m2 : y = p*s^2+(1-p)*t^2)
    (m3 : z = p*s^3+(1-p)*t^3) :
    y-x^2=p*(1-p)*(s-t)^2 ∧
    z-x*y=(s+t)*(y-x^2) ∧
    (s+t)*x-y=s*t := by
  rw [m1,m2,m3]
  constructor
  · ring
  constructor <;> ring

end Score388
#print axioms Score388.parity
#print axioms Score388.mixed
#print axioms Score388.stable_site
#print axioms Score388.read_product
#print axioms Score388.no_contact
#print axioms Score388.gap
#print axioms Score388.moments
