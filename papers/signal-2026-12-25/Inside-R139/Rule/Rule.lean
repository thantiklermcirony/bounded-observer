import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Rule
noncomputable section

-- Canonical normalization, leading conversion measured in the mixed channel.
theorem fromWidth (m k mu amplitude D : ℝ)
    (r : m*k=2) (s : D=(m*amplitude)^2) :
    (mu*amplitude/(4*k))^2 = mu^2*D/64 := by
  have hk : k≠0 := by intro h; rw [h,mul_zero] at r; norm_num at r
  rw [s]
  field_simp
  linear_combination -16*mu^2*amplitude^2*(m*k+2)*r

theorem same (m k p mu amplitude : ℝ)
    (r : m*k=2) (h : m*p=4) :
    mu*amplitude/(4*k)=(2*mu)*amplitude/(4*p) := by
  have hm : m≠0 := by intro a; rw [a,zero_mul] at r; norm_num at r
  have he : p=2*k := by
    apply mul_left_cancel₀ hm
    linear_combination h-2*r
  rw [he]
  ring

-- This coefficient fixes the cubic part of the envelope equation.
theorem solvability (b d : ℝ) :
    3*d/4+2*b*(-b/16+b/96)=3*d/4-5*b^2/48 := by ring

theorem weak (m c amplitude D : ℝ)
    (h : m^2=8) (profile : c*amplitude^2= -2) (s : D=(m*amplitude)^2) :
    c*D= -16 := by
  rw [s,mul_pow,h]
  linear_combination 8*profile

theorem scale (F D g : ℝ) (budget : D=16/F^2) :
    (8*g)^2*D/64=(4*g/F)^2 := by
  rw [budget]
  ring

theorem threshold (g F : ℝ) (pos : 0<F) :
    (4*g/F<1/2 ↔ 8*g<F) ∧ (4*g/F=1/2 ↔ 8*g=F) ∧
    (1/2<4*g/F ↔ F<8*g) := by
  rw [div_lt_iff₀ pos,div_eq_iff pos.ne',lt_div_iff₀ pos]
  constructor
  · constructor <;> intro h <;> linarith
  constructor <;> constructor <;> intro h <;> linarith

end
end Rule

#print axioms Rule.fromWidth
#print axioms Rule.same
#print axioms Rule.solvability
#print axioms Rule.weak
#print axioms Rule.scale
#print axioms Rule.threshold
