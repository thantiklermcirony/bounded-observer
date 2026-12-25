import Moves

open Gate Moves Filter Set
open scoped Topology RealInnerProductSpace
noncomputable section
namespace Wave
set_option maxHeartbeats 1500000

variable {E V : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable (D : Bench E) (P : Moves.Field V)

theorem separate (z : V) (h : ∀ v, ⟪v,P.K z⟫ = 0) : z = 0 := by
  have h0 := h (P.K z)
  rw [real_inner_self_eq_norm_sq,sq_eq_zero_iff,norm_eq_zero] at h0
  rw [← P.inv z,h0,map_zero]

theorem impulse (x : V) (hx : x ∈ P.U) : P.A x (P.G x) = x := by
  apply sub_eq_zero.mp
  apply separate P
  intro v
  have h := along x v
  have dx : HasFDerivAt P.G (P.A x) (x+(0:ℝ) • v) := by simpa using P.deriv x hx
  have b := dx.comp_hasDerivAt 0 h
  have c := b.inner ℝ (P.K.hasFDerivAt.comp_hasDerivAt 0 b)
  have d := h.inner ℝ (P.K.hasFDerivAt.comp_hasDerivAt 0 h)
  have e := c.unique (d.congr_of_eventuallyEq ((inside P hx v).mono
    (fun t ht => P.flux (x+t • v) ht)))
  simp only [Function.comp_apply,zero_smul,add_zero] at e
  rw [map_sub,inner_sub_right]
  rw [P.sym (P.G x) (P.A x v),P.sym x v] at e
  rw [P.grad x hx v (P.G x),P.sym (P.G x) (P.A x v)]
  exact sub_eq_zero.mpr (by rw [← two_mul,← two_mul] at e; exact mul_left_cancel₀ (by norm_num : (2:ℝ) ≠ 0) e)

def access (x : V) : Prop :=
  ∀ᶠ y in 𝓝 x, ∀ u v, rectangle D P x y u v

theorem same (h : repeatable D) (x : V) (hx : x ∈ P.U) (a : access D P x) :
    ∀ᶠ y in 𝓝 x, P.A x = P.A y := by
  filter_upwards [a,P.opened.mem_nhds hx] with y hy uy
  refine ContinuousLinearMap.ext fun u => sub_eq_zero.mp (separate P _ ?_)
  intro v
  rw [map_sub,inner_sub_right]
  exact sub_eq_zero.mpr (mixed D P h hx uy u v (hy u v))

theorem common (h : repeatable D) (x : V) (hx : x ∈ P.U) (a : access D P x)
    (v : V) : P.A x (P.A x v) = v := by
  have k : (P.A x ∘ P.G) =ᶠ[𝓝 x] id := by
    filter_upwards [same D P h x hx a,P.opened.mem_nhds hx] with y eq uy
    exact (congrArg (fun L : Op V => L (P.G y)) eq).trans (impulse P y uy)
  have dd := (P.A x).hasFDerivAt.comp x (P.deriv x hx)
  have g := dd.unique ((hasFDerivAt_id x).congr_of_eventuallyEq k)
  exact congrArg (fun L : Op V => L v) g

end Wave
#print axioms Wave.separate
#print axioms Wave.impulse
#print axioms Wave.same
#print axioms Wave.common
