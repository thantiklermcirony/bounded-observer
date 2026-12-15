import Mathlib
import BoundedObserver.Tactics
import BoundedObserver.Einstein

/-!
# The trichotomy

Capstone v2.1, Theorem 4. The family `u ⊕ v = (u + v) / (1 + κ u v)` has generator `1 - κ u²`.
For `κ > 0` it is bounded with two horizons (the Einstein law at `κ = 1`), for `κ = 0` it is flat
addition, and for `κ < 0` it is the addition law of the tangent, whose additive coordinate is an
angle.

Main results:

* `kadd_generator`: the generator of the family is `1 - κ u²`.
* `kadd_zero_curv`, `kadd_one`: flat addition at `κ = 0`, Einstein composition at `κ = 1`.
* `kadd_assoc`: the family is associative wherever its inner denominators do not vanish.
* `arctan_kadd_neg_one`: at `κ = -1` the arctangent is additive, as long as the angle does not wrap.
-/

open Real

noncomputable section

namespace BoundedObserver

/-- The one-parameter family of capstone Theorem 4. -/
def kadd (κ u v : ℝ) : ℝ := (u + v) / (1 + κ * u * v)

/-- `κ = 0` is flat addition, the parabolic boundary between the two other cases. -/
theorem kadd_zero_curv (u v : ℝ) : kadd 0 u v = u + v := by
  unfold kadd
  alg

/-- `κ = 1` is Einstein composition. -/
theorem kadd_one (u v : ℝ) : kadd 1 u v = eadd u v := by
  unfold kadd eadd
  rw [one_mul]

theorem kadd_comm (κ u v : ℝ) : kadd κ u v = kadd κ v u := by
  unfold kadd
  congr 1 <;> ring

/-- The generator of the family: the rate of change of `u ⊕ v` in `v`, at `v = 0`, is `1 - κ u²`.
It has two real zeros when `κ > 0`, none when `κ < 0`, and is constant when `κ = 0`. -/
theorem kadd_generator (κ u : ℝ) : HasDerivAt (fun v : ℝ => kadd κ u v) (1 - κ * u ^ 2) 0 := by
  have hn : HasDerivAt (fun v : ℝ => u + v) 1 0 := (hasDerivAt_id' (0 : ℝ)).const_add u
  have hd : HasDerivAt (fun v : ℝ => 1 + κ * u * v) (κ * u * 1) 0 :=
    ((hasDerivAt_id' (0 : ℝ)).const_mul (κ * u)).const_add 1
  have hne : (1 : ℝ) + κ * u * 0 ≠ 0 := by norm_num
  have h := hn.div hd hne
  have e : (1 * (1 + κ * u * 0) - (u + 0) * (κ * u * 1)) / (1 + κ * u * 0) ^ 2 =
      1 - κ * u ^ 2 := by
    alg
  exact h.congr_deriv e

theorem kadd_kadd_left {κ u v w : ℝ} (h1 : 1 + κ * u * v ≠ 0) :
    kadd κ (kadd κ u v) w =
      (u + v + w + κ * u * v * w) / (1 + κ * (u * v + v * w + u * w)) := by
  unfold kadd
  have c : (u + v) / (1 + κ * u * v) * (1 + κ * u * v) = u + v := div_mul_cancel₀ _ h1
  have e : 1 + κ * ((u + v) / (1 + κ * u * v)) * w =
      (1 + κ * (u * v + v * w + u * w)) / (1 + κ * u * v) := by
    rw [eq_div_iff h1]
    linear_combination (κ * w) * c
  have e2 : (u + v) / (1 + κ * u * v) + w =
      (u + v + w + κ * u * v * w) / (1 + κ * u * v) := by
    rw [eq_div_iff h1]
    linear_combination c
  rw [e2, e]
  exact div_div_div_cancel_right₀ h1 _ _

theorem kadd_kadd_right {κ u v w : ℝ} (h2 : 1 + κ * v * w ≠ 0) :
    kadd κ u (kadd κ v w) =
      (u + v + w + κ * u * v * w) / (1 + κ * (u * v + v * w + u * w)) := by
  unfold kadd
  have c : (v + w) / (1 + κ * v * w) * (1 + κ * v * w) = v + w := div_mul_cancel₀ _ h2
  have e : 1 + κ * u * ((v + w) / (1 + κ * v * w)) =
      (1 + κ * (u * v + v * w + u * w)) / (1 + κ * v * w) := by
    rw [eq_div_iff h2]
    linear_combination (κ * u) * c
  have e2 : u + (v + w) / (1 + κ * v * w) =
      (u + v + w + κ * u * v * w) / (1 + κ * v * w) := by
    rw [eq_div_iff h2]
    linear_combination c
  rw [e2, e]
  exact div_div_div_cancel_right₀ h2 _ _

/-- Grouping does not matter, for every `κ`, wherever the two inner denominators do not vanish. -/
theorem kadd_assoc {κ u v w : ℝ} (h1 : 1 + κ * u * v ≠ 0) (h2 : 1 + κ * v * w ≠ 0) :
    kadd κ (kadd κ u v) w = kadd κ u (kadd κ v w) := by
  rw [kadd_kadd_left h1, kadd_kadd_right h2]

/-- The elliptic case. At `κ = -1` the law is the addition law of the tangent, and its additive
coordinate is the angle `arctan`, as long as the two angles together stay below a quarter turn in
the sense `u v < 1`. -/
theorem arctan_kadd_neg_one {u v : ℝ} (h : u * v < 1) :
    arctan (kadd (-1) u v) = arctan u + arctan v := by
  have e : kadd (-1) u v = (u + v) / (1 - u * v) := by
    unfold kadd
    rw [show (1 : ℝ) + -1 * u * v = 1 - u * v by ring]
  rw [e, arctan_add h]

end BoundedObserver
