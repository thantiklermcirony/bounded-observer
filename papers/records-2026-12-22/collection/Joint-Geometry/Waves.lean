import Mathlib

namespace WaveShape

-- At the crossing q=b*g, with q chosen positive, let h be the
-- q-q Hessian and u,v the mixed and gradient-gradient entries of
-- Hess(h_energy - q*g). Its second row follows from d_g F = -b*d_q F.
theorem curvature (q g b h u v : ℝ)
    (load : q=b*g) (mixed : u = -b*h) (last : v = -b*u) :
    h*(-3*q)^2 + 2*u*(-3*q)*(-g) + v*(-g)^2 = (q*g)*(4*(h*b)) := by
  rw [last,mixed,load]
  ring

-- At the crossing h*b is the squared transverse speed, called w.
-- For an arbitrary propagation angle the roots obey this polynomial.
theorem angular (s mu w : ℝ) :
    (s-(w-1)*mu)^2 - w*(1+(w-1)*mu^2) =
      s^2 - 2*(w-1)*mu*s - w - (w-1)*mu^2 := by ring

theorem parallel (s w : ℝ) :
    (s-(w-1))^2 = w*(1+(w-1)) ↔ s = -1 ∨ s = 2*w-1 := by
  rw [← sub_eq_zero, show (s-(w-1))^2-w*(1+(w-1)) =
    (s-(-1))*(s-(2*w-1)) by ring, mul_eq_zero,sub_eq_zero,sub_eq_zero]

#print axioms curvature
#print axioms angular
#print axioms parallel
end WaveShape
