import Mathlib

namespace Inside92.Sound

theorem gap (u v x z m a j d : ℝ)
    (trace : u^2+v^2 = x^2+z^2+m^2) (prod : u*v = x*z)
    (unit : (a*x)^2+j^2 = 1) (current : j*m = a*(x^2-d)) :
    (u-v)^2 - a^2*(u*v-d)^2 = (j*(z-x)-a*x*m)^2 := by
  have h : a*(u*v-d) = (a*x)*(z-x)+j*m := by
    rw [prod, current]
    ring
  rw [← mul_pow, h]
  linear_combination trace - 2*prod - ((z-x)^2 + m^2)*unit

theorem speedCap (u v a d : ℝ) (ha : 0 < a) (hu : 0 ≤ u)
    (hv : v ≤ u) (h : a^2*(u*v-d)^2 ≤ (u-v)^2) :
    v ≤ (u + a*d)/(1+a*u) := by
  have hl : a*(u*v-d) ≤ u-v := by
    rw [← mul_pow] at h
    by_contra! hn
    nlinarith [sq_nonneg (a*(u*v-d)-(u-v))]
  apply (le_div_iff₀ (by positivity : 0 < 1+a*u)).mpr
  linarith

theorem shearIdentity (u v x z m a j d w : ℝ)
    (trace : u^2+v^2 = x^2+z^2+m^2) (prod : u*v = x*z)
    (unit : (a*x)^2+j^2 = 1) (current : j*m = a*(x^2-d))
    (bulk : w = a^2*d^2 + j^2*z^2) :
    (w-v^2)*(u^2-w) =
      a^2*(w*(u*v)^2+d^2*(u^2+v^2-w)-2*d*(u*v)^2) := by
  have h : (w-a^2*d^2)*(u^2+v^2-w-a^2*(u*v)^2) =
      (u*v)^2*(1-a^2*d)^2 := by
    rw [trace, prod, bulk]
    have g : j^2*(x^2+z^2+m^2-(a^2*d^2+j^2*z^2)-a^2*(x*z)^2)
        = x^2*(1-a^2*d)^2 := by
      have s := congrArg (fun t : ℝ => t^2) current
      linear_combination s + (x^2-a^2*d^2-j^2*z^2)*unit
    linear_combination z^2*g
  linear_combination h

theorem square (u v x z m a j d w : ℝ)
    (trace : u^2+v^2 = x^2+z^2+m^2) (prod : u*v = x*z)
    (unit : (a*x)^2+j^2 = 1) (current : j*m = a*(x^2-d))
    (bulk : w = a^2*d^2 + j^2*z^2) :
    w*(u*v)^2+d^2*(u^2+v^2-w)-2*d*(u*v)^2 =
      (x*(j*z^2-d*(j+a*m)))^2 := by
  have h : u^2+v^2-w = x^2*(j+a*m)^2+a^2*(x*z)^2 := by
    rw [trace, bulk]
    have s := congrArg (fun t : ℝ => t^2) current
    linear_combination s - (x^2+m^2+z^2)*unit - 2*a*x^2*current
  rw [h, prod, bulk]
  linear_combination 2*d*x^2*z^2 * unit + 2*a*d*x^2*z^2 * current

theorem between (w l h q : ℝ) (hl : l ≤ h)
    (eq : (w-l)*(h-w) = q^2) : l ≤ w ∧ w ≤ h := by
  constructor
  · by_contra! hn
    have hh := mul_neg_of_neg_of_pos (sub_neg.mpr hn) (sub_pos.mpr (lt_of_lt_of_le hn hl))
    nlinarith
  · by_contra! hn
    have hh := mul_neg_of_pos_of_neg (sub_pos.mpr (lt_of_le_of_lt hl hn)) (sub_neg.mpr hn)
    nlinarith

theorem reconstruct (s p w d f : ℝ)
    (h : w*p+d^2*(s-w)-2*d*p ≠ 0)
    (eq : w*(s-w)-p = f*(w*p+d^2*(s-w)-2*d*p)) :
    f = (w*(s-w)-p)/(w*p+d^2*(s-w)-2*d*p) := by
  exact (eq_div_iff h).mpr eq.symm

end Inside92.Sound
open Inside92.Sound
#print axioms gap
#print axioms speedCap
#print axioms shearIdentity
#print axioms square
#print axioms between
#print axioms reconstruct
