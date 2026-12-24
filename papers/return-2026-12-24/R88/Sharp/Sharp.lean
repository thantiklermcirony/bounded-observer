import Horizon
namespace Horizon

theorem snoc (w : Word) (n : Nat) :
    w ++ [false] ∈ words (n+1) ↔ w ∈ words n := by
  induction n generalizing w with
  | zero =>
    cases w with
    | nil => decide
    | cons b v => simp [words]
  | succ n ih =>
    cases w with
    | nil => simp [words]
    | cons b v =>
      have eq : showBit (v ++ [false]) = showBit v := by cases v <;> rfl
      rw [List.cons_append, valid, valid (n:=n),ih,eq]

def shift (c : Bool) (w : Word) : Word := event c (showBit w) :: w
theorem shiftGood {w : Word} {h} (hw : w ∈ words h) (c : Bool) :
    shift c w ∈ words (h+1) := by
  apply valid.mpr
  refine ⟨hw,?_⟩
  cases r : showBit w <;> simp [event]

abbrev Space (h : Nat) := ↥(words (h+1))
theorem extend (h : Nat) (c : Bool) :
    ∃ p : Equiv.Perm (Space h), ∀ x : Space h, ∀ w : Word,
       x.val = w ++ [false] → (p x).val = shift c w := by
  let left : ↥(words h) → Space h := fun w => ⟨w.val ++ [false],(snoc _ _).mpr w.property⟩
  let right : ↥(words h) → Space h := fun w => ⟨shift c w.val,shiftGood w.property c⟩
  have inj : Function.Injective left := by
    intro x y e
    exact Subtype.ext (List.append_cancel_right (congrArg Subtype.val e))
  have inj' : Function.Injective right := by
    intro x y e
    exact Subtype.ext (List.cons.inj (congrArg Subtype.val e)).2
  obtain ⟨p,hp⟩ := Equiv.Perm.exists_extending_pair left right inj inj'
  refine ⟨p,?_⟩
  intro x w hx
  have hw := x.property
  rw [hx] at hw
  let a : ↥(words h) := ⟨w,(snoc _ _).mp hw⟩
  have e : x = left a := Subtype.ext hx
  rw [e,hp]

theorem initial (h : Nat) (b : Bool) : b :: List.replicate h false ∈ words (h+1) := by
  induction h with
  | zero => simp [showBit,words]
  | succ n ih =>
    rw [List.replicate_succ',← List.cons_append]
    exact (snoc _ _).mpr ih

theorem upper (h : Nat) : ∃ D : Machine (Space h), works D h := by
  choose p hp using extend h
  let D : Machine (Space h) :=
    ⟨fun b => ⟨b::List.replicate h false, initial h b⟩, fun x => showBit x.val, p⟩
  have inv (k : Nat) (x : Space h) (a : Bool) (u : Word)
      (e : x.val = a :: (u ++ List.replicate k false)) : tracks D k x a := by
    induction k generalizing x a u with
    | zero =>
      rw [tracks]
      change showBit x.val = a
      rw [e]; rfl
    | succ k ih =>
      rw [tracks]
      constructor
      · change showBit x.val = a
        rw [e]; rfl
      · intro c
        apply ih (u:=a::u)
        have z : x.val = (a :: (u ++ List.replicate k false)) ++ [false] := by
          rw [e, List.replicate_succ', List.cons_append, List.append_assoc]
        exact hp c x _ z
  exact ⟨D,fun b => inv h (D.start b) b [] rfl⟩

theorem sharp (h : Nat) : Fintype.card (Space h) = Nat.fib (h+3) ∧
    (∃ D : Machine (Space h), works D h) ∧
    ∀ (S : Type) [Fintype S] (D : Machine S), works D h → Fintype.card (Space h) ≤ Fintype.card S := by
  have size : Fintype.card (Space h) = Nat.fib (h+3) := by
    rw [Fintype.card_coe, count]
  refine ⟨size,upper h,?_⟩
  intro S _ D hd
  rw [size]
  exact lower D hd

end Horizon
#print axioms Horizon.snoc
#print axioms Horizon.shiftGood
#print axioms Horizon.extend
#print axioms Horizon.initial
#print axioms Horizon.upper
#print axioms Horizon.sharp
