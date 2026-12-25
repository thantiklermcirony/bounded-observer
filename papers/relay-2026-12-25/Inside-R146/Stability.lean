import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Algebra.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.Algebra.Module.End
import Mathlib.Tactic.NoncommRing
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith

namespace Stability
open Set
variable {P I : Type*} [AddCommGroup P]

/-- Exact energy and momentum matching on an arbitrary continuous energy path. -/
theorem opening (f g h : P → ℝ) (p q : P) (a : ℝ → P)
    (start : a 0 = 0) (gapless : h 0 = 0)
    (curve : ContinuousOn (fun t => f (p-q) + g (q-a t) + h (a t)) (Icc (0:ℝ) 1))
    (down : f (p-q)+g q < f p)
    (up : f p < f (p-q)+g (q-a 1)+h (a 1)) :
    ∃ t ∈ Ioo (0:ℝ) 1, (p-q)+(q-a t)+a t = p ∧
      f (p-q)+g (q-a t)+h (a t) = f p := by
  have lo : f (p-q)+g (q-a 0)+h (a 0) < f p := by
    simpa [start, gapless] using down
  obtain ⟨t, ht, he⟩ := intermediate_value_Ioo (show (0:ℝ) ≤ 1 by norm_num)
    curve (show f p ∈ Ioo _ _ from ⟨lo,up⟩)
  refine ⟨t,ht,?_,he⟩
  rw [add_assoc, sub_add_cancel, sub_add_cancel]

/-- Exclude only crossings with strict endpoint inequalities, so that
    threshold equalities alone need not count as open channels. -/
theorem protectedCost (f g h : P → ℝ) (p q : P) (a : ℝ → P)
    (start : a 0 = 0) (gapless : h 0 = 0)
    (curve : ContinuousOn (fun t => f (p-q) + g (q-a t) + h (a t)) (Icc (0:ℝ) 1))
    (up : f p < f (p-q)+g (q-a 1)+h (a 1))
    (safe : f (p-q)+g q < f p → ∀ t ∈ Ioo (0:ℝ) 1,
       (p-q)+(q-a t)+a t = p → f (p-q)+g (q-a t)+h (a t) ≠ f p) :
    f p ≤ f (p-q)+g q := by
  by_contra! bad
  obtain ⟨t,ht,hm,he⟩ := opening f g h p q a start gapless curve bad up
  exact safe bad t ht hm he

theorem orderAt (f g : P → ℝ) (p : P) (h : f 0 = 0)
    (cost : f p ≤ f (p-p) + g p) : f p ≤ g p := by
  simpa [h] using cost

theorem along (R : I → I → Prop) (E : I → ℝ)
    (edge : ∀ i j, R i j → E i ≤ E j)
    {i j : I} (path : Relation.ReflTransGen R i j) : E i ≤ E j := by
  induction path with
  | refl => exact le_rfl
  | tail _ step ih => exact ih.trans (edge _ _ step)

theorem shared (R : I → I → Prop) (E : I → ℝ)
    (edge : ∀ i j, R i j → E i ≤ E j)
    (paths : ∀ i j, Relation.ReflTransGen R i j) (i j : I) : E i = E j :=
  le_antisymm (along R E edge (paths i j)) (along R E edge (paths j i))

theorem triangle (f g : P → ℝ) (p q : P)
    (bound : f (p+q) ≤ f ((p+q)-q)+g q) (agree : g q=f q) :
    f (p+q) ≤ f p + f q := by
  simpa [agree] using bound
/-- Affine leading ray energies, in units of the incoming momentum.
    Incoming slope x, forward emission slope y and backward slope z. -/
theorem crossing (x y z : ℝ) (hy : 0 < y) (hz : 0 < z) (h : y < x) :
    ∃ t : ℝ, 0 < t ∧ x/2 + (1/2+t)*y + t*z = x := by
  have den : 0 < y+z := by linarith
  refine ⟨((x-y)/2)/(y+z), div_pos (by linarith) den, ?_⟩
  have e := div_mul_cancel₀ ((x-y)/2) den.ne'
  linarith

/-- When a continuous finite-scale residual at zero backward fraction
    differs by at most eps from its leading value, a failed crossing
    bounds the possible slope gap. -/
theorem unresolved (x y eps u : ℝ) (f : ℝ → ℝ) (hu : 0 < u)
    (approx : f 0 ≤ (y-x)/2 + eps)
    (high : 0 < f u) (hc : ContinuousOn f (Icc 0 u))
    (safe : f 0 < 0 → ∀ t ∈ Ioo 0 u, f t ≠ 0) :
    x ≤ y + 2*eps := by
  by_contra! h
  have lo : f 0 < 0 := by linarith
  obtain ⟨t,ht,he⟩ := intermediate_value_Ioo hu.le hc
    (show (0:ℝ) ∈ Ioo _ _ from ⟨lo,high⟩)
  exact safe lo t ht he

/-- A basis with two opposite eigenvalues forces a scalar square. -/
theorem scalarSquare {V ι : Type*} [AddCommGroup V] [Module ℝ V]
    (b : Module.Basis ι ℝ V) (A : Module.End ℝ V) (r : ℝ)
    (h : ∀ i, A (b i) = r • b i ∨ A (b i) = (-r) • b i) :
    A * A = (r*r) • (1 : Module.End ℝ V) := by
  apply b.ext
  intro i
  change A (A (b i)) = (r*r) • b i
  rcases h i with hi|hi <;> rw [hi, map_smul, hi, smul_smul]
  rw [neg_mul_neg]

/-- Polarization of the scalar-square law. -/
theorem clifford {R : Type*} [Ring R] (a b u v w : R)
    (ha : a*a=u) (hb : b*b=v) (hab : (a+b)*(a+b)=w) :
    a*b+b*a=w-u-v := by
  rw [← ha, ← hb, ← hab]
  noncomm_ring

open Finset
/-- Basis and pair sums suffice for all real linear combinations.
    Apply with S the subspace of scalar matrices. -/
theorem allRays {R J : Type*} [Ring R] [Algebra ℝ R]
    (S : Submodule ℝ R) (a : J → R) (u : J → ℝ) (s : Finset J)
    (axis : ∀ i, a i * a i ∈ S)
    (pair : ∀ i j, (a i+a j)*(a i+a j) ∈ S) :
    (∑ i ∈ s, u i • a i)*(∑ i ∈ s, u i • a i) ∈ S := by
  classical
  let b := fun i => u i • a i
  have cross : ∀ i j, b i*b j+b j*b i ∈ S := by
    intro i j
    have h := S.sub_mem (S.sub_mem (pair i j) (axis i)) (axis j)
    rw [show (a i+a j)*(a i+a j)-a i*a i-a j*a j =
        a i*a j+a j*a i by noncomm_ring] at h
    have e : b i*b j+b j*b i = (u i*u j) • (a i*a j+a j*a i) := by
      unfold b
      rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc, mul_smul_comm,
          smul_smul, smul_smul, mul_comm (u j) (u i), smul_add]
    rw [e]
    exact S.smul_mem _ h
  change (∑ i ∈ s, b i)*(∑ i ∈ s, b i) ∈ S
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have e : b i*b i ∈ S := by
      unfold b
      rw [smul_mul_assoc, mul_smul_comm]
      exact S.smul_mem _ (S.smul_mem _ (axis i))
    have f : b i*(∑ j ∈ s,b j)+(∑ j ∈ s,b j)*b i ∈ S := by
      rw [mul_sum, sum_mul, ← sum_add_distrib]
      exact S.sum_mem (fun j _ => cross i j)
    rw [sum_insert hi, add_mul, mul_add, mul_add, ← add_assoc, add_assoc (b i*b i)]
    exact S.add_mem (S.add_mem e f) ih

end Stability
#print axioms Stability.opening
#print axioms Stability.protectedCost
#print axioms Stability.orderAt
#print axioms Stability.along
#print axioms Stability.shared
#print axioms Stability.triangle
#print axioms Stability.crossing
#print axioms Stability.unresolved
#print axioms Stability.scalarSquare
#print axioms Stability.clifford
#print axioms Stability.allRays
