import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Detector450

variable {X : Type*} [NormedAddCommGroup X]

-- U is evolution, C the lab generator and H the centered private coupling.
theorem conservedBound (C H U : X → X) (x : X) (K : ℝ)
    (zero : C x = 0) (iso : ∀ y, ‖U y‖ = ‖y‖)
    (comm : C (U x) + H (U x) = U (C x + H x))
    (start : ‖H x‖ ≤ K) (finish : ‖H (U x)‖ ≤ K) :
    ‖C (U x)‖ ≤ 2*K := by
  have e := norm_sub_le (C (U x) + H (U x)) (H (U x))
  rw [add_sub_cancel_right, comm, zero, zero_add, iso] at e
  linarith

theorem departure (C H U Q : X → X) (x : X) (K a : ℝ)
    (zero : C x = 0) (iso : ∀ y, ‖U y‖ = ‖y‖)
    (comm : C (U x) + H (U x) = U (C x + H x))
    (start : ‖H x‖ ≤ K) (finish : ‖H (U x)‖ ≤ K)
    (gap : a * ‖Q (U x)‖ ≤ ‖C (U x)‖) (ha : 0 < a) :
    ‖Q (U x)‖^2 ≤ (2*K/a)^2 := by
  have h := conservedBound C H U x K zero iso comm start finish
  have b : ‖Q (U x)‖ ≤ 2*K/a := (le_div_iff₀ ha).mpr (by rw [mul_comm]; exact gap.trans h)
  exact pow_le_pow_left₀ (norm_nonneg _) b 2

-- s is the length of all full periods, L the integration interval and r the integral.
theorem periodBounds (L T s m r : ℝ) (hm : 0 < m)
    (left : s ≤ L) (right : L ≤ s+T)
    (full : s/m ≤ r) (ceil : r ≤ (s+T)/m) :
    |r - L/m| ≤ T/m := by
  apply abs_le.mpr
  have e : L/m ≤ s/m + T/m := by
    rw [← add_div]
    exact div_le_div_of_nonneg_right right hm.le
  have f := div_le_div_of_nonneg_right left hm.le
  rw [add_div] at ceil
  constructor <;> linarith

theorem accuracyCost (p q e a K : ℝ) (ha : 0 < a)
    (bound : q ≤ (2*K/a)^2) (accuracy : p - q ≤ e) :
    (p-e)*a^2 ≤ (2*K)^2 := by
  rw [div_pow] at bound
  exact (le_div_iff₀ (pow_pos ha 2)).mp (le_trans (by linarith : p-e ≤ q) bound)

-- Reservoir energies are measured above their lower bound.
theorem finiteSource (a q lab source₀ source₁ coupling₀ coupling₁ g : ℝ)
    (gap : a*q ≤ lab) (pos : 0 ≤ source₁)
    (hi : coupling₀ ≤ g) (lo : -g ≤ coupling₁)
    (conserve : source₀ + coupling₀ = lab + source₁ + coupling₁) :
    a*q ≤ source₀ + 2*g := by
  linarith

theorem noEvent (p gain changed W : ℝ)
    (hp : 0 ≤ p) (event : changed ≤ W) (mix : gain = (1-p)*0 + p*changed) :
    gain ≤ p*W := by
  rw [mix, mul_zero, zero_add]
  exact mul_le_mul_of_nonneg_left event hp

theorem reservoirFit (p q a source g e : ℝ) (ha : 0 ≤ a)
    (budget : a*q ≤ source + 2*g) (accuracy : p - q ≤ e) :
    a*(p-e) ≤ source + 2*g := by
  exact (mul_le_mul_of_nonneg_left (by linarith : p-e ≤ q) ha).trans budget

end Detector450

#print axioms Detector450.conservedBound
#print axioms Detector450.departure
#print axioms Detector450.periodBounds
#print axioms Detector450.accuracyCost
#print axioms Detector450.finiteSource
#print axioms Detector450.noEvent
#print axioms Detector450.reservoirFit
