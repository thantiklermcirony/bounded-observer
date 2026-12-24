import Sharp

namespace Tape
open Horizon
def pair (c x b : Bool) := (b ^^ (c && x)) ^^ c
def step (c x y b : Bool) := b ^^ (c && !x && !y)

theorem compilePair : ∀ c x b, pair c x b = (b ^^ event c x) := by decide
theorem withScratch : ∀ c x y b : Bool,
    let s := pair c x false
    pair c x s = false ∧ pair s y b = step c x y b := by decide
theorem undo : ∀ c x y b : Bool, step c x y (step c x y b) = b := by decide
theorem fresh : ∀ c x : Bool, step c x false false = event c x := by decide
abbrev ok (x b y : Bool) := (b=false ∨ x=false) ∧ (y=false ∨ b=false)
theorem neighbors : ∀ c x y b : Bool, ok x (step c x y b) y ↔ ok x b y := by decide
theorem legal (n : ℕ) (v : Word) (c y b : Bool) :
    y :: step c (showBit v) y b :: v ∈ words (n+2) ↔ y :: b :: v ∈ words (n+2) := by
  simp only [valid, showBit, List.headD_cons]
  rw [and_assoc,and_assoc (a:=v ∈ words n) (b:= b=false ∨ v.headD false=false)]
  exact and_congr_right fun _ => neighbors c _ y b

def logs (b : Bool) : Word → Word
  | [] => [b]
  | c::cs => shift c (logs b cs)

theorem image (h : ℕ) (w : Word) :
    w ∈ words (h+1) ↔ ∃ b cs, List.length cs=h ∧ logs b cs=w := by
  induction h generalizing w with
  | zero =>
    constructor
    · intro hw
      obtain ⟨b,v,rfl,hv,_⟩ := Horizon.split hw
      simp [words] at hv
      subst v
      exact ⟨b,[],rfl,rfl⟩
    · rintro ⟨b,cs,e,rfl⟩
      simp at e
      subst cs
      simp [logs,words,showBit]
  | succ h ih =>
    constructor
    · intro hw
      obtain ⟨c,v,rfl,hv,hc⟩ := Horizon.split hw
      obtain ⟨b,cs,e,he⟩ := (ih v).mp hv
      refine ⟨b,c::cs,by simp [e],?_⟩
      rw [logs,he]
      rcases hc with r|r <;> simp [shift,event,r]
    · rintro ⟨b,cs,e,rfl⟩
      cases cs with
      | nil => simp at e
      | cons c cs =>
        exact shiftGood ((ih _).mpr ⟨b,cs,Nat.succ.inj e,rfl⟩) c

theorem cardinality (h : ℕ) :
    (words (h+1)).card = Nat.fib (h+3) := count (h+1)
end Tape
#print axioms Tape.compilePair
#print axioms Tape.withScratch
#print axioms Tape.undo
#print axioms Tape.fresh
#print axioms Tape.neighbors
#print axioms Tape.legal
#print axioms Tape.image
#print axioms Tape.cardinality
