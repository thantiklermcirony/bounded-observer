import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
Algebra for comoving dust and two radar protocols. The geometric identities,
null propagation and regularity estimates are in the accompanying paper.
-/
noncomputable section
namespace DustSampler

theorem trace_density {trQ ρ trE H : ℝ} (ham : trQ + 2*ρ = 6*H^2)
    (gauss : trE = 6*H^2 - trQ - 3*ρ/2) : trE = ρ/2 := by
  linarith

theorem trace_subtraction {ρ trE H q E metric : ℝ} (read : trE = ρ/2)
    (gauss : E = 2*H^2*metric - q - (ρ/2)*metric) :
    (2*H^2-trE)*metric - E = q := by
  rw [read, gauss]
  ring

theorem directional_error {a b c e : ℝ}
    (ha : |a| ≤ e) (hb : |b| ≤ e) (hc : |c| ≤ e) :
    |c - (a+b)/2| ≤ 2*e := by
  rw [abs_le] at *
  constructor <;> linarith

def flight (E d r : ℝ) := r + r^2/2 + (1-E)*r^3/6 + d*r^4

theorem echo_cancel {r : ℝ} (hr : 0 < r) (E d : ℝ) :
    1 - 3 * (16 * flight E d r - flight E d (2*r) - 14*r - 6*r^2)/(4*r^3) = E := by
  unfold flight
  field_simp
  ring

theorem echo_error {r : ℝ} (hr : 0 < r) (δ B : ℝ) :
    3*(16*(δ+B*r^5/120)+(δ+B*(2*r)^5/120))/(4*r^3)
       = 51*δ/(4*r^3) + 3*B*r^2/10 := by
  field_simp
  ring

theorem warped_spatial {a v d ρ acc : ℝ} (ha : 0 < a)
    (speed : v^2 = d + ρ/(3*a)) (accel : acc = -ρ/(6*a^2)) :
    a * acc + 2*v^2 - ρ/(2*a) = 2*d := by
  rw [speed, accel]
  field_simp
  ring

theorem first_integral {u C S : ℝ} (hu : 0 < u) (hyp : C^2-S^2 = 1) :
    (C+u*S)^2 - u^2*(C+S/u)^2 = 1-u^2 := by
  calc
    _ = (1-u^2)*(C^2-S^2) := by field_simp; ring
    _ = _ := by rw [hyp, mul_one]

theorem signed_margin {realValue prediction δ : ℝ}
    (err : |prediction-realValue| ≤ 217*δ) (gap : 434*δ < |realValue|) :
    (prediction > 217*δ ∧ 0 < realValue) ∨
    (prediction < -217*δ ∧ realValue < 0) := by
  rw [abs_le] at err
  rcases lt_or_ge realValue 0 with h | h
  · rw [abs_of_neg h] at gap
    right
    constructor <;> linarith
  · rw [abs_of_nonneg h] at gap
    left
    constructor <;> linarith

#print axioms trace_density
#print axioms trace_subtraction
#print axioms directional_error
#print axioms echo_cancel
#print axioms echo_error
#print axioms warped_spatial
#print axioms first_integral
#print axioms signed_margin
end DustSampler
