import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic part of the binary readout bound. The inputs expressing
   purification and the measurement bound are supplied in Transfer.md. -/
namespace ShapeReadout

theorem bias (p overlap advantage : ℝ) (h : 2*p ≤ 1)
    (ho : 1-2*p ≤ overlap)
    (hd : advantage^2 + overlap^2 ≤ 1) :
    advantage^2 ≤ 4*p*(1-p) := by
  have pos : 0 ≤ overlap+(1-2*p) := by linarith
  have inc : 0 ≤ overlap-(1-2*p) := by linarith
  have gap := mul_nonneg inc pos
  nlinarith

theorem perfect_cost (p overlap : ℝ) (ho : 1-2*p ≤ overlap)
    (hd : (1:ℝ)^2 + overlap^2 ≤ 1) :
    12 ≤ 24*p := by
  nlinarith [sq_nonneg overlap]

theorem exchange_gap (g degree : ℝ) (hg : 0 ≤ g) (hd : g*degree < 24)
    (cost hops excitations : ℝ)
    (hc : 24*excitations ≤ cost) (ht : hops ≤ degree*excitations)
    (he : 1 ≤ excitations) :
    0 < cost - g*hops := by
  have h1 := mul_le_mul_of_nonneg_left ht hg
  have h2 := mul_pos (sub_pos.mpr hd) (show 0 < excitations by linarith)
  nlinarith

end ShapeReadout

#print axioms ShapeReadout.bias
#print axioms ShapeReadout.perfect_cost
#print axioms ShapeReadout.exchange_gap
