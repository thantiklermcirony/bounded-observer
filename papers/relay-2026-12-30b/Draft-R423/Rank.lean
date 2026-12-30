import Mathlib.Data.Nat.Basic

namespace Rank423

def step (v tag : Bool) : Bool := if tag then !v else v

def tagAt (f : ℕ → Bool) (n : ℕ) : Bool := decide (f n ≠ f (n+1))

def read (v : Bool) (tags : ℕ → Bool) : ℕ → Bool
  | 0 => v
  | n+1 => step (read v tags n) (tags n)

theorem roundTrip (b m : Bool) : step (step b m) m = b := by
  cases b <;> cases m <;> rfl

theorem uniqueTag (b c m : Bool) :
    step b m = c ↔ m = decide (b ≠ c) := by
  cases b <;> cases c <;> cases m <;> decide

theorem forward (f : ℕ → Bool) (n : ℕ) :
    step (f n) (tagAt f n) = f (n+1) := by
  exact (uniqueTag _ _ _).mpr rfl

theorem backward (f : ℕ → Bool) (n : ℕ) :
    step (f (n+1)) (tagAt f n) = f n := by
  calc
    _ = step (step (f n) (tagAt f n)) (tagAt f n) := by rw [forward]
    _ = _ := roundTrip _ _

theorem exactAnswer (f : ℕ → Bool) (n : ℕ) :
    read (f 0) (tagAt f) n = f n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [read, ih, forward]

theorem contract (f : ℕ → Bool) (v : Bool) (tags : ℕ → Bool) (N : ℕ) :
    (∀ n ≤ N, read v tags n = f n) ↔
    v = f 0 ∧ ∀ n < N, tags n = tagAt f n := by
  constructor
  · intro h
    refine ⟨h 0 (Nat.zero_le _), ?_⟩
    intro n hn
    have s := h (n+1) hn
    rw [read, h n (Nat.le_of_lt hn)] at s
    exact (uniqueTag _ _ _).mp s
  · rintro ⟨hv, ht⟩ n hn
    induction n with
    | zero => exact hv
    | succ n ih =>
      rw [read, ih (Nat.le_of_lt hn), ht n hn, forward]

theorem messageNecessity {Q K M : Type} (answer : Q → K → Bool)
    (enc : K → M) (dec : Q → M → Bool)
    (h : ∀ q k, dec q (enc k) = answer q k)
    (i j : K) (e : enc i = enc j) (q : Q) :
    answer q i = answer q j := by rw [← h q i, e, h]

theorem profileSuffices {Q K : Type} (answer : Q → K → Bool) :
    ∃ (enc : K → (Q → Bool)) (dec : Q → (Q → Bool) → Bool),
    ∀ q k, dec q (enc k) = answer q k := by
  exact ⟨fun k q => answer q k, fun q m => m q, fun _ _ => rfl⟩

end Rank423

#print axioms Rank423.roundTrip
#print axioms Rank423.uniqueTag
#print axioms Rank423.forward
#print axioms Rank423.backward
#print axioms Rank423.exactAnswer
#print axioms Rank423.contract
#print axioms Rank423.messageNecessity
#print axioms Rank423.profileSuffices
