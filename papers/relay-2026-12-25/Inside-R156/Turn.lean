import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Algebra.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.Algebra.Module.End
import Mathlib.Tactic.NoncommRing
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

import Mathlib.Analysis.InnerProductSpace.Basic

namespace Turn
open Set

open Finset
open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The even part of the quartic of the traceless square. -/
theorem evenPart (b l q : V) (t : ℝ) :
    ‖b + t • l + (t*t) • q‖^2 + ‖b - t • l + (t*t) • q‖^2 =
    2*‖b‖^2 + 2*t^2*(‖l‖^2 + 2*⟪b,q⟫) + 2*t^4*‖q‖^2 := by
  simp only [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right,
      inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right]
  rw [real_inner_comm q b]
  ring

theorem fiveReadings (b l q : V)
    (e : ∀ t : ℝ, t = 1 ∨ t = 2 →
      ‖b + t • l + (t*t) • q‖^2 + ‖b - t • l + (t*t) • q‖^2 = 2*‖b‖^2) :
    q = 0 ∧ l = 0 := by
  have e1 := e 1 (Or.inl rfl)
  have e2 := e 2 (Or.inr rfl)
  rw [evenPart] at e1 e2
  have hq : ‖q‖^2 = 0 := by linarith
  have z : q = 0 := norm_eq_zero.mp (by nlinarith)
  rw [z,inner_zero_right,norm_zero] at e1
  exact ⟨z, norm_eq_zero.mp (by nlinarith)⟩

theorem twoDiagonals (b q : V)
    (e : ‖b+q‖^2 + ‖b-q‖^2 = 2*‖b‖^2) : q = 0 := by
  rw [norm_add_sq_real,norm_sub_sq_real] at e
  exact norm_eq_zero.mp (by nlinarith)

/-- A finite certificate for the entire vector-valued quadratic.
    Each diagonal pair is written as e_i+e_j, e_i-e_j. -/
theorem certify {J : Type*} [LinearOrder J] (b : V) (l : J → V) (q : J → J → V)
    (axis : ∀ i, ∀ t : ℝ, t = 1 ∨ t = 2 →
      ‖b+t • l i+(t*t) • q i i‖^2+‖b-t • l i+(t*t) • q i i‖^2=2*‖b‖^2)
    (pair : ∀ i j, i < j →
      ‖b+l i+l j+q i i+q j j+q i j‖^2 +
      ‖b+l i-l j+q i i+q j j-q i j‖^2 = 2*‖b‖^2) :
    ∀ (s : Finset J) (u : J → ℝ),
      b + (∑ i ∈ s, u i • l i) + (∑ i ∈ s, (u i * u i) • q i i) +
      (∑ i ∈ s, ∑ j ∈ s with i < j, (u i * u j) • q i j) = b := by
  have h (i : J) := fiveReadings b (l i) (q i i) (axis i)
  have hl (i : J) := (h i).2
  have hd (i : J) := (h i).1
  have hp (i j : J) (hij : i < j) : q i j = 0 := by
    apply twoDiagonals b
    simpa only [hl,hd,add_zero,sub_zero] using pair i j hij
  intro s u
  have empty (i : J) : (∑ j ∈ s with i < j, (u i * u j) • q i j) = 0 := by
    apply sum_eq_zero
    intro j hj
    rw [hp i j (mem_filter.mp hj).2, smul_zero]
  simp only [hl,hd,empty,smul_zero,sum_const_zero,add_zero]


/-- If a real linear operator kills a subspace containing the cyclic
    span and the cyclic span contains the support, the identity is global there. -/
theorem closes {E : Type*} [AddCommGroup E] [Module ℝ E]
    (S U : Submodule ℝ E) (ops : Set (Module.End ℝ E))
    (root : E) (base : root ∈ S)
    (word : S ≤ U)
    (reachable : ∀ T : Submodule ℝ E, root ∈ T →
      (∀ a ∈ ops, ∀ x ∈ T, a x ∈ T) → U ≤ T)
    (step : ∀ a ∈ ops, ∀ x ∈ S, a x ∈ S) :
    S = U := le_antisymm word (reachable S base step)

/-- Checking a homogeneous relation on every word up to depth L suffices
    as soon as words of depth L+1 fall into that span. -/
def pathOp {E J : Type*} [AddCommGroup E] [Module ℝ E]
    (A : J → Module.End ℝ E) (v : E) : List J → E
  | [] => v
  | x :: xs => A x (pathOp A v xs)

theorem invariant {E J : Type*} [AddCommGroup E] [Module ℝ E]
    (A : J → Module.End ℝ E) (v : E) (L : ℕ)
    (S : Submodule ℝ E)
    (gen : S = Submodule.span ℝ {x | ∃ w, w.length ≤ L ∧ pathOp A v w = x})
    (reduce : ∀ w, w.length = L+1 → pathOp A v w ∈ S)
    (i : J) (x : E) (hx : x ∈ S) : A i x ∈ S := by
  have fit : ∀ w, w.length ≤ L → pathOp A v w ∈ S := by
    intro w hw
    rw [gen]
    exact Submodule.subset_span ⟨w,hw,rfl⟩
  rw [gen] at hx
  induction hx using Submodule.span_induction with
  | mem y hy =>
    obtain ⟨w,hw,rfl⟩ := hy
    change pathOp A v (i::w) ∈ S
    by_cases h : (i::w).length ≤ L
    · exact fit _ h
    · exact reduce _ (by simp only [List.length_cons] at *; omega)
  | zero => simp
  | add x y _ _ h k => rw [map_add]; exact S.add_mem h k
  | smul r x _ h => rw [map_smul]; exact S.smul_mem _ h

theorem variance {a b t : ℝ} :
    (1-t)*a^2+t*b^2-((1-t)*a+t*b)^2=t*(1-t)*(a-b)^2 := by ring

theorem detects {a b t : ℝ} (lo : 0 < t) (hi : t < 1)
    (h : (1-t)*a^2+t*b^2-((1-t)*a+t*b)^2=0) : a=b := by
  rw [variance] at h
  have hn : 0 < t*(1-t) := mul_pos lo (by linarith)
  have e := (mul_eq_zero.mp h).resolve_left hn.ne'
  nlinarith


/-- Propagate the anticommutator through the earlier letters. -/
theorem prefixSum {E J : Type*} [AddCommGroup E] [Module ℝ E]
    (A : J → Module.End ℝ E) (w : List J) {x y z : E} {b : ℝ}
    (h : x + y = b • z) :
    pathOp A x w + pathOp A y w = b • pathOp A z w := by
  induction w with
  | nil => exact h
  | cons i w ih => rw [pathOp,pathOp,pathOp,← map_add,ih,map_smul]

theorem applyWord {E J : Type*} [AddCommGroup E] [Module ℝ E]
    (A : J → Module.End ℝ E) (v : E) (w s : List J) :
    pathOp A v (w++s)=pathOp A (pathOp A v s) w := by
  induction w with
  | nil => rfl
  | cons i w ih => rw [List.cons_append,pathOp,ih,pathOp]

theorem swap {E J : Type*} [AddCommGroup E] [Module ℝ E]
    (A : J → Module.End ℝ E) (v : E) (U : Submodule ℝ E)
    (w s : List J) (i j : J) (b : ℝ)
    (small : pathOp A v (w++s) ∈ U)
    (rel : ∀ x ∈ U, A i (A j x) + A j (A i x) = b • x)
    (suf : pathOp A v s ∈ U)
    (sorted : pathOp A v (w++j::i::s) ∈ U) :
    pathOp A v (w++i::j::s) ∈ U := by
  rw [applyWord] at small sorted ⊢
  have h := prefixSum A w (rel _ suf)
  have hs := U.smul_mem b small
  rw [← h] at hs
  exact (U.add_mem_iff_left sorted).mp hs

section Lift
variable {E : Type*} [AddCommGroup E] [Module ℝ E]
variable (W U : Submodule ℝ E) (X Y : E →ₗ[ℝ] E)

/-- Every vector in U has a decomposition into W plus X applied to W. -/
def covers : Prop := ∀ v ∈ U, ∃ a ∈ W, ∃ b ∈ W, v = a + X b

theorem liftInv (inc : W ≤ U) (step : ∀ v ∈ W, X v ∈ U)
    (full : covers W U X) (g : ℝ) (sq : ∀ v ∈ W, X (X v) = g • v) :
    ∀ v ∈ U, X v ∈ U := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  rw [map_add, sq b hb]
  exact U.add_mem (step a ha) (U.smul_mem _ (inc hb))

theorem liftSq (full : covers W U X) (g : ℝ)
    (sq : ∀ v ∈ W, X (X v) = g • v) :
    ∀ v ∈ U, X (X v) = g • v := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  rw [map_add,map_add,sq a ha,sq b hb,map_smul,smul_add]

theorem liftMixed (full : covers W U X) (g c : ℝ)
    (sq : ∀ v ∈ W, X (X v) = g • v)
    (mix : ∀ v ∈ W, X (Y v) + Y (X v) = c • v)
    (ystep : ∀ v ∈ W, Y v ∈ U) :
    ∀ v ∈ U, X (Y v) + Y (X v) = c • v := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  have hb' := congrArg X (mix b hb)
  rw [map_add, liftSq W U X full g sq _ (ystep b hb),map_smul] at hb'
  rw [map_add,map_add,map_add,map_add,add_add_add_comm,mix a ha,sq b hb,map_smul,
      add_comm (X (Y (X b))),hb',smul_add]

theorem liftConstant (inc : W ≤ U) (step : ∀ v ∈ W, X v ∈ U)
    (full : covers W U X) (c : ℝ)
    (mix : ∀ v ∈ W, X (Y v) + Y (X v) = c • v)
    (base : ∀ v ∈ W, Y v ∈ W) :
    ∀ v ∈ U, Y v ∈ U := by
  intro v hv
  obtain ⟨a,ha,b,hb,rfl⟩ := full v hv
  have h := mix b hb
  rw [add_comm] at h
  rw [map_add,eq_sub_of_add_eq h]
  exact U.add_mem (inc (base a ha))
    (U.sub_mem (U.smul_mem _ (inc hb)) (step _ (base b hb)))

end Lift

end Turn
#print axioms Turn.evenPart
#print axioms Turn.fiveReadings
#print axioms Turn.twoDiagonals
#print axioms Turn.certify
#print axioms Turn.closes
#print axioms Turn.invariant
#print axioms Turn.variance
#print axioms Turn.detects
#print axioms Turn.prefixSum
#print axioms Turn.applyWord
#print axioms Turn.swap
#print axioms Turn.liftInv
#print axioms Turn.liftSq
#print axioms Turn.liftMixed
#print axioms Turn.liftConstant
