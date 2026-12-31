import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside530.Verifier

open Finset
variable {I : Type} [Fintype I]

theorem atom (x y m : ℝ) (X : x^2=1) (Y : y^2=1) (hm : 0 < m) :
    (x+x*y*y)^2/(4*m^2)=1/m^2 ∧ (x-x*y*y)^2/(4*m^2)=0 := by
  rw [mul_assoc x y y, ← sq, Y,mul_one,sub_self]
  constructor
  · field_simp
    nlinarith
  · simp

theorem frame (l r : I → ℝ) (m : ℝ)
    (size : (Fintype.card I:ℝ)=m) (pos : 0 < m) :
    (∑ i, ∑ j, ((l i+r j)^2+(l i-r j)^2))/(2*m)=
    (∑ i, l i^2)+(∑ j, r j^2) := by
  have split (x y : ℝ) : (x+y)^2+(x-y)^2 = 2*x^2+2*y^2 := by ring
  rw [div_eq_iff (by positivity : 2*m ≠ 0)]
  simp_rw [split,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul,size,← mul_sum]
  ring

theorem robust (C H : I → ℝ) (N b r k : ℝ)
    (n : 0 < N) (score : ∑ i, H i*C i=N*b)
    (proj : ∑ i, H i^2=N*r) (energy : ∑ i, C i^2 ≤ k) :
    N*b^2 ≤ r*k := by
  have cs := sum_mul_sq_le_sq_mul_sq (univ : Finset I) H C
  have nr : 0 ≤ N*r := by rw [← proj]; exact sum_nonneg fun _ _ => sq_nonneg _
  rw [score,proj] at cs
  have x := cs.trans (mul_le_mul_of_nonneg_left energy nr)
  apply le_of_mul_le_mul_left _ n
  linarith

theorem classical (N b r d k : ℝ) (bias : b=1) (flat : k=1)
    (rank : N*b^2 ≤ r*k) (cap : r ≤ d) : N ≤ d := by
  subst b k
  simp only [one_pow,mul_one] at rank
  exact rank.trans cap

theorem strict (N d : ℝ) (h : 1 < N) (nn : 0 ≤ d) (rank : N ≤ d^2)
    (saturation : d^2=N → N ≤ d) : N < d^2 := by
  rcases rank.eq_or_lt with he|he
  · have x := saturation he.symm
    nlinarith [mul_nonneg (sub_nonneg.mpr x) nn]
  · exact he

theorem bits (k q d : ℕ) (h : (2^k)^2<d^2) (fits : d ≤ 2^q) :
    k+1 ≤ q := by
  by_contra! hq
  have a : q ≤ k := by omega
  have b : 2^q ≤ (2:ℕ)^k := Nat.pow_le_pow_right (by decide) a
  have c := Nat.pow_le_pow_left (fits.trans b) 2
  exact (not_le_of_gt h) c

end Inside530.Verifier

#print axioms Inside530.Verifier.atom
#print axioms Inside530.Verifier.frame
#print axioms Inside530.Verifier.robust
#print axioms Inside530.Verifier.classical
#print axioms Inside530.Verifier.strict
#print axioms Inside530.Verifier.bits
