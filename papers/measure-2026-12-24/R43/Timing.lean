import Mathlib
namespace Timing
-- Express the two lines without imposing the resonant setting.
theorem lines (a b q : ℝ) : Real.sin a * Real.cos b - q * Real.cos a * Real.sin b =
    ((1-q)/2)*Real.sin (b+a) - ((1+q)/2)*Real.sin (b-a) := by
  rw [Real.sin_add,Real.sin_sub]
  ring
theorem population (R g p : ℝ) (hR : 0 < R) (h : p*(g-R)+(1-p)*(g+R)=0) :
    p = (1+g/R)/2 := by
  have ne : R ≠ 0 := hR.ne'
  field_simp
  linarith
theorem decision (p : ℝ) : (1+(p^2+(1-p)^2)/2)/2 =
    1-((p^2+2*p*(1-p))+((1-p)^2+2*p*(1-p)))/4 := by ring
theorem change (p : ℝ) : (1+(p^2+(1-p)^2)/2)/2 ≥ p^2 ↔
    2*p^2+2*p ≤ 3 := by constructor <;> intro h <;> linarith
theorem resonance : ((1+(((3:ℝ)/4)^2+(1-3/4)^2)/2)/2)=21/32 := by norm_num

end Timing
#print axioms Timing.lines
#print axioms Timing.population
#print axioms Timing.decision
#print axioms Timing.change
#print axioms Timing.resonance
