import Mathlib.Algebra.Group.Action.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Rotor

variable {G X : Type*} [Group G] [Fintype G]

/-- Rebase a complete schedule at any initial phase. -/
theorem changeBase (f : G → ℝ) (a : G) :
    (∑ g : G, f (g*a⁻¹)) = ∑ g : G,f g :=
  Equiv.sum_comp (Equiv.mulRight a⁻¹) f

theorem rephase {J : Type*} [Fintype J] (program : J → G) (k : ℝ)
    (visit : ∀ f : G → ℝ, ∑ j,f (program j) = k * ∑ g,f g)
    (s : J) (f : G → ℝ) :
    ∑ j,f (program j*(program s)⁻¹)=k*∑ g,f g := by
  rw [visit (fun g => f (g*(program s)⁻¹)),changeBase]

omit [Fintype G] in
theorem nextStep (a b c : G) : (c*b⁻¹)*(b*a⁻¹)=c*a⁻¹ := by
  rw [← mul_assoc,mul_assoc c,inv_mul_cancel,mul_one]

variable [MulAction G X]

theorem orbit (x y : X) (connect : ∃ a : G, y=a • x) (f : X → ℝ) :
    ∑ g : G,f (g • y) = ∑ g : G,f (g • x) := by
  obtain ⟨a,rfl⟩ := connect
  simp_rw [← mul_smul]
  exact Equiv.sum_comp (Equiv.mulRight a) (fun g => f (g • x))

/-- On a transitive shell, every input gets the same complete-cycle score. -/
theorem uniform [Fintype X] (transitive : ∀ x y : X, ∃ a : G, y=a • x)
    (x : X) (f : X → ℝ) :
    (Fintype.card X:ℝ) * ∑ g : G,f (g • x) =
      (Fintype.card G:ℝ) * ∑ y : X,f y := by
  calc
    _ = ∑ _ : X, ∑ g : G,f (g • x) := by simp
    _ = ∑ y : X, ∑ g : G,f (g • y) :=
      Finset.sum_congr rfl (fun y _ => (orbit x y (transitive x y) f).symm)
    _ = _ := by
      rw [Finset.sum_comm]
      have h (g : G) : ∑ y : X, f (g • y) = ∑ y : X, f y :=
        Equiv.sum_comp (MulAction.toPerm g) f
      simp [h]

theorem fullCycle [Fintype X] {J : Type*} [Fintype J]
    (transitive : ∀ x y : X, ∃ a : G, y=a • x)
    (program : J → G) (k : ℝ)
    (visit : ∀ f : G → ℝ, ∑ j,f (program j) = k * ∑ g,f g)
    (s : J) (x : X) (f : X → ℝ) :
    (Fintype.card X:ℝ) * ∑ j, f ((program j*(program s)⁻¹) • x) =
      (Fintype.card J:ℝ) * ∑ y : X,f y := by
  have count := visit (fun _ => 1)
  simp at count
  rw [rephase program k visit s (fun g => f (g • x)),← mul_assoc,
    mul_comm _ k,mul_assoc,uniform transitive x f,count,mul_assoc]

/-- Equality of the first two costs and all adjacent fusion balances. -/
theorem series (u : ℕ → ℝ) (h : u 1=u 0)
    (rule : ∀ j, u (j+2)=u j+u (j+1))
    (a : ℕ → ℝ) (start : a 0=1) (second : a 1=1)
    (fib : ∀ j, a (j+2)=a j+a (j+1)) :
    ∀ j, u j=u 0*a j := by
  have both (j : ℕ) : u j=u 0*a j ∧ u (j+1)=u 0*a (j+1) := by
    induction j with
    | zero => simp [h,start,second]
    | succ j ih =>
      refine ⟨ih.2,?_⟩
      rw [rule j,fib j,ih.1,ih.2,mul_add]
  exact fun j => (both j).1

end Rotor
#print axioms Rotor.changeBase
#print axioms Rotor.rephase
#print axioms Rotor.nextStep
#print axioms Rotor.orbit
#print axioms Rotor.uniform
#print axioms Rotor.fullCycle
#print axioms Rotor.series
