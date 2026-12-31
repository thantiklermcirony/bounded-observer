import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

/-! Scaling and error bounds for the three-carrier experiment.
Inputs to the first identities are the trace expressions in the paper. -/
namespace Balance481

theorem convert (d s t k f : ℝ)
    (h : 6*(d^3-d)*f=d^3-5*d+d*s+2*t-k)
    (p r u : ℝ) (a : d^3*(3*p-1)=2*k) (b : d^3*(3*r-1)=2*t)
    (c : d^2*u=s) :
    12*(d^3-d)*f=d^3*(2*u+6*r-3*p+1)-10*d := by
  linear_combination 2*h+a-2*b-2*d*c

theorem field_cost (d k j p : ℝ) (a : d^3*(3*p-1)=2*k)
    (b : d*j=d-k) (hd : d≠0) : 2*j=2-d^2*(3*p-1) := by
  apply mul_left_cancel₀ hd
  linear_combination a+2*b

theorem split (d s t k f g j : ℝ)
    (h : 6*(d^3-d)*f=d^3-5*d+d*s+2*t-k)
    (a : d^3*g=d^3-d*s+2*t) (b : d*j=d-k) (hd : d≠0) :
    6*(d^2-1)*(1-f)=2*(3*d^2-s)-d^2*g-j := by
  apply mul_left_cancel₀ hd
  linear_combination -h+a+b

theorem parts (f a b q : ℝ) (total : f+a+b=1) (diff : q=2*a+b)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    q ≤ 2*(1-f) ∧ 1-f ≤ q := by
  constructor <;> linarith

theorem exact (f a b q : ℝ) (total : f+a+b=1) (diff : q=2*a+b)
    (ha : 0 ≤ a) (hb : 0 ≤ b) : f=1 ↔ q=0 := by
  constructor
  · intro h; linarith
  · intro h; linarith

theorem two_equal (d s : ℝ) (g j : ℝ) (f : ℝ)
    (h : 6*(d^2-1)*(1-f)=2*(3*d^2-(d^2+2*s))-d^2*g-j)
    (hg : g=0) (hj : j=0) :
    3*(d^2-1)*(1-f)=2*(d^2-s) := by
  rw [hg,hj] at h
  linarith

theorem lipschitz (d f x u v r s p q e : ℝ)
    (hd : 4 ≤ d) (he : 0 ≤ e)
    (a : 12*(d-1)*f=d*(2*u+6*r-3*p+1)-10)
    (b : 12*(d-1)*x=d*(2*v+6*s-3*q+1)-10)
    (h : |u-v|≤6*e) (g : |r-s|≤e) (j : |p-q|≤e) :
    |f-x|≤7*e/3 := by
  obtain ⟨h1,h2⟩ := abs_le.mp h
  obtain ⟨g1,g2⟩ := abs_le.mp g
  obtain ⟨j1,j2⟩ := abs_le.mp j
  have y : 0 < 12*(d-1) := by linarith
  have w : 0 ≤ d := by linarith
  have z := mul_nonneg (show 0 ≤ d-4 by linarith) he
  apply abs_le.mpr
  constructor
  · apply le_of_mul_le_mul_left _ y
    linarith [mul_le_mul_of_nonneg_left h1 w,mul_le_mul_of_nonneg_left g1 w,
      mul_le_mul_of_nonneg_left j2 w]
  · apply le_of_mul_le_mul_left _ y
    linarith [mul_le_mul_of_nonneg_left h2 w,mul_le_mul_of_nonneg_left g2 w,
      mul_le_mul_of_nonneg_left j1 w]

theorem hex (k f p : ℚ) (s : k=2 ∨ k= -2)
    (h : 6*(6^3-6)*f=6^3-5*6-k) (r : 6^3*(3*p-1)=2*k) :
    (f=46/315 ∧ p=55/162) ∨ (f=47/315 ∧ p=53/162) := by
  rcases s with s|s
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem margin (p : ℝ) (s : p=55/162 ∨ p=53/162) :
    |p-1/3|=1/162 := by
  rcases s with s|s
  · rw [s,abs_of_nonneg] <;> norm_num
  · rw [s,abs_of_nonpos] <;> norm_num

theorem budget : 11 < (2:ℚ)*145000*(1/162)^2 := by norm_num

end Balance481

#print axioms Balance481.convert
#print axioms Balance481.field_cost
#print axioms Balance481.split
#print axioms Balance481.parts
#print axioms Balance481.exact
#print axioms Balance481.two_equal
#print axioms Balance481.lipschitz
#print axioms Balance481.hex
#print axioms Balance481.margin
#print axioms Balance481.budget
