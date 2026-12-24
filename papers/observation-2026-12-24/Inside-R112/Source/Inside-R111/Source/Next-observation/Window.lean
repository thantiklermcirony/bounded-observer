import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- The differential equation and interval enclosures are hypotheses. -/
namespace BOWindow
theorem rate (A R Rd Bp Bpp k H : ℝ)
    (ha : 0 < A)
    (h : Bpp + R * Bp/A - Rd/(2*A) = k * H) :
    R * Bp + A * Bpp - Rd/2 = k*A*H := by
  field_simp at h
  linarith

theorem equal_history (early late gain offset : ℝ) (h : early=late) :
    (gain*late+offset)-(gain*early+offset)=0 := by
  rw [h,sub_self]

theorem separate (early late g bias p q : ℝ)
    (hg : 0.8 ≤ g) (h : 0.0004 < late-early)
    (hp : |p| ≤ 0.000075) (hq : |q| ≤ 0.000075) :
    0.00017 < (g*late+bias+p)-(g*early+bias+q) := by
  have pos : 0 < late - early := by linarith
  have hh := mul_le_mul_of_nonneg_right hg pos.le
  have hlo := (abs_le.mp hp).1
  have hhi := (abs_le.mp hq).2
  linarith

theorem quiet (p q : ℝ) (hp : |p| ≤ 0.000075) (hq : |q| ≤ 0.000075) :
    |p-q| ≤ 0.00015 := by
  rw [abs_le] at *
  constructor <;> linarith
end BOWindow

#print axioms BOWindow.rate
#print axioms BOWindow.equal_history
#print axioms BOWindow.separate
#print axioms BOWindow.quiet
