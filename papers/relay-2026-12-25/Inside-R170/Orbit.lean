import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.ODE.Gronwall
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

open scoped RealInnerProductSpace
open Real Set
noncomputable section
namespace Orbit
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

abbrev Op (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] := E →L[ℝ] E

structure Law (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  K : Op E
  sym : ∀ u v, ⟪u,K v⟫ = ⟪v,K u⟫
  inv : ∀ u, K (K u) = u
  G : E → E
  A : E → Op E
  deriv : ∀ x, HasFDerivAt G (A x) x
  cont : Continuous A
  grad : ∀ x u v, ⟪u,K (A x v)⟫ = ⟪v,K (A x u)⟫
  flux : ∀ x, ⟪G x,K (G x)⟫ = ⟪x,K x⟫
  price : ℝ
  cheap : price < 1
  stable : ∀ x u, -price * |⟪u,K u⟫| ≤ ⟪u,K (A x u)⟫

variable (L : Law E)

theorem separate (z : E) (h : ∀ v, ⟪v,L.K z⟫ = 0) : z = 0 := by
  have h0 := h (L.K z)
  rw [real_inner_self_eq_norm_sq, sq_eq_zero_iff, norm_eq_zero] at h0
  rw [← L.inv z, h0,map_zero]

theorem launch (x v : E) : HasDerivAt (fun t : ℝ => x + t • v) v 0 := by
  simpa using (((hasDerivAt_id' (0:ℝ)).smul_const v).const_add x)

set_option maxHeartbeats 1200000 in
theorem impulse (x : E) : L.A x (L.G x) = x := by
  apply sub_eq_zero.mp
  apply separate L
  intro v
  have h := launch x v
  have hx : HasFDerivAt L.G (L.A x) (x + (0:ℝ) • v) := by simpa using L.deriv x
  have b := hx.comp_hasDerivAt 0 h
  have c := b.inner ℝ (L.K.hasFDerivAt.comp_hasDerivAt 0 b)
  have d := h.inner ℝ (L.K.hasFDerivAt.comp_hasDerivAt 0 h)
  have e := c.unique (d.congr_of_eventuallyEq (Filter.Eventually.of_forall fun t =>
    L.flux (x+t • v)))
  simp only [Function.comp_apply, zero_smul,add_zero] at e
  rw [map_sub,inner_sub_right]
  rw [L.sym (L.G x) (L.A x v), L.sym x v] at e
  rw [L.grad x v (L.G x), L.sym (L.G x) (L.A x v)]
  exact sub_eq_zero.mpr (by rw [← two_mul, ← two_mul] at e; exact mul_left_cancel₀ (by norm_num : (2:ℝ) ≠ 0) e)

def path (a t : ℝ) (x y : E) : E :=
  (exp (a*t)/2) • (x+y) + (exp (-(a*t))/2) • (x-y)

theorem step (a t : ℝ) (x y : E) :
    HasDerivAt (fun s => path a s x y) (a • path a t y x) t := by
  have h := (hasDerivAt_id' t).const_mul a
  have k := ((h.exp.div_const 2).smul_const (x+y)).add
    ((h.neg.exp.div_const 2).smul_const (x-y))
  unfold path
  convert k using 1
  module

theorem start (a : ℝ) (x y : E) : path a 0 x y = x := by
  simp only [path,mul_zero,neg_zero,exp_zero]
  module

theorem transport (a : ℝ) (x : E) :
    L.G (path a 1 x (L.G x)) = path a 1 (L.G x) x := by
  let X := fun t : ℝ => path a t x (L.G x)
  let Y := fun t : ℝ => path a t (L.G x) x
  let R := fun t : ℝ => L.G (X t) - Y t
  let D := fun t => -(a • (L.A (X t) (R t)))
  have hX (t : ℝ) : HasDerivAt X (a • Y t) t := step _ _ _ _
  have hY (t : ℝ) : HasDerivAt Y (a • X t) t := step _ _ _ _
  have hR (t : ℝ) : HasDerivAt R (D t) t := by
    have h := ((L.deriv (X t)).comp_hasDerivAt t (hX t)).sub (hY t)
    have e : D t = L.A (X t) (a • Y t) - a • X t := by
      simp only [D, R,map_sub,map_smul,impulse L]
      module
    rw [e]
    exact h
  have c : Continuous X := continuous_iff_continuousAt.mpr (fun t => (hX t).continuousAt)
  obtain ⟨M,bnd⟩ := isCompact_Icc (a:=(0:ℝ)) (b:=1) |>.exists_bound_of_continuousOn
    (L.cont.comp c).continuousOn
  have base : R 0 = 0 := by simp [R,X,Y,start]
  have r : Continuous R := continuous_iff_continuousAt.mpr (fun t => (hR t).continuousAt)
  have bound (t : ℝ) (ht : t ∈ Ico (0:ℝ) 1) : ‖D t‖ ≤ (‖a‖ * M) * ‖R t‖ := by
    simp only [D,norm_neg,norm_smul,mul_assoc]
    exact mul_le_mul_of_nonneg_left (((L.A (X t)).le_opNorm _).trans
      (mul_le_mul_of_nonneg_right (bnd t ⟨ht.1,ht.2.le⟩) (norm_nonneg _))) (norm_nonneg _)
  exact sub_eq_zero.mp (eq_zero_of_abs_deriv_le_mul_abs_self_of_eq_zero_right
    r.continuousOn (fun t _ => (hR t).hasDerivWithinAt) base bound 1 (by simp))

set_option maxHeartbeats 1200000 in
theorem tangent (a : ℝ) (x v : E) :
    L.A (path a 1 x (L.G x)) (path a 1 v (L.A x v)) = path a 1 (L.A x v) v := by
  have hx := launch x v
  have hy := ((show HasFDerivAt L.G (L.A x) (x + (0:ℝ) • v) by simpa using L.deriv x).comp_hasDerivAt 0 hx)
  have h₁ := ((hx.add hy).const_smul (exp (a*1)/2)).add
    ((hx.sub hy).const_smul (exp (-(a*1))/2))
  have h₂ := ((hy.add hx).const_smul (exp (a*1)/2)).add
    ((hy.sub hx).const_smul (exp (-(a*1))/2))
  have hh : HasDerivAt (fun t : ℝ => path a 1 (x+t • v) (L.G (x+t • v)))
      (path a 1 v (L.A x v)) 0 := h₁
  have ck : HasFDerivAt L.G (L.A (path a 1 x (L.G x)))
      (path a 1 (x+(0:ℝ) • v) (L.G (x+(0:ℝ) • v))) := by simpa using L.deriv (path a 1 x (L.G x))
  exact (ck.comp_hasDerivAt 0 hh).unique (h₂.congr_of_eventuallyEq
    (Filter.Eventually.of_forall fun t => transport L a (x+t • v)))

end Orbit
#print axioms Orbit.separate
#print axioms Orbit.launch
#print axioms Orbit.impulse
#print axioms Orbit.step
#print axioms Orbit.start
#print axioms Orbit.transport
#print axioms Orbit.tangent
