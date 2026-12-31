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

namespace Gate484
open scoped BigOperators
variable {A B : Type} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
abbrev H (A B : Type) := A × B
abbrev T (A B : Type) := H A B → H A B → H A B → H A B → ℂ

noncomputable def mixed : T A B :=
  fun x y z w => if x = z ∧ y = w then 1 else 0
noncomputable def flip : T A B :=
  fun x y z w => if x = w ∧ y = z then 1 else 0
noncomputable def turnB : T A B :=
  fun x y z w => if x.1 = z.1 ∧ y.1 = w.1 ∧ x.2 = w.2 ∧ y.2 = z.2 then 1 else 0
noncomputable def turnA : T A B :=
  fun x y z w => if x.1 = w.1 ∧ y.1 = z.1 ∧ x.2 = z.2 ∧ y.2 = w.2 then 1 else 0

noncomputable def sign (t : T A B) : T A B :=
  fun x y z w => (t y x z w + t x y w z) / 2

/-- Partial averaging on the first moving factor, before dividing by its size. -/
noncomputable def sweep (t : T A B) : T A B :=
  fun x y z w => if x.1 = z.1 then ∑ r : A, t (r,x.2) y (r,z.2) w else 0

noncomputable def keep (t : T A B) (x z : H A B) := ∑ y : H A B, t x y z y

omit [Fintype A] [Fintype B] in
theorem start : sign (mixed : T A B) = flip := by
  funext x y z w
  simp only [sign,mixed,flip,and_comm (b:=x = w) (a:=y = z)]
  split <;> ring

omit [Fintype B] in
theorem first : sweep (flip : T A B) = turnB := by
  funext ⟨a,b⟩ ⟨c,d⟩ ⟨e,f⟩ ⟨g,h⟩
  simp only [sweep,flip,turnB,Prod.mk.injEq]
  simp [ite_and, and_assoc]
  split_ifs <;> simp_all

omit [Fintype A] [Fintype B] in
theorem middle : sign (turnB : T A B) = turnA := by
  funext x y z w
  simp only [sign,turnB,turnA]
  have h : (y.1=z.1 ∧ x.1=w.1 ∧ y.2=w.2 ∧ x.2=z.2) ↔
    (x.1=w.1 ∧ y.1=z.1 ∧ x.2=z.2 ∧ y.2=w.2) := by tauto
  rw [if_congr h rfl rfl]
  split <;> ring

omit [Fintype B] in
theorem second : sweep (turnA : T A B) = mixed := by
  funext ⟨a,b⟩ ⟨c,d⟩ ⟨e,f⟩ ⟨g,h⟩
  simp only [sweep,turnA,mixed,Prod.mk.injEq]
  simp [ite_and, and_assoc]
  split_ifs <;> simp_all

theorem outputF (x z : H A B) :
    keep (turnA : T A B) x z = if x=z then (Fintype.card B:ℂ) else 0 := by
  rcases x with ⟨a,b⟩
  rcases z with ⟨c,d⟩
  simp [keep,turnA,Fintype.sum_prod_type,ite_and,eq_comm (a:=a)]

theorem outputC (x z : H A B) :
    keep (flip : T A B) x z = if x=z then 1 else 0 := by
  simp [keep,flip,ite_and,eq_comm (a:=x)]

theorem two (x z : H A B) :
    keep (sign (sweep (sign mixed))) x z = if x=z then (Fintype.card B:ℂ) else 0 := by
  rw [start,first,middle,outputF]

theorem three (x z : H A B) :
    keep (sign (sweep (sign (sweep (sign mixed))))) x z = if x=z then 1 else 0 := by
  rw [start,first,middle,second,start,outputC]

end Gate484

#print axioms Gate484.start
#print axioms Gate484.first
#print axioms Gate484.middle
#print axioms Gate484.second
#print axioms Gate484.outputF
#print axioms Gate484.outputC
#print axioms Gate484.two
#print axioms Gate484.three
