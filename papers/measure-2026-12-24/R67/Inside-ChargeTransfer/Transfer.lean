import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

namespace MovingCharge
variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

theorem midpoint (P U V : X →ₗ[ℝ] X) (x : X)
    (a : ∀ z, ‖U z‖ ≤ ‖z‖) (b : ∀ z, ‖V z‖ ≤ ‖z‖)
    (c : U (P x)=V (P x)) :
    ‖U x - V x‖ ≤ 2*‖x-P x‖ := by
  have e : U x - V x = U (x-P x) - V (x-P x) := by
    rw [map_sub, map_sub, c]
    abel
  rw [e,two_mul]
  exact (norm_sub_le _ _).trans (add_le_add (a _) (b _))

theorem complete (F P : X →ₗ[ℝ] X) (u v : X) (a b c : ℝ)
    (hf : ∀ z, ‖F z‖ ≤ ‖z‖)
    (hu : ‖u-v‖ ≤ 2*a) (hv : ‖v-P v‖ ≤ b)
    (hp : ‖F (P v)‖ ≤ c) :
    ‖F u‖^2 ≤ (2*a+b+c)^2 := by
  have eq : F u = (F (u-v)+F (v-P v))+F (P v) := by
    rw [map_sub,map_sub]
    abel
  have h : ‖F u‖ ≤ 2*a+b+c := by
    rw [eq]
    exact (norm_add_le _ _).trans
      (add_le_add ((norm_add_le _ _).trans
        (add_le_add ((hf _).trans hu) ((hf _).trans hv))) hp)
  exact pow_le_pow_left₀ (norm_nonneg _) h 2

theorem charge_pair (l m n p s : ℝ) (h : l+m=n+p) :
    l*s+m*s=n*s+p*s := by rw [← add_mul,← add_mul,h]

theorem recoil (l r : ℝ) : 2*l-(l+r)=l-r := by ring

end MovingCharge
#print axioms MovingCharge.midpoint
#print axioms MovingCharge.complete
#print axioms MovingCharge.charge_pair
#print axioms MovingCharge.recoil
