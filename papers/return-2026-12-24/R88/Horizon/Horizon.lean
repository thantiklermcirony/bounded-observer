import Mathlib.Data.Nat.Fib.Basic
import Mathlib.Logic.Equiv.Fintype
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.Fintype.Card

/- Legal histories are in reverse chronological order. The head is current.
   A false command clears the visible bit. A true command complements it. -/
namespace Horizon
open Finset
abbrev Word := List Bool
def showBit (w : Word) := w.headD false
def event (c b : Bool) := c && !b
def words : Nat → Finset Word
  | 0 => {[]}
  | n+1 => (words n).image (List.cons false) ∪
    ((words n).filter (fun w => showBit w = false)).image (List.cons true)

theorem valid {n : Nat} {b : Bool} {w : Word} :
    b :: w ∈ words (n+1) ↔ w ∈ words n ∧ (b = false ∨ showBit w = false) := by
  cases b <;> simp [words]

theorem split {n : Nat} {w : Word} (hw : w ∈ words (n+1)) :
    ∃ b v, w = b::v ∧ v ∈ words n ∧ (b = false ∨ showBit v = false) := by
  cases w with
  | nil => simp [words] at hw
  | cons b v => exact ⟨b,v,rfl,valid.mp hw⟩

theorem length_eq {n} {w : Word} (hw : w ∈ words n) : w.length = n := by
  induction n generalizing w with
  | zero => simp [words] at hw; simp [hw]
  | succ n ih =>
    obtain ⟨b,v,rfl,hv,_⟩ := split hw
    simp [ih hv]

theorem zeroSet (n : Nat) :
    (words (n+1)).filter (fun w => showBit w = false) =
      (words n).image (List.cons false) := by
  ext w
  cases w with
  | nil => simp [words]
  | cons b v => cases b <;> simp [showBit, valid]

theorem count (n : Nat) : (words n).card = Nat.fib (n+2) := by
  induction n using Nat.twoStepInduction with
  | zero => decide
  | one => decide
  | more n ih jh =>
    have dis : Disjoint ((words (n+1)).image (List.cons false))
        (((words (n+1)).filter (fun w => showBit w = false)).image (List.cons true)) := by
      rw [disjoint_left]
      rintro w hw hp
      obtain ⟨x,_,rfl⟩ := mem_image.mp hw
      simp at hp
    have inj (b : Bool) : Function.Injective (@List.cons Bool b) := fun _ _ h => (List.cons.inj h).2
    rw [words, card_union_of_disjoint dis, zeroSet, card_image_of_injective _ (inj false),
      card_image_of_injective _ (inj true), card_image_of_injective _ (inj false), jh, ih,
      Nat.fib_add_two (n:=n+2), add_comm]

variable {S : Type}
structure Machine (S : Type) where
  start : Bool → S
  read : S → Bool
  act : Bool → Equiv.Perm S
variable (D : Machine S)

def tracks : Nat → S → Bool → Prop
  | 0, s, b => D.read s = b
  | t+1, s, b => D.read s = b ∧ ∀ c, tracks t (D.act c s) (event c b)
def works (h : Nat) := ∀ b, tracks D h (D.start b) b

def sample : Word → S
  | [] => D.start false
  | [b] => D.start b
  | b::a::w => D.act b (sample (a::w))

theorem realizes {h} (ok : works D h) {t k : Nat} {w : Word}
    (hw : w ∈ words (t+1)) (e : t+k=h) : tracks D k (sample D w) (showBit w) := by
  induction t generalizing k w with
  | zero =>
    obtain ⟨b,v,rfl,hv,_⟩ := split hw
    simp [words] at hv
    subst v
    rw [Nat.zero_add] at e
    subst k
    exact ok b
  | succ t ih =>
    obtain ⟨b,v,rfl,hv,hb⟩ := split hw
    have r := ih hv (k:=k+1) (by omega)
    rw [tracks] at r
    have b' : event b (showBit v) = b := by
      rcases hb with h0|h0
      · simp [event,h0]
      · simp [event,h0]
    have f := r.2 b
    rw [b'] at f
    obtain ⟨a,u,rfl,_⟩ := split hv
    exact f

theorem unique {h} (ok : works D h) {t : Nat} (ht : t ≤ h) :
    Set.InjOn (sample D) ↑(words (t+1)) := by
  induction t with
  | zero =>
    intro v hv w hw eq
    obtain ⟨b,y,rfl,hy,_⟩ := split hv
    obtain ⟨c,z,rfl,hz,_⟩ := split hw
    simp [words] at hy hz
    subst y; subst z
    have u (a : Bool) : D.read (sample D [a]) = a := by
      have r := ok a
      cases h <;> simp only [tracks] at r
      · exact r
      · exact r.1
    rw [← u b, ← u c, eq]
  | succ t ih =>
    intro v hv w hw eq
    have r (x : Word) (hx : x ∈ words (t+1+1)) :
        D.read (sample D x) = showBit x := by
      have a := realizes D ok hx (k:=h-(t+1)) (by omega)
      cases he : h-(t+1) with
      | zero => rw [he, tracks] at a; exact a
      | succ k => rw [he, tracks] at a; exact a.1
    have bq := (r v hv).symm.trans ((congrArg D.read eq).trans (r w hw))
    obtain ⟨b,y,rfl,hy,_⟩ := split hv
    obtain ⟨c,z,rfl,hz,_⟩ := split hw
    change b=c at bq
    subst c
    obtain ⟨a,u,rfl,_⟩ := split hy
    obtain ⟨d,v,rfl,_⟩ := split hz
    have p := (D.act b).injective (show D.act b (sample D (a::u)) = D.act b (sample D (d::v)) from eq)
    exact congrArg (List.cons b) (ih (by omega) hy hz p)

theorem lower [Fintype S] {h} (ok : works D h) :
    Nat.fib (h+3) ≤ Fintype.card S := by
  classical
  have a := Finset.card_le_univ ((words (h+1)).image (sample D))
  rw [Finset.card_image_iff.mpr (unique D ok le_rfl),count] at a
  exact a

end Horizon
#print axioms Horizon.valid
#print axioms Horizon.split
#print axioms Horizon.length_eq
#print axioms Horizon.zeroSet
#print axioms Horizon.count
#print axioms Horizon.realizes
#print axioms Horizon.unique
#print axioms Horizon.lower
