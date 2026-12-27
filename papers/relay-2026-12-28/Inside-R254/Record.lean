import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record254
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


theorem reversal (a b c d e f : ℝ) :
    a+b+f = d+e+c ↔ (a-d)/2+(b-e)/2=(c-f)/2 := by
  constructor <;> intro h <;> linarith

theorem echo_ratio (t₁ t₂ s b : ℝ) (pos : 0<t₁) (slow : b<1)
    (h : s-t₁=b*s) (k : t₂-s=b*s) :
    t₂/t₁=(1+b)/(1-b) := by
  rw [div_eq_div_iff pos.ne' (sub_pos.mpr slow).ne']
  linear_combination (1+b)*h+(1-b)*k

theorem small_echo (b : ℝ) (h : b<1) :
    (1+b)/(1-b)≤11/9 ↔ b≤1/10 := by
  rw [div_le_iff₀ (sub_pos.mpr h)]
  constructor <;> intro t <;> linarith

theorem reversal_preserves (t p q : ℝ) :
    q ≤ t - 2*((p-q)/2) ↔ p ≤ t := by
  constructor <;> intro h <;> linarith

theorem boost_coefficients (b : ℝ) (h : b^2≠1) :
    ((1+b^2)/(1-b^2))^2 - (2*b/(1-b^2))^2 = 1 := by
  have u : 1-b^2 ≠ 0 := sub_ne_zero.mpr h.symm
  field_simp
  ring

theorem compose_two_reflections (b t x : ℝ) (h : b^2≠1) :
    t + 2*(b/(1-b^2))*(x+b*t) =
      ((1+b^2)/(1-b^2))*t+(2*b/(1-b^2))*x := by
  have u : 1-b^2 ≠ 0 := sub_ne_zero.mpr h.symm
  field_simp
  ring

theorem time_space_invariant (c s t x : ℝ) (h : c^2-s^2=1) :
    (c*t+s*x)^2-(s*t+c*x)^2=t^2-x^2 := by
  linear_combination (t^2-x^2)*h

theorem block_complement (a b : ℝ) (ha : |a|<1) (hb : |b|<1) :
    0<1-a*b := by
  have k : |a| * |b| ≤ |a| * 1 := mul_le_mul_of_nonneg_left hb.le (abs_nonneg a)
  rw [← abs_mul] at k
  linarith [le_abs_self (a*b)]

theorem shrink (x y : ℝ) (pos : 0<x)
    (step : y≤2*(2/9)*(11/9)*(9/7)*x) :
    y≤(44/63)*x ∧ y<x := by constructor <;> linarith

theorem line_stays (p : ℝ) (h : p≤2*(2/9)) : p<1 := by linarith

theorem time_trace (a r : ℝ) (det : a+r=0) (area : r=2*a) :
    a=0 ∧ r=0 := by constructor <;> linarith

theorem rotation_square (a b c d : ℝ) (tr : a+d=0) :
    a*a+b*c= -(a*d-b*c) ∧ a*b+b*d=0 ∧
    c*a+d*c=0 ∧ c*b+d*d= -(a*d-b*c) := by
  have h : d= -a := by linarith
  rw [h]
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem tilt_square (F : ℝ → ℝ) (p : ℝ)
    (held : ∀ s : ℝ, F s - (p+s)^2 = F 0 - p^2) (a : ℝ) :
    F a = F 0 + 2*a*p + a^2 := by
  linarith [held a]

theorem symmetric_reading (p q k a b z : ℝ)
    (h : z=k+a+b+2*p) (g : z=k+b+a+2*q) : p=q := by linarith

theorem three_space (F : ℝ → ℝ → ℝ → ℝ) (p q r k : ℝ)
    (one : ∀ a b c : ℝ, F a b c=F 0 b c + 2*a*(p*b+q*c)+a^2)
    (two : ∀ b c : ℝ, F 0 b c=F 0 0 c+2*b*(r*c)+b^2)
    (line : ∀ c : ℝ, F 0 0 c=k*c^2) (a b c : ℝ) :
    F a b c=a^2+b^2+k*c^2+2*p*a*b+2*q*a*c+2*r*b*c := by
  rw [one a b c,two b c,line]
  ring

theorem mixed_tie (u v w z : ℝ) :
    u+z=w+v ↔ (u-v)/2=(w-z)/2 := by
  constructor <;> intro h <;> linarith

theorem transverse_reading (a r x y : ℝ) (ne : r≠0)
    (echo : a+r^2*x=a+r^2*y) : x=y := by
  exact mul_left_cancel₀ (pow_ne_zero 2 ne) (add_left_cancel echo)

theorem swapped_ratio (d b r : ℝ) (slow : 0<1-b^2*r)
    (defect : d=b*(r-1)/(1-b^2*r)) (ne : b+d*b^2≠0) :
    r=(b+d)/(b+d*b^2) := by
  rw [eq_div_iff ne]
  rw [eq_div_iff slow.ne'] at defect
  linear_combination -defect

theorem secant (t s b : ℝ) (hb : 0<b) (h : 0<t+s) :
    (t^2/2-s^2/2)/(b*(t+s))-b*((t-s)/2) =
      (1-b^2)/b*((t-s)/2) := by
  field_simp
  ring

theorem interpolation_error (s x : ℝ) :
    x*(s-x)/2 ≤ s^2/8 := by nlinarith [sq_nonneg (2*x-s)]

theorem axis_agreement (b x y : ℝ) (nb : b≠0)
    (dx : 1-b^2*x≠0) (dy : 1-b^2*y≠0)
    (same : b*x/(1-b^2*x) = b*y/(1-b^2*y)) : x=y := by
  rw [div_eq_div_iff dx dy] at same
  apply mul_left_cancel₀ nb
  linear_combination same

theorem pure_and_mixed (a b c d : ℝ) (pure : a+b=c+d) (mixed : a+d=c+b) :
    a=c ∧ b=d := by constructor <;> linarith

theorem duration_error (x y f b : ℝ) (toB : y≤x+f) (toA : x≤y+b) :
    -b≤y-x ∧ y-x≤f := by constructor <;> linarith

theorem residue_shift (x y t s b L : ℝ) (speed : 0<b) (pos : 0<t+s)
    (step : y-x=b*(t+s)) :
    (t^2/2-s^2/2)-(y-x)*(L+b*(t-s)/2) =
    (y-x)*((1-b^2)/b*((t-s)/2)-L) := by
  rw [step]
  have k := secant t s b speed pos
  have h : b*(t+s)≠0 := (mul_pos speed pos).ne'
  rw [← k]
  field_simp
  ring

end

#print axioms reversal
#print axioms echo_ratio
#print axioms small_echo
#print axioms reversal_preserves
#print axioms boost_coefficients
#print axioms compose_two_reflections
#print axioms time_space_invariant
#print axioms block_complement
#print axioms shrink
#print axioms line_stays
#print axioms time_trace
#print axioms rotation_square
#print axioms tilt_square
#print axioms symmetric_reading
#print axioms three_space
#print axioms mixed_tie
#print axioms transverse_reading
#print axioms swapped_ratio
#print axioms secant
#print axioms interpolation_error
#print axioms axis_agreement
#print axioms pure_and_mixed
#print axioms duration_error
#print axioms residue_shift
end Record254
