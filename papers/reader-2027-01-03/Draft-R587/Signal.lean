import Mathlib

namespace Signal

section
variable {R : Type*} [Ring R]

/-- Two unscaled disturbance factors on involutions. -/
theorem interrupted (a b : R) (ha : a*a=1) (hb : b*b=1) :
    a*(a-b*a*b)+(a-b*a*b)*a = (a-b*a*b)*(a-b*a*b) := by
  have h : b*a*b*(b*a*b) = 1 := by
    calc
      _ = b*a*(b*b)*a*b := by noncomm_ring
      _ = b*(a*a)*b := by rw [hb,mul_one]; noncomm_ring
      _ = 1 := by rw [ha,mul_one,hb]
  calc
    _ = a*a + a*a - a*(b*a*b) - b*a*b*a := by noncomm_ring
    _ = a*a + b*a*b*(b*a*b) - a*(b*a*b) - b*a*b*a := by rw [ha,h]
    _ = _ := by noncomm_ring

theorem commute (a b : R) (hb : b*b=1) :
    a-b*a*b=0 ↔ a*b=b*a := by
  rw [sub_eq_zero]
  constructor
  · intro h
    calc
      a*b = (b*a*b)*b := congrArg (· * b) h
      _ = b*a := by rw [mul_assoc (b*a) b b,hb,mul_one]
  · intro h
    rw [← h, mul_assoc, hb, mul_one]

theorem inner_step (s f g : R) (hs : g*s=s*g) :
    g*(f*s)-(f*s)*g = (g*f-f*g)*s := by
  rw [sub_mul,mul_assoc,mul_assoc,mul_assoc,hs]

end

theorem route (a b c d x y z w : ℂ)
    (he : a*b=c*d) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a*b*(y-x) - c*d*(w-z) = 0) ↔ x+w=y+z := by
  rw [← he, ← mul_sub, mul_eq_zero]
  simp only [mul_ne_zero ha hb, false_or]
  constructor
  · intro h
    linear_combination -h
  · intro h
    linear_combination -h

theorem two_delays (a b h e f : ℝ) (hn : h ≠ 0) :
    (4*(a+b*h^2+e) - (a+b*(2*h)^2+f))/3 = a+(4*e-f)/3 ∧
    ((a+b*(2*h)^2+f)-(a+b*h^2+e))/(3*h^2)=b+(f-e)/(3*h^2) := by
  constructor
  · ring
  · field_simp
    ring

end Signal
#print axioms Signal.interrupted
#print axioms Signal.commute
#print axioms Signal.inner_step
#print axioms Signal.route
#print axioms Signal.two_delays
