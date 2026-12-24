import Mathlib

namespace BO100.Matching
open Finset

theorem two_labels (a b c d e f x y z u v w : ℝ) :
    (a*x+b*u)*((c*y+d*v)*(e*z+f*w)-(c*z+d*w)*(e*y+f*v))
    -(a*y+b*v)*((c*x+d*u)*(e*z+f*w)-(c*z+d*w)*(e*x+f*u))
    +(a*z+b*w)*((c*x+d*u)*(e*y+f*v)-(c*y+d*v)*(e*x+f*u)) = 0 := by
  ring

theorem safe (s t v : ℝ) (cap : t^2*v ≤ 1) :
    0 ≤ 1 + t*s + t^2*(s^2-v)/2 := by
  nlinarith [sq_nonneg (1+t*s)]

theorem fair {ι : Type*} [Fintype ι] (p s v : ι → ℝ) (t : ℝ)
    (one : ∑ i, p i=1) (mean : ∑ i, p i*s i=0)
    (pairs : ∑ i, p i*(s i^2-v i)=0) :
    ∑ i, p i*(1+t*s i+t^2*(s i^2-v i)/2)=1 := by
  calc
    _ = ∑ i, (p i+t*(p i*s i)+(t^2/2)*(p i*(s i^2-v i))) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = 1 := by rw [sum_add_distrib,sum_add_distrib,← mul_sum,← mul_sum,one,mean,pairs];ring

#print axioms two_labels
#print axioms safe
#print axioms fair
end BO100.Matching
