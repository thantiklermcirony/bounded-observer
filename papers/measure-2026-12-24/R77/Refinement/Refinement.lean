import Relay
import Mathlib.Tactic.FieldSimp
open Complex Orientation

namespace Refinement
-- Denominators of the imported rule (unit phase strength).
theorem unitForward (t : ℂ) :
    1-t*coeff 1 (-1)=1+I*t := by unfold coeff; ring

theorem unitBackward (t : ℂ) :
    1-t*coeff (-1) 1=1-I*t := by unfold coeff;ring

theorem idleBoth (t : ℂ) :
    (1-t*coeff 1 1)*(1-t*coeff (-1) (-1))=1-t^2 := by
  rw [commutingValue,commutingValue];ring

-- Eliminate the two flagged configurations. The numerator contains the
-- inverse reverse hop, not the forward hop.
theorem eliminate (s t w k : ℂ) (dk : k*(1-I*s)=1)
    (wt : w*(1-t^2)=1) : (w/k)*(1-t^2)=1-I*s := by
  have hk : k≠0 := by intro e;rw [e,zero_mul] at dk;exact zero_ne_one dk
  rw [div_mul_eq_mul_div,wt]
  exact (div_eq_iff hk).mpr (by rw [mul_comm,dk])

theorem defect (s t : ℂ) :
    (1+I*s)*(1-I*s)-(1-t^2) = s^2+t^2 := by
  rw [Meter.scalarCross]; ring

theorem equalOnlyAtZero (s t : ℝ)
    (h : (1+I*(s:ℂ))*(1-I*(s:ℂ))=1-(t:ℂ)^2) : s=0 ∧ t=0 := by
  have k := defect (s:ℂ) (t:ℂ)
  rw [h,sub_self] at k
  have kr := congrArg Complex.re k
  simp [pow_two] at kr
  constructor <;> nlinarith [sq_nonneg s,sq_nonneg t]

theorem ratio (s t d a : ℝ) (direct : d*(1+s^2)=1)
    (micro : a*(1-t^2)^2=1+s^2) : a*(1-t^2)^2=d*(1+s^2)^2 := by
  rw [micro,sq (1+s^2),← mul_assoc,direct,one_mul]

theorem half : (1+(1/2:ℝ)^2)/(1-(1/2:ℝ)^2)^2=20/9 := by norm_num

theorem invariant (l r a b : ℂ) (hn : b ≠ 0) :
    l*r/b=a ↔ l*r=a*b := by exact div_eq_iff hn

theorem twoForm (z : ℝ) :
    (2*z^2-1)*(5-3*z)-(5*z-3) = -2*(z-1)^2*(3*z+1) := by ring

theorem oddsMismatch (z : ℝ) (hz : z<1) (lo : -1/3<z) :
    (2*z^2-1)*(5-3*z)<5*z-3 := by
  rw [← sub_neg,twoForm]
  have h : 0<(z-1)^2 := sq_pos_of_ne_zero (by linarith)
  have g : 0<3*z+1 := by linarith
  exact mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by norm_num) h) g

theorem phaseAtFifth : 2*(3/5:ℝ)^2-1= -7/25 := by norm_num

#print axioms unitForward
#print axioms unitBackward
#print axioms idleBoth
#print axioms eliminate
#print axioms defect
#print axioms equalOnlyAtZero
#print axioms ratio
#print axioms half
#print axioms invariant
#print axioms twoForm
#print axioms oddsMismatch
#print axioms phaseAtFifth
end Refinement
