import Mathlib

namespace Parity
variable {G I : Type*} [Zero G] [Add G]

def separatesPairs (q : G → I → Bool) : Prop :=
  ∀ a b c d : G, (∀ i, (q a i).toNat + (q b i).toNat = (q c i).toNat + (q d i).toNat) →
    (a = c ∧ b = d) ∨ (a = d ∧ b = c)

def intersects (q : G → I → Bool) : Prop :=
  ∀ a b : G, a ≠ 0 → b ≠ 0 → ∃ i, q a i = true ∧ q b i = true

theorem sharedBit (a b c d : Bool)
    (h : a.toNat + b.toNat = c.toNat + d.toNat)
    (x : xor a c = true) (y : xor a d = true) : False := by
  revert a b c d
  decide

theorem missedBit (a b : Bool) (h : ¬(a=true ∧ b=true)) :
    (xor a b).toNat = a.toNat + b.toNat := by
  revert a b
  decide

variable {q : G → I → Bool} (zero : ∀ i, q 0 i = false)
  (add : ∀ a b i, q (a+b) i = xor (q a i) (q b i))
  (inj : Function.Injective q)
include zero add in
theorem needed (hp : separatesPairs q) : intersects q := by
  intro a b ha hb
  by_contra h
  push Not at h
  have e : ∀ i, (q 0 i).toNat + (q (a+b) i).toNat = (q a i).toNat + (q b i).toNat := by
    intro i
    rw [zero, add]
    simp only [Bool.toNat_false, zero_add]
    exact missedBit _ _ (fun p => h i p.1 p.2)
  rcases hp 0 (a+b) a b e with k|k
  · exact ha k.1.symm
  · exact hb k.1.symm

include zero add inj in
theorem enough (hp : intersects q) : separatesPairs q := by
  intro a b c d h
  have ne : ∀ x y : G, x ≠ y → x+y ≠ 0 := by
    intro x y e w
    apply e
    apply inj
    funext i
    have k := add x y i
    rw [w,zero] at k
    exact (by decide : ∀ a b : Bool, false = xor a b → a=b) _ _ k
  by_cases ac : a=c
  · left
    refine ⟨ac,inj ?_⟩
    funext i
    have k := h i
    rw [ac] at k
    have z := Nat.add_left_cancel k
    exact (by decide : ∀ a b : Bool, a.toNat=b.toNat → a=b) _ _ z
  by_cases ad : a=d
  · right
    refine ⟨ad,inj ?_⟩
    funext i
    have k := h i
    rw [ad, Nat.add_comm (q c i).toNat] at k
    have z := Nat.add_left_cancel k
    exact (by decide : ∀ a b : Bool, a.toNat=b.toNat → a=b) _ _ z
  obtain ⟨i,hi,hj⟩ := hp _ _ (ne _ _ ac) (ne _ _ ad)
  rw [add] at hi hj
  exact False.elim (sharedBit _ _ _ _ (h i) hi hj)

include zero add inj in
theorem criterion : separatesPairs q ↔ intersects q :=
  ⟨needed zero add, enough zero add inj⟩

end Parity
#print axioms Parity.sharedBit
#print axioms Parity.missedBit
#print axioms Parity.needed
#print axioms Parity.enough
#print axioms Parity.criterion
