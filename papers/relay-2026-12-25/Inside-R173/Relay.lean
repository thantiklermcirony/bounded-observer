import Motion
import Mathlib.Tactic.Abel
open Routes Shell Set
noncomputable section
namespace Relay

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
variable (C : Clock V)

-- The return signal is calibrated by its quadratic law.
theorem close {p r : Cov V} {v w : V} {ω t : ℝ}
    (ref : C.K r = ω • w) (loop : v + t • w = 0) :
    p + t • r = 0 ↔ C.K p = ω • v := by
  have e : C.K (p + t • r) = C.K p - ω • v := by
    rw [map_add, map_smul, ref, smul_comm t ω, eq_neg_of_add_eq_zero_right loop,
      smul_neg, sub_eq_add_neg]
  constructor
  · intro h
    apply sub_eq_zero.mp
    rw [← e,h,map_zero]
  · intro h
    have z : C.K (p+t • r) = 0 := by rw [e,h,sub_self]
    rw [← C.right (p+t • r),z,map_zero]

theorem bound {p r : Cov V} {v w : V} {ω t : ℝ}
    (ref : C.K r = ω • w) :
    ‖C.K p - ω • v‖ ≤ ‖C.K‖ * ‖p+t • r‖ + |ω| * ‖v+t • w‖ := by
  have e : C.K p - ω • v = C.K (p+t • r) - ω • (v+t • w) := by
    rw [map_add, map_smul, ref, smul_comm t ω, smul_add]
    abel
  rw [e,← Real.norm_eq_abs,← norm_smul ω (v+t • w)]
  exact (norm_sub_le _ _).trans (add_le_add (C.K.le_opNorm _) le_rfl)

theorem transfer (S : Set ℝ) (op : IsOpen S) (con : IsPreconnected S)
    (p r : ℝ → Cov V) (v w : ℝ → V) (E t : ℝ → ℝ) (q : ℝ → Cov V)
    (dp : ∀ u ∈ S, HasDerivAt p (q u) u)
    (de : ∀ u ∈ S, HasDerivAt E (q u (v u)) u)
    (ref : ∀ u ∈ S, C.K (r u) = E u • w u)
    (loop : ∀ u ∈ S, v u + t u • w u = 0)
    (flat : ∀ u ∈ S, p u + t u • r u = 0)
    {x y : ℝ} (hx : x ∈ S) (hy : y ∈ S) :
    E x ^ 2 - p x (C.K (p x)) = E y ^ 2 - p y (C.K (p y)) := by
  apply constant C S op con p E q v dp de _ hx hy
  exact fun u h => (close C (p := p u) (ref u h) (loop u h)).mp (flat u h)

-- Two independent Newtonian cycles constrain a common first-order interaction.
theorem movingPair (u v x y a b : ℝ) (ind : u*y-v*x ≠ 0)
    (first : (-1+8*b)*u+4*(a+b)*v = 0)
    (second : (-1+8*b)*x+4*(a+b)*y = 0) :
    a = -1/8 ∧ b = 1/8 := by
  have H : (-1+8*b)*(u*y-v*x) = 0 := by
    linear_combination y*first-v*second
  have K : 4*(a+b)*(u*y-v*x) = 0 := by
    linear_combination u*second-x*first
  have p := (mul_eq_zero.mp H).resolve_right ind
  have q := (mul_eq_zero.mp K).resolve_right ind
  constructor <;> linarith

end Relay
#print axioms Relay.close
#print axioms Relay.bound
#print axioms Relay.transfer
#print axioms Relay.movingPair
