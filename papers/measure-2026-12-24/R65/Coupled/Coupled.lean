import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace WaveRead
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem orthogonal (x y : E) (hy : inner ℝ y y ≠ 0) :
    inner ℝ (x - (inner ℝ x y / inner ℝ y y) • y) y = 0 := by
  rw [inner_sub_left, real_inner_smul_left]
  field_simp
  ring

theorem response (x y : E) (r : ℝ)
    (h : inner ℝ (x - r • y) y = 0)
    (hn : x ≠ r • y) : 0 < inner ℝ (x - r • y) x := by
  have he : 0 < inner ℝ (x - r • y) (x - r • y) := by
    rw [real_inner_self_eq_norm_sq]
    exact pow_pos (norm_pos_iff.mpr (sub_ne_zero.mpr hn)) 2
  rw [inner_sub_right, real_inner_smul_right, h, mul_zero, sub_zero] at he
  exact he

theorem retune (a b c d R : ℝ) (h : a*d-b*c ≠ 0) :
    a*(R*d/(a*d-b*c)) + b*(-R*c/(a*d-b*c)) = R ∧
    c*(R*d/(a*d-b*c)) + d*(-R*c/(a*d-b*c)) = 0 := by
  constructor <;> field_simp <;> ring

theorem symmetric_direction (s t x y z : ℝ) (h : x+y+z=0) :
    s*x+t*y+t*z = (s-t)*x := by
  linear_combination t*h

theorem coefficient (r t u v f : ℝ) (h : r * v - t * u ≠ 0)
    (a : r = f*t) (b : u = f*v) : False := by
  apply h
  rw [a,b]
  ring

theorem oscillator (A B C b k : ℝ) :
    (2*k*B)*C+A*(-2*k*b*B)-2*B*(k*(C-b*A))=0 := by ring

theorem estimate (a z e g : ℝ) (hz : z ≠ 0) (he : e ≠ 0)
    (hg : g ≠ 0) (ha : a*g*e^4=z^2) :
    (a*z+a^2)/z^2=z/(g*e^4)+(z/(g*e^4))^2 := by
  have q : a=z^2/(g*e^4) := by
    apply (eq_div_iff (mul_ne_zero hg (pow_ne_zero 4 he))).2
    rw [← mul_assoc,ha]
  rw [q]
  field_simp

theorem integrated_phase (a h e g R j K p : ℝ) (hh : h ≠ 0)
    (cal : 3*R=2*p*g) (vol : a*g*e^4=h) :
    a*(j*e^4*K*R)/h = 2*p*j*K/3 := by
  rw [show R = 2*p*g/3 by linarith]
  field_simp
  rw [← vol]
  ring

end WaveRead
#print axioms WaveRead.orthogonal
#print axioms WaveRead.response
#print axioms WaveRead.retune
#print axioms WaveRead.symmetric_direction
#print axioms WaveRead.coefficient
#print axioms WaveRead.oscillator
#print axioms WaveRead.estimate
#print axioms WaveRead.integrated_phase
