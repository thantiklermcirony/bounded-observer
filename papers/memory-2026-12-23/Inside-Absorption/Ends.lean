import Mathlib
noncomputable section
open Module
open scoped InnerProductSpace
namespace Ends

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
abbrev Op (V : Type*) [NormedAddCommGroup V] [InnerProductSpace ℂ V] := Module.End ℂ V

/-- Real polynomial of the hand sending the inlet to the exit.
Here adjoin is the polynomial algebra. -/
theorem move {G M B : Op V} (member : B ∈ Algebra.adjoin ℂ ({G} : Set (Op V)))
    (h : Commute M G) : Commute M B := by
  induction member using Algebra.adjoin_induction with
  | mem x hx => rw [Set.mem_singleton_iff.mp hx]; exact h
  | algebraMap r => exact Algebra.commute_algebraMap_right r M
  | add _ _ _ _ a b => exact a.add_right b
  | mul _ _ _ _ a b => exact a.mul_right b

theorem certificate (B : Op V) (sym : ∀ x y, ⟪B x,y⟫_ℂ = ⟪x,B y⟫_ℂ)
    (v w : V) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) (travel : B v = w) :
    ‖B w - v‖^2 = ‖B w‖^2 - 1 := by
  rw [norm_sub_sq (𝕜:=ℂ),sym,travel,inner_self_eq_norm_sq_to_K,hv,hw]
  norm_num
  ring

/-- The exit and the entrance agree on every stationary compression
iff they agree on a single squared polynomial of the hand. -/
theorem criterion (G B : Op V) (member : B ∈ Algebra.adjoin ℂ ({G} : Set (Op V)))
    (sym : ∀ x y, ⟪B x,y⟫_ℂ = ⟪x,B y⟫_ℂ)
    (v w : V) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1) (travel : B v = w) :
    (∀ M : Op V, Commute M G → ⟪w,M w⟫_ℂ = ⟪v,M v⟫_ℂ) ↔ ‖B w‖^2 = 1 := by
  constructor
  · intro h
    have comm := (move member (Commute.refl G)).symm
    have t := h (B*B) (comm.mul_left comm)
    change ⟪w,B (B w)⟫_ℂ = ⟪v,B (B v)⟫_ℂ at t
    rw [← sym w (B w),← sym v (B v),travel] at t
    have r := congrArg (RCLike.re : ℂ → ℝ) t
    rw [inner_self_eq_norm_sq, inner_self_eq_norm_sq, hw, one_pow] at r
    exact r
  · intro test M comm
    have e : B w = v := by
      have a := certificate B sym v w hv hw travel
      rw [test,sub_self] at a
      exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp a))
    have b : M w = B (M v) := by
      have z := DFunLike.congr_fun (move member comm).eq v
      change M (B v) = B (M v) at z
      rw [travel] at z
      exact z
    rw [b,← sym,e]

end Ends

#print axioms Ends.move
#print axioms Ends.certificate
#print axioms Ends.criterion
