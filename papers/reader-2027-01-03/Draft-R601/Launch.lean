import Mathlib
namespace ExactLaunch

theorem initial_current (mu d gamma v : ℝ) (h : d*gamma=1) :
    d*mu*gamma^2*v = mu*gamma*v := by
  linear_combination mu*gamma*v*h

theorem momentum (a b c : ℝ) (h : a^2 + b^2 ≠ 0) :
    a*(a^2*c/(a^2+b^2)) + b*(a*b*c/(a^2+b^2)) = a*c := by
  field_simp

theorem shape (a b c : ℝ) (h : a^2 + b^2 ≠ 0) :
    (a^2*c/(a^2+b^2))^2 + 2*(a*b*c/(a^2+b^2))^2 +
      (b^2*c/(a^2+b^2))^2 = c^2 := by
  field_simp
  ring

theorem hamiltonian (H s z X Y Z U : ℝ) :
    ((3*H+X+Y+Z)^2 - ((H+X+s*z)^2 + (H+Y-s*z)^2 +
    (H+Z)^2 + 2*U^2)) -
    ((3*H)^2-((H+s*z)^2+(H-s*z)^2+H^2))
    = 2*(2*H*(X+Y+Z)-s*z*(X-Y)+X*Y+X*Z+Y*Z-U^2) := by ring

theorem mean_bound (t a d c : ℝ) (hl : -(1/50) ≤ t) (ht : t ≤ 1/50) (hd : 0 ≤ d)
    (hc : a*c ≤ a^2/25) (ha : a ≠ 0)
    (he : (9/4 + t/3)*t = d+3*a^2/8-a*c) :
    a^2/7 < t := by
  have h : 0 < a^2 := sq_pos_of_ne_zero ha
  by_contra! hle
  have hm : 0 < 9/4+t/3 := by linarith
  nlinarith [mul_le_mul_of_nonneg_left hle hm.le,
      mul_le_mul_of_nonneg_right ht h.le]

theorem averaged (H E B : ℝ) (he : 2*(H+B)*E=B^2-2*H*B) :
    2*H*(E+B)+(E-B)*B+E*B=0 := by
  linarith

theorem side (H E B s Z d : ℝ)
    (he : 2*(H+B)*E=B^2-2*H*B)
    (hf : d*(2*H+E)=s*(E-2*B)) :
    2*H*(E+B+d*Z)-s*Z*(E-2*B)+(E-B)*B+E*(B+d*Z)=0 := by
  linear_combination he+Z*hf

theorem width (H a Y : ℝ) (hy : Y^2 = a^2/8 + Real.sqrt (H^4+a^4/64)) :
    Y^2*(Y^2-a^2/4)=H^4 := by
  rw [hy]
  linear_combination Real.sq_sqrt (show 0 ≤ H^4+a^4/64 by positivity)

theorem moments (H U F : ℝ) (h : 2*(H+U)*F=3*U^2) :
    2*(H+U)*F=3*((U-H)*(H+U)+H^2) := by
  linarith

theorem phase_reverse (p q r t : ℝ) :
    ((p*t+q*t^2+r*t^3) - (p*(-t)+q*(-t)^2+r*(-t)^3))/2 =
    p*t+r*t^3 := by ring

end ExactLaunch
#print axioms ExactLaunch.initial_current
#print axioms ExactLaunch.momentum
#print axioms ExactLaunch.shape
#print axioms ExactLaunch.hamiltonian
#print axioms ExactLaunch.mean_bound
#print axioms ExactLaunch.averaged
#print axioms ExactLaunch.side
#print axioms ExactLaunch.width
#print axioms ExactLaunch.moments
#print axioms ExactLaunch.phase_reverse
