import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Quality500

theorem erase (p : ℝ) : p/2*1^2 + p/2*(-1)^2 + (1-p)*0^2 = p := by
  ring

theorem flip (e : ℝ) :
    ((1-e)-e)^2/2+(e-(1-e))^2/2=(1-2*e)^2 := by
  ring

theorem split (n tau g : ℝ) (h : g^2=1/n+tau) :
    g^2-tau=1/n := by
  linarith

theorem accuracy (n g d : ℝ) (h : d^2 ≤ 2/n+64*g/27) :
    (d/2)^2 ≤ 1/(2*n)+16*g/27 := by
  rw [show 1/(2*n)=(1/n)/2 by rw [mul_comm (2:ℝ), div_mul_eq_div_div]]
  rw [show (2:ℝ)/n=2*(1/n) by ring] at h
  linarith

theorem coarse (a b x y : ℝ) (h : a+b=1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a*x+b*y)^2 ≤ a*x^2+b*y^2 := by
  have t : a*x^2+b*y^2-(a*x+b*y)^2 = a*b*(x-y)^2 := by
    rw [show b=1-a by linarith]
    ring
  linarith [mul_nonneg (mul_nonneg ha hb) (sq_nonneg (x-y))]

end Quality500

#print axioms Quality500.erase
#print axioms Quality500.flip
#print axioms Quality500.split
#print axioms Quality500.accuracy
#print axioms Quality500.coarse
