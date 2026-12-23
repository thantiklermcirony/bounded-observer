import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace LocalWave

theorem traceEquation (t st sx ux ut r : ℝ) (ht : 0<t)
    (time : st=1/(4*t)+t*r^2*(ux^2+ut^2)/2)
    (space : sx=t*r^2*ux*ut) :
    2*st/t+1/(2*t^2)=1/t^2+r^2*(ux^2+ut^2) ∧ sx/t=r^2*ux*ut := by
  rw [time,space]
  constructor <;> field_simp
  ring

theorem constraintCompatibility (t x u ut ux xx : ℝ)
    (wave : t*ut+u=t*xx) :
    t*(u*ux+x*xx)=u*x+t*(ut*x+u*ux) := by
  linear_combination -x * wave

theorem slopeBudget (t st y z : ℝ) (ht : 0<t)
    (h : st=1/(4*t)+t*(y^2+z^2)/2) :
    1/(4*t) ≤ st := by
  rw [h]
  have h2 : 0 ≤ t*(y^2+z^2) := mul_nonneg ht.le (by nlinarith)
  linarith

theorem signs (s a b : ℝ) :
    s+((-a)^2+(-b)^2)=s+(a^2+b^2) ∧ (-a)*(-b)=a*b := by
  constructor <;> ring

theorem localEnergy (u v ut ux vx t : ℝ) (wave : t*ut+u=t*vx) :
    t*(u*ut+v*ux-(ux*v+u*vx))= -u^2 := by
  linear_combination u*wave

theorem coneLoss (u v : ℝ) :
    -(u^2+v^2)/2 ≤ u*v ∧ u*v ≤ (u^2+v^2)/2 := by
  constructor <;> nlinarith [sq_nonneg (u+v),sq_nonneg (u-v)]

theorem modeIdentity (t f u a k : ℝ) (ht : 0<t)
    (wave : a= -u/t-k*f) :
    a+u/t-f/(4*t^2)+(k+1/(4*t^2))*f=0 := by
  rw [wave]
  field_simp
  ring

theorem modeDissipation (u v a c d : ℝ) (wave : a= -c*u) :
    2*v*a+d*u^2+2*c*u*v=d*u^2 := by
  rw [wave]
  ring

theorem pulseError (p x t C : ℝ) (ht : 0<t)
    (htail : x^2*t ≤ C^2) (hprob : p≤x^2/64) :
    p≤C^2/(64*t) := by
  apply (le_div_iff₀ (by positivity : 0<64*t)).mpr
  nlinarith [mul_le_mul_of_nonneg_right hprob ht.le]

end LocalWave

#print axioms LocalWave.traceEquation
#print axioms LocalWave.constraintCompatibility
#print axioms LocalWave.slopeBudget
#print axioms LocalWave.signs
#print axioms LocalWave.localEnergy
#print axioms LocalWave.coneLoss
#print axioms LocalWave.modeIdentity
#print axioms LocalWave.modeDissipation
#print axioms LocalWave.pulseError
