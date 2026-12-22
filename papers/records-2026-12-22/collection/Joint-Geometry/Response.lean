import Mathlib
namespace Tetrahedral

-- R(s)=1/((s-m)^2-r), coefficients of s^-5 and s^-6 by recurrence.
theorem moments (m r : ℝ) :
    2*m*(3*m^2+r)-(m^2-r)*(2*m) = 4*m^3+4*m*r ∧
    2*m*(4*m^3+4*m*r)-(m^2-r)*(3*m^2+r) = 5*m^4+10*m^2*r+r^2 := by
  constructor <;> ring

theorem eliminate (d e w : ℝ) (h : d^2 = (w-1)*e) :
    d^3+d*w*e = d*e*(2*w-1) ∧
    5*d^4+10*d^2*w*e+w^2*e^2 = e^2*(16*w^2-20*w+5) := by
  constructor
  · linear_combination d*h
  · rw [show d^4 = (d^2)^2 by ring,h]
    ring

theorem twoDirections (d e w : ℝ) (h : d^2 = (w-1)*e)
    (odd : d*e*(2*w-1) = 0) (even : e^2*(16*w^2-20*w+5) = 0) :
    e = 0 := by
  by_contra ne
  have he := (mul_eq_zero.mp even).resolve_left (pow_ne_zero 2 ne)
  rcases mul_eq_zero.mp odd with hz | hz
  · have hd := (mul_eq_zero.mp hz).resolve_right ne
    rw [hd,zero_pow (by norm_num : 2 ≠ 0)] at h
    have hw := (mul_eq_zero.mp h.symm).resolve_right ne
    have hw' : w = 1 := by linarith
    rw [hw'] at he
    norm_num at he
  · have hw : w = 1/2 := by linarith
    rw [hw] at he
    norm_num at he

#print axioms moments
#print axioms eliminate
#print axioms twoDirections
end Tetrahedral
