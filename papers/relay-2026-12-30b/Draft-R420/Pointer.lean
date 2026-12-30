import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pointer420

theorem trigger (r g h : ℝ) (hg : g ≠ 0) (hh : h ≠ 0) :
    -g * (-(g*r*h)) / (g^2*h) = r := by
  field_simp

theorem realReading (g r h : ℝ) (hg : g ≠ 0) :
    (g^2+r^2)*(g^2*h)/g^2 = (g^2+r^2)*h := by
  field_simp

theorem imaginaryReading (g w j : ℝ) (hg : g ≠ 0) :
    -w*(g*j)/g = -w*j := by
  field_simp

theorem resolvent (v a b : ℂ)
    (ha : a-v ≠ 0) (hb : b+v ≠ 0) (hab : a+b ≠ 0) :
    1/(a-v)*(1/(b+v)) = (1/(a-v)+1/(b+v))/(a+b) := by
  field_simp
  ring

theorem next (z a : ℂ) (r : ℕ) (hn : a+z ≠ 0) :
    z^(r+1)/(a+z) = z^r - a*(z^r/(a+z)) := by
  field_simp
  ring

theorem realTrigger (r l x y : ℝ) (hx : x ≠ 0) (h : r*x = -l*y) :
    r= -l*y/x := (eq_div_iff hx).2 h

theorem threshold (miss falseHit : ℝ)
    (h₁ : miss ≤ 0.001865) (h₂ : falseHit ≤ 0.000169) :
    2*max miss falseHit < 0.00374 := by
  rcases le_total miss falseHit with h | h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

end Pointer420

#print axioms Pointer420.trigger
#print axioms Pointer420.realReading
#print axioms Pointer420.imaginaryReading
#print axioms Pointer420.resolvent
#print axioms Pointer420.next
#print axioms Pointer420.realTrigger
#print axioms Pointer420.threshold
