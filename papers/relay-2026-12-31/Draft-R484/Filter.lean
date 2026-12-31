import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Tauto
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Push
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Filter484
open Polynomial
variable {K V W : Type} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

theorem natural (u : Module.End K V) (v : Module.End K W)
    (i : W →ₗ[K] V) (hi : ∀ w, u (i w) = i (v w)) (p : K[X]) (y : W) :
    aeval u p (i y) = i (aeval v p y) := by
  induction p using Polynomial.induction_on' with
  | add p q a b => simp [a,b]
  | monomial n a =>
    have h : (u ^ n) (i y) = i ((v ^ n) y) := by
      induction n with
      | zero => simp
      | succ k ih => rw [pow_succ',pow_succ' v,mul_apply_eq_comp,mul_apply_eq_comp,ih,hi]
    simp only [aeval_monomial,mul_apply_eq_comp,Module.algebraMap_end_apply,h,map_smul]

theorem fixed (u : Module.End K V) (x : V) (hx : u x = x) (p : K[X]) :
    aeval u p x = p.eval 1 • x := by
  induction p using Polynomial.induction_on' with
  | add p q a b => simp [a,b,add_smul]
  | monomial n a =>
    have h : (u ^ n) x = x := by
      induction n with
      | zero => simp
      | succ k ih => rw [pow_succ',mul_apply_eq_comp,ih,hx]
    simp [aeval_monomial,Module.algebraMap_end_apply,h,eval_monomial]

theorem project [FiniteDimensional K W] (u : Module.End K V) (v : Module.End K W)
    (i : W →ₗ[K] V) (hi : ∀ w, u (i w) = i (v w))
    (x : V) (hx : u x = x) (y : W) (hne : v.charpoly.eval 1 ≠ 0) :
    (v.charpoly.eval 1)⁻¹ • (aeval u v.charpoly (x + i y)) = x := by
  rw [map_add,fixed u x hx,natural u v i hi,v.aeval_self_charpoly,LinearMap.zero_apply,
      map_zero,add_zero,inv_smul_smul₀ hne]

end Filter484

#print axioms Filter484.natural
#print axioms Filter484.fixed
#print axioms Filter484.project
