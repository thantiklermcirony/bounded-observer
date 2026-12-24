import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- R122. Finite algebraic steps for the cosmological criterion.
The continuum envelopes, asymptotics and physical assumptions are in README.md. -/
namespace Background

theorem enclosure (x L h h₀ : ℝ) (p : 0 ≤ h)
    (a : h₀ - x/3 ≤ h) (b : h ≤ h₀ + 2*x/3)
    (t : h ≤ (L-x)/3) :
    max 0 (h₀-x/3) ≤ h ∧ h ≤ min (h₀+2*x/3) ((L-x)/3) :=
  ⟨max_le p a, le_min b t⟩

theorem peak (L h₀ : ℝ) (a : 3*h₀ ≤ L) :
    0 ≤ L/3-h₀ ∧ h₀+2*(L/3-h₀)/3 = (L-(L/3-h₀))/3 ∧
    (L-(L/3-h₀))/3 = h₀/3+2*L/9 := by
  refine ⟨by linarith, ?_, ?_⟩ <;> ring

theorem tent_integral (h₀ m : ℝ) :
    (m^3-h₀^3)/2+m^3 = (3*m^3-h₀^3)/2 := by ring

theorem tent_improves_nec (L h₀ : ℝ) (a : 3*h₀ ≤ L) (b : 0 ≤ h₀) :
    (3*(h₀/3+2*L/9)^3-h₀^3)/2 ≤ (L/3)^3 := by
  have k : 0 ≤ (L-3*h₀)^2*(5*L+12*h₀) :=
    mul_nonneg (sq_nonneg _) (by linarith)
  linarith only [k]

theorem trap_lower (μ z b : ℝ) (a : 95/100 ≤ μ) (c : μ ≤ 105/100)
    (h : 0 ≤ z) (k : z ≤ 1/10) (l : z ≤ b) :
    0 < (3-(9/10)^2)*(μ-9/10)+(9/10)*b/2-μ*z := by
  nlinarith [mul_le_mul_of_nonneg_right c h]

theorem trap_upper (μ z b : ℝ) (a : 95/100 ≤ μ) (c : μ ≤ 105/100)
    (h : 0 ≤ z) (l : b ≤ 4*z/3) :
    (3-(11/10)^2)*(μ-11/10)+(11/10)*b/2-μ*z < 0 := by
  nlinarith [mul_le_mul_of_nonneg_right a h]

theorem dilution (r b : ℝ) (l : 9/10 ≤ r) (h : r ≤ 11/10)
    (m : b ≤ 2/15) :
    2*(r^2+b/2)-3 ≤ -(2/5)*r := by
  nlinarith

theorem dissipation (r μ b : ℝ) :
    (r^2+b/2-1)+2*r*(1-μ)-(2*(r^2+b/2)-2*μ*r)
     = -(r-1)^2-b/2 := by ring

theorem filtered_oscillation (s c B : ℝ) :
    -B*(c-2*s)/5 + 2*(-B*(2*c+s)/5) = - B*c := by ring

theorem secular_coefficient (s c B : ℝ) (h : c^2+s^2=1) :
    (-B*(2*c+s)/5)^2 =
    B^2/10+B^2*(3*(c^2-s^2)+8*c*s)/50 := by
  linear_combination B^2/10*h

theorem two_powers (a b x y : ℝ) (h : x ≠ y)
    (p : a+b*x=0) (q : a+b*y=0) : a=0 ∧ b=0 := by
  have r : b*(x-y)=0 := by linear_combination p-q
  have w := (mul_eq_zero.mp r).resolve_right (sub_ne_zero.mpr h)
  rw [w] at p
  constructor
  · simpa using p
  · exact w

theorem third_power (a : ℝ) :
    8-14*a^2+6*a^3=2*(a-1)*(a-2)*(3*a+2) := by ring

theorem shape (a t : ℝ) :
    (t+1)*a^3-(t^2+t+1)*a^2+t^2 =
    (a-1)*(a-t)*((t+1)*a+t) := by ring

theorem rationalized (x y z q : ℝ)
    (p : y^2-x^2=q) (r : z^2-y^2=q) :
    (2*y-x-z)*(x+y)*(y+z)*(x+z)=2*q^2 := by
  linear_combination ((y+z)*(x+z)+q)*p+(-(x+y)*(x+z)+q)*r

theorem affine_pass (x c : ℝ) (a : -1 ≤ x) (b : x ≤ 1) :
    (1+x^2+2*x*c)/4 ≤ (1+|c|)/2 := by
  rcases le_total 0 c with m|m
  · rw [abs_of_nonneg m]
    nlinarith [mul_le_mul_of_nonneg_right b m]
  · rw [abs_of_nonpos m]
    nlinarith [mul_le_mul_of_nonpos_right a m]

theorem repeated (p : ℝ) (a : 0 ≤ p) (b : p ≤ 501/1000) :
    p^20 < 1/1000000 := by
  have r := pow_le_pow_left₀ a b 20
  exact lt_of_le_of_lt r (by norm_num)

theorem ratio_identity (a t : ℝ) :
    a*(t^2+t+1)^2-((t+1)*a+t)^2 =
    a*(t-1)*(t^3+2*t^2+t-1)+(t-a)*(a*(t+1)^2-t) := by ring

theorem price_ratio (a t : ℝ) (l : 1 ≤ a) (h : a ≤ t) :
    ((t+1)*a+t)^2 ≤ a*(t^2+t+1)^2 := by
  have ht : 1 ≤ t := l.trans h
  have pos : 0 ≤ t := by linarith
  have left : 0 ≤ t^3+2*t^2+t-1 := by
    nlinarith [pow_nonneg pos 3]
  have right : 0 ≤ a*(t+1)^2-t := by
    nlinarith [mul_le_mul_of_nonneg_right l (sq_nonneg (t+1))]
  apply sub_nonneg.mp
  rw [ratio_identity]
  exact add_nonneg (mul_nonneg (mul_nonneg (by linarith) (by linarith)) left)
    (mul_nonneg (by linarith) right)

theorem price_constant (C S t : ℝ) :
    6*C*S/32*((t-1)^5/30) = C*S*(t-1)^5/160 := by ring

#print axioms enclosure
#print axioms peak
#print axioms tent_integral
#print axioms tent_improves_nec
#print axioms trap_lower
#print axioms trap_upper
#print axioms dilution
#print axioms dissipation
#print axioms filtered_oscillation
#print axioms secular_coefficient
#print axioms two_powers
#print axioms third_power
#print axioms shape
#print axioms rationalized
#print axioms affine_pass
#print axioms repeated
#print axioms ratio_identity
#print axioms price_ratio
#print axioms price_constant
end Background
