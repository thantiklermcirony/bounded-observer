import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Module.Submodule.Map
import Mathlib.Tactic.Module

namespace Moves

variable {E : Type*} [AddCommGroup E] [Module ℝ E]
variable (D J C : E →ₗ[ℝ] E) (v : E)

def core (D C : E →ₗ[ℝ] E) (v : E) : Submodule ℝ E :=
  Submodule.span ℝ {x | ∃ a b : ℕ, x = D^[a] (C (D^[b] (C v)))}

theorem word (a b : ℕ) : D^[a] (C (D^[b] (C v))) ∈ core D C v :=
  Submodule.subset_span ⟨a,b,rfl⟩

theorem start (sq : C (C v) = v) : v ∈ core D C v := by
  simpa only [Function.iterate_zero_apply, sq] using word D C v 0 0

theorem byWords (V : Submodule ℝ E)
    (ok : ∀ a b : ℕ, D^[a] (C (D^[b] (C v))) ∈ V) :
    core D C v ≤ V := by
  apply Submodule.span_le.mpr
  rintro x ⟨a,b,rfl⟩
  exact ok a b

theorem raiseLeft {x : E} (h : x ∈ core D C v) : D x ∈ core D C v := by
  suffices hh : core D C v ≤ (core D C v).comap D from hh h
  apply byWords
  intro a b
  change D (D^[a] (C (D^[b] (C v)))) ∈ core D C v
  simpa only [Function.iterate_succ_apply'] using word D C v (a+1) b

theorem commuteThrough
    (comm : ∀ x ∈ core D C v, J (D x) = D (J x))
    (cross : ∀ b : ℕ, J (C (D^[b] (C v))) = C (D (D^[b] (C v))))
    (a b : ℕ) : J (D^[a] (C (D^[b] (C v)))) = D^[a] (C (D^[b+1] (C v))) := by
  induction a with
  | zero => simpa only [Function.iterate_zero_apply,Function.iterate_succ_apply'] using cross b
  | succ a ih =>
    rw [Function.iterate_succ_apply', comm _ (word D C v a b), ih,
        Function.iterate_succ_apply' D a]

theorem raiseRight
    (comm : ∀ x ∈ core D C v, J (D x) = D (J x))
    (cross : ∀ b : ℕ, J (C (D^[b] (C v))) = C (D (D^[b] (C v))))
    {x : E} (h : x ∈ core D C v) : J x ∈ core D C v := by
  suffices hh : core D C v ≤ (core D C v).comap J from hh h
  apply byWords
  intro a b
  change J (D^[a] (C (D^[b] (C v)))) ∈ core D C v
  rw [commuteThrough D J C v comm cross]
  exact word D C v a (b+1)

variable (W : Submodule ℝ E) (X Y : E →ₗ[ℝ] E)

def step (W : Submodule ℝ E) (X : E →ₗ[ℝ] E) := W ⊔ W.map X

theorem stay : W ≤ step W X := le_sup_left

theorem extend (x : E) (h : x ∈ W) : X x ∈ step W X :=
  (show W.map X ≤ step W X from le_sup_right) (Submodule.mem_map_of_mem h)

theorem decompose {x : E} (h : x ∈ step W X) :
    ∃ a ∈ W, ∃ b ∈ W, x = a + X b := by
  obtain ⟨a,ha,z,hz,h⟩ := Submodule.mem_sup.mp h
  obtain ⟨b,hb,rfl⟩ := Submodule.mem_map.mp hz
  exact ⟨a,ha,b,hb,h.symm⟩

theorem exchange (r : ℝ) (hD : ∀ x ∈ W, D x ∈ W) (hJ : ∀ x ∈ W, J x ∈ W)
    (turn : ∀ x ∈ W, D (X x) = X (J x) + r • x)
    {x : E} (h : x ∈ step W X) : D x ∈ step W X := by
  obtain ⟨a,ha,b,hb,rfl⟩ := decompose W X h
  rw [map_add, turn b hb]
  exact (step W X).add_mem (stay W X (hD a ha))
    ((step W X).add_mem (extend W X _ (hJ b hb)) ((step W X).smul_mem _ (stay W X hb)))

theorem previous (hy : ∀ x ∈ W, Y x ∈ W) (anti : ∀ x ∈ W, Y (X x) = -X (Y x))
    {x : E} (h : x ∈ step W X) : Y x ∈ step W X := by
  obtain ⟨a,ha,b,hb,rfl⟩ := decompose W X h
  rw [map_add, anti b hb]
  exact (step W X).add_mem (stay W X (hy a ha)) ((step W X).neg_mem (extend W X _ (hy b hb)))

theorem current (sq : ∀ x ∈ W, X (X x) = x)
    {x : E} (h : x ∈ step W X) : X x ∈ step W X := by
  obtain ⟨a,ha,b,hb,rfl⟩ := decompose W X h
  rw [map_add, sq b hb]
  exact (step W X).add_mem (extend W X a ha) (stay W X hb)

/-- A constructive closure from a two-block core, then one new axis at a time. -/
theorem ordered (r : ℕ → ℝ) (A : ℕ → E →ₗ[ℝ] E) (V : ℕ → Submodule ℝ E) (d : ℕ)
    (init : V 0 = core D C v) (sq0 : C (C v) = v)
    (comm : ∀ x ∈ core D C v, J (D x) = D (J x))
    (cross : ∀ b : ℕ, J (C (D^[b] (C v))) = C (D (D^[b] (C v))))
    (add : ∀ i < d, V (i+1) = step (V i) (A i))
    (square : ∀ i < d, ∀ x ∈ V i, A i (A i x) = x)
    (anti : ∀ i < d, ∀ j < i, ∀ x ∈ V i, A j (A i x) = -A i (A j x))
    (turn : ∀ i < d, ∀ x ∈ V i, D (A i x) = A i (J x) + r i • x)
    (back : ∀ i < d, ∀ x ∈ V i, J (A i x) = A i (D x) + (-r i) • x) :
    v ∈ V d ∧ (∀ x ∈ V d, D x ∈ V d) ∧ (∀ x ∈ V d, J x ∈ V d) ∧
    ∀ j < d, ∀ x ∈ V d, A j x ∈ V d := by
  induction d with
  | zero =>
    rw [init]
    exact ⟨start D C v sq0, fun _ h => raiseLeft D C v h,
      fun _ h => raiseRight D J C v comm cross h, fun _ hj => (Nat.not_lt_zero _ hj).elim⟩
  | succ d ih =>
    obtain ⟨seed,hd,hj,ha⟩ := ih
      (fun i k => add i (Nat.lt_succ_of_lt k))
      (fun i k => square i (Nat.lt_succ_of_lt k))
      (fun i k => anti i (Nat.lt_succ_of_lt k))
      (fun i k => turn i (Nat.lt_succ_of_lt k))
      (fun i k => back i (Nat.lt_succ_of_lt k))
    rw [add d (Nat.lt_succ_self d)]
    refine ⟨stay _ _ seed,
      fun _ h => exchange D J _ _ (r d) hd hj (turn d (Nat.lt_succ_self d)) h,
      fun _ h => exchange J D _ _ (-(r d)) hj hd (back d (Nat.lt_succ_self d)) h, ?_⟩
    intro j h x hx
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with k|rfl
    · exact previous _ _ _ (ha j k) (anti d (Nat.lt_succ_self d) j k) hx
    · exact current _ _ (square j (Nat.lt_succ_self j)) hx

end Moves
#print axioms Moves.word
#print axioms Moves.start
#print axioms Moves.byWords
#print axioms Moves.raiseLeft
#print axioms Moves.commuteThrough
#print axioms Moves.raiseRight
#print axioms Moves.stay
#print axioms Moves.extend
#print axioms Moves.decompose
#print axioms Moves.exchange
#print axioms Moves.previous
#print axioms Moves.current
#print axioms Moves.ordered
