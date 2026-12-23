import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace VolumeRead
variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

theorem residual_identity (a₂ b ab u : X) (E : ℝ)
    (square : a₂ = (2*E) • b + u) :
    a₂ - ab - E • b = u - (ab - E • b) := by
  rw [square]
  module

omit [NormedSpace ℝ X] in
theorem residual_bound (r u b : X) (E D M : ℝ)
    (hp : 0 < E) (h1 : E*‖r‖ ≤ ‖u - b‖)
    (h2 : E*‖b‖ ≤ M) (h3 : ‖u‖ ≤ D) :
    ‖r‖ ≤ (D+M/E)/E := by
  have hb : ‖b‖ ≤ M/E := (le_div_iff₀ hp).mpr (by rwa [mul_comm])
  apply (le_div_iff₀ hp).mpr
  rw [mul_comm]
  exact h1.trans ((norm_sub_le _ _).trans (add_le_add h3 hb))

theorem blocked (P : X →ₗ[ℝ] X) (hc : ∀ v, ‖P v‖ ≤ ‖v‖)
    (u v : X) (hv : P v = 0) (ε : ℝ) (he : ‖u-v‖ ≤ ε) :
    ‖P u‖^2 ≤ ε^2 := by
  have h := (hc (u-v)).trans he
  rw [map_sub,hv,sub_zero] at h
  exact pow_le_pow_left₀ (norm_nonneg _) h 2

theorem combined (miss drop p q : ℝ) (hm : 0 ≤ miss) (hd : 0 ≤ drop)
    (hm' : miss ≤ p) (hd' : drop ≤ q) :
    1-(1-miss)*(1-drop) ≤ p+q := by
  nlinarith

theorem ray (v : ℝ) (h : 0 < v) : (-5:ℝ) + v*(9/v) = 4 := by
  rw [mul_div_cancel₀ _ h.ne']
  norm_num

theorem price (h Q L : ℝ) (p : 0 < h) (q : 0 < Q) (l : 0 < L) :
    Q^2*h^4/(h*(L*Q))=Q*h^3/L := by
  field_simp

end VolumeRead
#print axioms VolumeRead.residual_identity
#print axioms VolumeRead.residual_bound
#print axioms VolumeRead.blocked
#print axioms VolumeRead.combined
#print axioms VolumeRead.ray
#print axioms VolumeRead.price
