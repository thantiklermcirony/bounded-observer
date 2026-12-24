import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A two-bit obstruction. The analytic strong convexity and passage from
   quantum data to laws on four residues are proved in the accompanying text. -/
namespace FieldCost
open Finset

theorem carry (x y z w a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (he : x^2 + z^2 = a^2) (ho : y^2 + w^2 = b^2)
    (hn : a^2 + b^2 = 1) :
    4 * ((x+z)*(y+w)) ≤ (2*a*b)*(3+2*(x*z+y*w)) := by
  rcases ha.eq_or_lt with ha0|ha1
  · have hx : x = 0 := by nlinarith [sq_nonneg z]
    have hz : z = 0 := by nlinarith [sq_nonneg x]
    rw [hx,hz,←ha0]
    simp
  rcases hb.eq_or_lt with hb0|hb1
  · have hy : y = 0 := by nlinarith [sq_nonneg w]
    have hw : w = 0 := by nlinarith [sq_nonneg y]
    rw [hy,hw,←hb0]
    simp
  have he' : (x+z)^2 = 2*a^2-(x-z)^2 := by nlinarith only [he]
  have ho' : (y+w)^2 = 2*b^2-(y-w)^2 := by nlinarith only [ho]
  have hv : 3+2*(x*z+y*w) = 4-(x-z)^2-(y-w)^2 := by
    nlinarith only [he,ho,hn]
  have h1 : 2*a*b*((x+z)*(y+w)) ≤ b^2*(x+z)^2+a^2*(y+w)^2 := by
    nlinarith only [sq_nonneg (b*(x+z)-a*(y+w))]
  rw [he',ho'] at h1
  have h2 := mul_le_mul_of_nonneg_right
    (show a^2*b^2 ≤ b^2 by nlinarith [sq_nonneg (b^2),congrArg (fun t : ℝ => t*b^2) hn])
    (sq_nonneg (x-z))
  have h3 := mul_le_mul_of_nonneg_right
    (show a^2*b^2 ≤ a^2 by nlinarith [sq_nonneg (a^2),congrArg (fun t : ℝ => t*a^2) hn])
    (sq_nonneg (y-w))
  rw [hv]
  apply le_of_mul_le_mul_left _ (mul_pos ha1 hb1)
  nlinarith only [h1,h2,h3]

theorem tangent (u v j c d k r cost base : ℝ)
    (hk : 0 ≤ k) (hd : (3+c)*k ≤ d) (hr : k ≤ 2*r)
    (hne : j ≤ u) (hcarry : 4*j ≤ u*(3+v))
    (hcost : 2*base+d*(u+v-2*c)+r*((u-c)^2+(v-c)^2) ≤ cost) :
    2*base+k*c*(1-c)+(d+(1-c)*k)*(j-c)+(d-c*k)*(v-c) ≤ cost := by
  have hgap : c*(1-c) ≤ (3+c)*(u-c)+c*(v-c)+
      ((u-c)^2+(v-c)^2)/2+4*(c-j) := by
    nlinarith only [hcarry,sq_nonneg (u-v)]
  have h1 := mul_le_mul_of_nonneg_left hgap hk
  have h2 := mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr hne)
  have h3 := mul_le_mul_of_nonneg_right hr (add_nonneg (sq_nonneg (u-c)) (sq_nonneg (v-c)))
  nlinarith only [h1,h2,h3,hcost]

theorem mixture {ι : Type} [Fintype ι] (p j v cost : ι → ℝ) (c A B bound : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hj : c ≤ ∑ i, p i * j i) (hv : c ≤ ∑ i, p i * v i)
    (h : ∀ i, bound+A*(j i-c)+B*(v i-c) ≤ cost i) :
    bound ≤ ∑ i, p i*cost i := by
  have h1 : ∑ i, (p i*bound + A*(p i*j i - p i*c) + B*(p i*v i - p i*c)) ≤
      ∑ i, p i*cost i := by
    apply sum_le_sum
    intro i _
    nlinarith only [mul_le_mul_of_nonneg_left (h i) (hp i)]
  rw [sum_add_distrib,sum_add_distrib,← sum_mul,← mul_sum,← mul_sum,
    sum_sub_distrib,sum_sub_distrib,← sum_mul,hs] at h1
  nlinarith only [h1,mul_le_mul_of_nonneg_left hj ha,mul_le_mul_of_nonneg_left hv hb]

end FieldCost

#print axioms FieldCost.carry
#print axioms FieldCost.tangent
#print axioms FieldCost.mixture
