import Mathlib

namespace SliceCode
open Finset Polynomial

theorem centered (N t v q : ℝ) (_hN : N ≠ 0) (h : t=N*q) :
    v-2*q*t+N*q^2 = v-t^2/N := by
  rw [h]
  field_simp
  ring

theorem source (y : ℝ) :
    ((25/64)*y+3*(5/4)*y)/6=(265/384)*y := by ring

theorem varianceSum {ι : Type*} [Fintype ι] (a : ι → ℝ) (s r : ℝ)
    (h : ∑ i, a i=s) (mean : s=Fintype.card ι*r) :
    ∑ i, (a i-r)^2 = (∑ i, (a i)^2)-s*r := by
  have term : ∀ i, (a i-r)^2=(a i)^2 - 2*r*a i + r^2 := by
    intro i; ring
  simp_rw [term, sum_add_distrib, sum_sub_distrib, ← mul_sum, h, sum_const,
           card_univ, nsmul_eq_mul, mean]
  ring

theorem sourceGrid (s j d : ℤ) : 1220*(s*j)-s*(1220*j)+0*d=0 := by ring

theorem addPair (q c d t : ℝ) (hd : d ≠ 0) :
    q-c+(t-q+c)/(2*d^2)*(2*d^2)=t := by
  field_simp
  ring

theorem cubic (x r t : ℝ) :
    (3*x*t*r + (t^2-1)*x^3)+x^3-3*x*t*(r+t*x^2)+2*t^2*x^3=0 := by ring

theorem quartic (x r t b : ℝ) :
    (b-x^4+6*x^2*t^2*r+t^3*x^4)+x^4
       -4*x*t*(3*x*t*r+t^2*x^3)+6*x^2*t^2*(r+t*x^2)-3*x^4*t^3=b := by ring

theorem squareCost (x r t y : ℝ) :
    (y-2*x^2*(1-t)*r+x^4*(1-t)^2)+
    2*x^2*(1-t)*(r-x^2*(1-t))+x^4*(1-t)^2=y := by ring

theorem degreeBarrier (P : Polynomial ℝ) (S : Finset ℝ) (v : ℝ)
    (size : S.card = 31) (deg : P.natDegree ≤ 30)
    (roots : ∀ x ∈ S, P.eval x = 0)
    (top : P.coeff 30 = 31*v) : v=0 := by
  have hP : P = 0 := by
    by_contra h
    have sub : S ⊆ P.roots.toFinset := by
      intro x hx
      rw [Multiset.mem_toFinset, Polynomial.mem_roots h]
      exact roots x hx
    have le := (Finset.card_le_card sub).trans
      ((Multiset.toFinset_card_le P.roots).trans (Polynomial.card_roots' P))
    omega
  rw [hP, coeff_zero] at top
  linarith

theorem noFraction (y : ℝ) (A : ℝ) (hA : 1 < A)
    (hy : y ≤ 0 ∨ 1220 ≤ y) : y ≠ 1220/A := by
  have hp : 0 < A := by linarith
  intro bad
  rw [bad] at hy
  rcases hy with h | h
  · exact (not_le_of_gt (by positivity : 0 < (1220:ℝ)/A)) h
  · rw [le_div_iff₀ hp] at h
    linarith

theorem threshold : (1+(32:ℚ)/6000)^29<2 := by norm_num

end SliceCode
#print axioms SliceCode.centered
#print axioms SliceCode.source
#print axioms SliceCode.varianceSum
#print axioms SliceCode.sourceGrid
#print axioms SliceCode.addPair
#print axioms SliceCode.cubic
#print axioms SliceCode.quartic
#print axioms SliceCode.squareCost
#print axioms SliceCode.degreeBarrier
#print axioms SliceCode.noFraction
#print axioms SliceCode.threshold
