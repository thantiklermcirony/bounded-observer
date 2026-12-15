import Mathlib
import RescueWindow
import BoundedObserver.Tactics
import BoundedObserver.Einstein

/-!
# One flow on both sides of the edge

This file joins the composition law to the tipping-point normal form `dx/dt = M (μ - x²)` of
`RescueWindow.lean` (capstone v2.1, Section 3.3, "a parameter can carry a system through the
trichotomy").

On the viable side, `μ = c² > 0`, the two equilibria `-c` and `c` are the two horizons of a
two-horizon law with ceiling `c`, and the flow is uniform motion in its rapidity, at the rate
`M c`. The return rate of `RescueWindow.lean` is twice that rate. On the failing side the same
quantity sets the rate at which the passage angle is swept, so the passage time is the passage
angle divided by half the return rate at the mirrored depth.

Main results:

* `flow_is_translation`: on the viable side the normal form is uniform motion in rapidity.
* `returnRate_eq_two_mul`: the return rate is twice the rapidity rate.
* `one_clock`: passage time = passage angle / (half the mirrored return rate).

Everything here is conditional on the normal form. Nothing here says that a cell, or any other
system, obeys it.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- Rapidity for a two-horizon law with ceiling `c` (horizons at `-c` and `c`). -/
def rapc (c x : ℝ) : ℝ := (log (c + x) - log (c - x)) / 2

/-- With ceiling 1 this is the rapidity of the Einstein law. -/
theorem rapc_one (x : ℝ) : rapc 1 x = rap x := rfl

/-- On the viable side the normal form is uniform motion in rapidity. If `dx/dt = M (c² - x²)` at
time `t`, and `x t` lies strictly between the equilibria `-c` and `c`, then the rapidity of `x`
changes at the constant rate `M c`. -/
theorem flow_is_translation {x : ℝ → ℝ} {M c t : ℝ} (h1 : -c < x t) (h2 : x t < c)
    (hx : HasDerivAt x (M * (c ^ 2 - x t ^ 2)) t) :
    HasDerivAt (fun s => rapc c (x s)) (M * c) t := by
  have p1 : c + x t ≠ 0 := (by linarith : (0 : ℝ) < c + x t).ne'
  have p2 : c - x t ≠ 0 := (by linarith : (0 : ℝ) < c - x t).ne'
  have d1 : HasDerivAt (fun s => log (c + x s)) (M * (c ^ 2 - x t ^ 2) / (c + x t)) t :=
    (hx.const_add c).log p1
  have d2 : HasDerivAt (fun s => log (c - x s)) (-(M * (c ^ 2 - x t ^ 2)) / (c - x t)) t :=
    (hx.const_sub c).log p2
  have d := (d1.sub d2).div_const 2
  have e : (M * (c ^ 2 - x t ^ 2) / (c + x t) - -(M * (c ^ 2 - x t ^ 2)) / (c - x t)) / 2 =
      M * c := by
    alg
  exact d.congr_deriv e

/-- The return rate at viable-side depth `c²` is twice the rapidity rate `M c`. -/
theorem returnRate_eq_two_mul {M c : ℝ} (hc : 0 ≤ c) :
    RescueWindow.returnRate M (c ^ 2) = 2 * (M * c) := by
  unfold RescueWindow.returnRate
  rw [sqrt_sq hc]
  ring

/-- One clock on both sides. The passage time at failing-side depth `a` is the passage angle
divided by half the return rate at the mirrored viable-side depth `a`. -/
theorem one_clock (M A B a : ℝ) :
    RescueWindow.passageTime M A B a =
      RescueWindow.passageAngle A B a / (RescueWindow.returnRate M a / 2) := by
  unfold RescueWindow.passageTime RescueWindow.returnRate
  congr 1
  ring

end BoundedObserver
