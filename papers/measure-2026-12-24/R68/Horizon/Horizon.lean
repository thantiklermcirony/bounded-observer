import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ClockHorizon

/-- Cancelling the common energy from the two speeds per unit log scale. -/
theorem rate_ratio (eta x a h P e : ℝ)
    (h₁ : eta * e = h * a^2) (h₂ : x * e = P) :
    eta * P = h * a^2 * x := by
  rw [← h₂, ← h₁]
  ring

/-- Elimination of the end-of-preparation radius from the causal bound. -/
theorem min_scale (a X : ℝ) (ha : 0 ≤ a) (h : X^2 ≤ a^2) : X ≤ a := by
  nlinarith

theorem load_monotone (X a J M : ℝ) (hx : 0 ≤ X) (hxa : X ≤ a)
    (hj : 0 ≤ J) (hm : 0 ≤ M) :
    2*J*X^2 + 2*M*X^3 ≤ 2*J*a^2 + 2*M*a^3 :=
  add_le_add (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxa 2) (by positivity))
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hx hxa 3) (by positivity))

/-- With one unit consumed, seven further units have at most eight ticks. -/
theorem deadline_load (B e a J M : ℝ) (he : 0 < e)
    (sq : e^2 = B^2 + 2*J*a^2 + 2*M*a^3) (time : 7 * e ≤ 8 * B) :
    49*(2*J*a^2 + 2*M*a^3) ≤ 15*B^2 := by
  have hs := pow_le_pow_left₀ (by positivity) time 2
  nlinarith

/-- This algebraic obstruction does not require the launch scale. -/
theorem joint_budget (B e a X J M : ℝ)
    (he : 0 < e) (ha : 0 ≤ a) (hx : 0 ≤ X)
    (hj : 0 ≤ J) (hm : 0 ≤ M) (causal : X^2 ≤ a^2)
    (sq : e^2 = B^2 + 2*J*a^2 + 2*M*a^3) (time : 7 * e ≤ 8 * B) :
    49*(2*J*X^2 + 2*M*X^3) ≤ 15*B^2 := by
  have bound := deadline_load B e a J M he sq time
  have mono := load_monotone X a J M hx (min_scale a X ha causal) hj hm
  linarith

/-- Necessary remaining time when the dust and radiation alone drive expansion. -/
theorem future_budget (h w P X a J M : ℝ)
    (ha : 0 ≤ a) (hx : 0 ≤ X) (hj : 0 ≤ J) (hm : 0 ≤ M)
    (causal : X^2 ≤ a^2) (sq : w^2 = 2*J*a^2+2*M*a^3)
    (future : (7*h*w)^2 ≤ 6*P^2) :
    49*h^2*(2*J*X^2+2*M*X^3) ≤ 6*P^2 := by
  have mono := load_monotone X a J M hx (min_scale a X ha causal) hj hm
  apply le_trans (mul_le_mul_of_nonneg_left mono (show 0 ≤ 49*h^2 by positivity))
  rw [← sq, show 49*h^2*w^2=(7*h*w)^2 by ring]
  exact future

theorem enough_time (B e : ℝ) (hb : 0 < B)
    (load : 289*(e^2 - B^2) ≤ 35*B^2) : 17 * e ≤ 18 * B := by
  nlinarith

/-- Even a prearranged input needs a late causal return for a new remote datum. -/
theorem late_return (B e L L₀ : ℝ) (he : 0 < e)
    (hL : L ≤ L₀) (sq : e^2 = B^2 + L₀) (time : 8 * e ≤ 9 * B) :
    64*L ≤ 17*B^2 := by
  have hs := pow_le_pow_left₀ (by positivity) time 2
  nlinarith

theorem return_margin (x : ℝ) (h : 17 ≤ 2*x) :
    9 ≤ 24*(x-65/8) := by linarith

/-- Each unknown factor is small at launch momentum at least 32 times Q. -/
theorem robust_speed (v n d : ℝ) (hv : 0 ≤ v)
    (hn : |n-1| ≤ 1/512) (hd : |d-1| ≤ 1/1024)
    (sq : v^2*d = n) :
    255/256 ≤ v ∧ v ≤ 257/256 := by
  have h₁ := abs_le.mp hn
  have h₂ := abs_le.mp hd
  have dh : 0 < d := by linarith
  have lo : (255/256:ℝ)^2 ≤ v^2 := by
    apply le_of_mul_le_mul_right _ dh
    rw [sq]
    linarith
  have hi : v^2 ≤ (257/256:ℝ)^2 := by
    apply le_of_mul_le_mul_right _ dh
    rw [sq]
    linarith
  constructor <;> nlinarith

theorem launch_guard (x y₀ delta : ℝ) (hx : x ≤ 7/8)
    (initial : y₀ ≤ -4+1/16) (drift : delta ≤ 1/16) :
    y₀ + x + delta ≤ -3 := by linarith

theorem return_guard (x y₀ delta : ℝ) (hx : 65/8 ≤ x)
    (initial : -5-1/16 ≤ y₀) (drift : -1/16 ≤ delta) :
    3 ≤ y₀ + x + delta := by linarith

/-- The packet's first-order generator scales uniformly as the volume evolves. -/
theorem first_order (e e₀ w w₀ v v₀ d : ℝ)
    (speed : e*v = e₀*v₀) (potential : e*w = e₀*w₀) :
    e*(v*d + w) = e₀*(v₀*d + w₀) := by
  rw [mul_add, mul_add, ← mul_assoc, ← mul_assoc, speed, potential]

end ClockHorizon

#print axioms ClockHorizon.rate_ratio
#print axioms ClockHorizon.min_scale
#print axioms ClockHorizon.load_monotone
#print axioms ClockHorizon.deadline_load
#print axioms ClockHorizon.joint_budget
#print axioms ClockHorizon.future_budget
#print axioms ClockHorizon.enough_time
#print axioms ClockHorizon.late_return
#print axioms ClockHorizon.return_margin
#print axioms ClockHorizon.robust_speed
#print axioms ClockHorizon.launch_guard
#print axioms ClockHorizon.return_guard
#print axioms ClockHorizon.first_order
