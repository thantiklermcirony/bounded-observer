import Mathlib

/-! Stability of a selected three-step path. Coordinate-free bound.
The two-sided spin frame bound is supplied separately. -/
noncomputable section
namespace FilterPath
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def exact (H : E →ₗ[ℝ] E) : Prop :=
  ∀ z, ‖H z‖^2 + ‖z - H z‖^2 = ‖z‖^2

theorem contract (H : E →ₗ[ℝ] E) (h : exact H) (z : E) :
    ‖z - H z‖ ≤ ‖z‖ := by
  nlinarith [h z, sq_nonneg ‖H z‖, norm_nonneg z]

theorem transfer (H : E →ₗ[ℝ] E) (h : exact H) (x y : E) :
    ‖y - H y‖ ≤ ‖x - H x‖ + ‖y - x‖ := by
  have t := contract H h (y-x)
  rw [map_sub] at t
  have e : y - H y = (x - H x) + (y - x - (H y - H x)) := by abel
  rw [e]
  exact (norm_add_le _ _).trans (add_le_add le_rfl t)

theorem partial_bound (a b c : ℝ) :
    a^2 + (b+a)^2 + (c+(b+a))^2 ≤ 6*(a^2+b^2+c^2) := by
  nlinarith [sq_nonneg (a-b), sq_nonneg (b-c), sq_nonneg (a-c),
    sq_nonneg c, sq_nonneg b]

theorem three (H U V : E →ₗ[ℝ] E) (f : E)
    (h : exact H) (u : ∀ z, ‖U z‖ = ‖z‖) (v : ∀ z, ‖V z‖ = ‖z‖) :
    ‖f - H f‖^2 + ‖U f - H (U f)‖^2 + ‖V (U f) - H (V (U f))‖^2 ≤
    6 * (‖f‖^2 - ‖H (V (H (U (H f))))‖^2) := by
  let x := U (H f)
  let y := V (H x)
  have d : ‖U f - x‖ = ‖f - H f‖ := by unfold x; rw [← map_sub, u]
  have e : ‖V (U f) - y‖ ≤ ‖x - H x‖ + ‖f - H f‖ := by
    change ‖V (U f) - V (H x)‖ ≤ _
    rw [← map_sub, v, ← d, add_comm]
    rw [← sub_add_sub_cancel (U f) x (H x)]
    exact norm_add_le _ _
  have b := transfer H h x (U f)
  rw [d] at b
  have c := (transfer H h y (V (U f))).trans (add_le_add le_rfl e)
  have bs := pow_le_pow_left₀ (norm_nonneg _) b 2
  have cs := pow_le_pow_left₀ (norm_nonneg _) c 2
  have hx : ‖x‖ = ‖H f‖ := u _
  have hy : ‖y‖ = ‖H x‖ := v _
  have he : ‖f - H f‖^2 + ‖x - H x‖^2 + ‖y - H y‖^2 =
      ‖f‖^2 - ‖H y‖^2 := by
    have xx := h x
    have yy := h y
    rw [hx] at xx
    rw [hy] at yy
    linarith only [xx,yy,h f]
  have prev := partial_bound ‖f - H f‖ ‖x - H x‖ ‖y - H y‖
  rw [he] at prev
  exact (add_le_add (add_le_add le_rfl bs) cs).trans prev

theorem bound (p S a : ℝ) (frame : 2*p ≤ a) (test : a ≤ 6*(1-S)) :
    p ≤ 3*(1-S) := by linarith

end FilterPath
end
#print axioms FilterPath.contract
#print axioms FilterPath.transfer
#print axioms FilterPath.partial_bound
#print axioms FilterPath.three
#print axioms FilterPath.bound
