import Mathlib.Basic.Real.Basic
import Mathlib.Data.Set.Basic
import Mathlib.Tactic.Linarith

/-! The graph part of the common-budget theorem for R358.
Every forced edge must satisfy its sign. A mismatching edge is forced
when its opposite-sector price is strictly above budget. No finiteness or
index order is required for the decision at a specified budget. -/
namespace Price358

def parity (x y : Bool) : Bool := xor x y

variable {V E : Type*}

inductive Walk (p q : E → V) (s : E → Bool) (keep : E → Prop) :
    V → V → Bool → Prop
| empty (i : V) : Walk p q s keep i i false
| edge (e : E) : keep e → Walk p q s keep (p e) (q e) (s e)
| back {i j : V} {u : Bool} : Walk p q s keep i j u → Walk p q s keep j i u
| join {i j k : V} {u v : Bool} : Walk p q s keep i j u → Walk p q s keep j k v →
    Walk p q s keep i k (parity u v)

variable {p q : E → V} {s : E → Bool} {keep : E → Prop}

def Coherent (p q : E → V) (s : E → Bool) (keep : E → Prop) : Prop :=
  ∀ i, ¬Walk p q s keep i i true

def Fitted (p q : E → V) (s : E → Bool) (keep : E → Prop) : Prop :=
  ∃ a : V → Bool, ∀ e, keep e → parity (a (p e)) (a (q e)) = s e

theorem telescope {a : V → Bool}
    (h : ∀ e, keep e → parity (a (p e)) (a (q e)) = s e)
    {i j : V} {b : Bool} (w : Walk p q s keep i j b) : parity (a i) (a j) = b := by
  induction w with
  | empty i => cases a i <;> rfl
  | edge e k => exact h e k
  | @back i j u _ ih =>
    rw [← ih]
    cases a i <;> cases a j <;> rfl
  | @join i j k u v _ _ h₁ h₂ =>
    rw [←h₁, ←h₂]
    cases a i <;> cases a j <;> cases a k <;> rfl

theorem unique_parity (h : Coherent p q s keep)
    {i j : V} {b c : Bool} (w : Walk p q s keep i j b)
    (z : Walk p q s keep i j c) : b = c := by
  have k := w.join z.back
  cases b <;> cases c <;> first | rfl | exact (h i k).elim

def component (p q : E → V) (s : E → Bool) (keep : E → Prop) (i : V) :=
  {j : V | ∃ b, Walk p q s keep j i b}

theorem same_component (e : E) (he : keep e) :
    component p q s keep (p e) = component p q s keep (q e) := by
  have link := Walk.edge (p:=p) (q:=q) (s:=s) e he
  apply Set.ext
  intro i
  constructor
  · rintro ⟨b,w⟩
    exact ⟨_,w.join link⟩
  · rintro ⟨b,w⟩
    exact ⟨_,w.join link.back⟩

theorem sign_test : Fitted p q s keep ↔ Coherent p q s keep := by
  classical
  constructor
  · rintro ⟨a,ha⟩ i w
    have t := telescope ha w
    simp [parity] at t
  intro h
  have nonempty (i : V) : (component p q s keep i).Nonempty :=
    ⟨i,false,Walk.empty i⟩
  let choosePoint (A : Set V) (k : A.Nonempty) := Classical.choose k
  let root (i : V) := choosePoint _ (nonempty i)
  have reach (i : V) : ∃ b, Walk p q s keep (root i) i b :=
    Classical.choose_spec (nonempty i)
  choose a path using reach
  refine ⟨a, fun e he => ?_⟩
  have eq : root (p e) = root (q e) := by
    unfold root
    congr 1
    exact same_component e he
  have step := (path (p e)).join (Walk.edge e he)
  rw [eq] at step
  have k := unique_parity h step (path (q e))
  rw [←k]
  cases a (p e) <;> cases s e <;> rfl

theorem budget (p q : E → V) (s : E → Bool) (low high : E → ℝ)
    (c : ℝ) (order : ∀ e, low e ≤ high e) :
    (∃ a : V → Bool, ∀ e, (if parity (a (p e)) (a (q e)) = s e then low e else high e) ≤ c)
      ↔ (∀ e, low e ≤ c) ∧ Coherent p q s (fun e => c < high e) := by
  rw [←sign_test]
  constructor
  · rintro ⟨a,ha⟩
    constructor
    · intro e
      specialize ha e
      split at ha
      · exact ha
      · exact (order e).trans ha
    · refine ⟨a,fun e he => ?_⟩
      specialize ha e
      split at ha
      · assumption
      · exact (not_lt_of_ge ha he).elim
  · rintro ⟨ok,a,ha⟩
    refine ⟨a,fun e => ?_⟩
    split
    · exact ok e
    · next h => exact le_of_not_gt (fun bad => h (ha e bad))

end Price358

#print axioms Price358.telescope
#print axioms Price358.unique_parity
#print axioms Price358.same_component
#print axioms Price358.sign_test
#print axioms Price358.budget
