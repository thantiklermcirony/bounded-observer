import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- The observer is a cut of a six-tick loop. The first two proofs
   check gate cancellation for arbitrary maps obeying the listed
   identities, including unitary maps on coherent state vectors.
   Other lemmas check the bit actions and the energy accounting. -/
namespace FiniteMemory

inductive Clock where
  | start | record | display | hold | clear | undo

open Clock
variable {S : Type}

def tick (u w d v : S → S) : Clock × S → Clock × S
  | (start,x) => (record,u x)
  | (record,x) => (display,w x)
  | (display,x) => (hold,d x)
  | (hold,x) => (clear,d x)
  | (clear,x) => (undo,w x)
  | (undo,x) => (start,v x)

def six (f : S → S) (x : S) := f (f (f (f (f (f x)))))

theorem closed (u w d v : S → S)
    (hu : ∀ x, v (u x) = x) (hv : ∀ x, u (v x) = x)
    (hw : ∀ x, w (w x) = x) (hd : ∀ x, d (d x) = x)
    (s : Clock × S) : six (tick u w d v) s = s := by
  obtain ⟨i,x⟩ := s
  cases i <;> simp [six, tick, hu, hv, hw, hd]

theorem changing (u w d v : S → S)
    (hw : ∀ x, w (w x) = x) (hd : ∀ x, d (d x) = x)
    (x : S) : six (tick u w d v) (start,x) = (start,v (u x)) := by
  simp [six, tick, hw, hd]

theorem repeat_closed (u w d v : S → S)
    (hu : ∀ x, v (u x) = x) (hv : ∀ x, u (v x) = x)
    (hw : ∀ x, w (w x) = x) (hd : ∀ x, d (d x) = x)
    (s : Clock × S) (n : ℕ) : (six (tick u w d v))^[n] s = s := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply, closed u w d v hu hv hw hd, ih]

def writeBit (a : Bool × Bool × Bool) : Bool × Bool × Bool :=
  (a.1, xor a.2.1 a.1, a.2.2)

def showBit (a : Bool × Bool × Bool) : Bool × Bool × Bool :=
  (a.1, a.2.1, xor a.2.2 a.2.1)

theorem output (b : Bool) :
    showBit (writeBit (b,false,false)) = (b,b,b) := by
  cases b <;> rfl

theorem reset (a : Bool × Bool × Bool) :
    writeBit (writeBit a) = a ∧ showBit (showBit a) = a := by
  obtain ⟨x,y,z⟩ := a
  cases x <;> cases y <;> cases z <;> exact ⟨rfl,rfl⟩

theorem tagged (s : ℝ) :
    s^2+(1-s)^2+2*s*(1-s)=1 := by ring

theorem budget (a b g p : ℝ) (h : g = a-b) :
    (1-p)*a + p*b + p*g = a := by rw [h]; ring

theorem positive_neutral {a b e : ℝ} (ha : 0 ≤ a)
    (ha' : a^2 = 328) (hb : b^2 = 260) (he : e^2 = 89/25) :
    0 < a-b-e := by
  have x : 181/10 < a := by nlinarith
  have y : b < 1613/100 := by nlinarith
  have z : e < 189/100 := by nlinarith
  linarith

theorem positive_pair {a b e : ℝ} (ha : 0 ≤ a)
    (ha' : a^2 = 328) (hb : b^2 = 200) (he : e^2 = 89/25) :
    0 < a-b-2*e := by
  have x : 181/10 < a := by nlinarith
  have y : b < 1415/100 := by nlinarith
  have z : e < 189/100 := by nlinarith
  linarith

#print axioms closed
#print axioms changing
#print axioms repeat_closed
#print axioms output
#print axioms reset
#print axioms tagged
#print axioms budget
#print axioms positive_neutral
#print axioms positive_pair

end FiniteMemory
