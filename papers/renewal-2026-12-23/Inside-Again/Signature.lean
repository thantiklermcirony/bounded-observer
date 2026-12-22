import Mathlib
import Packing

namespace Signature
open scoped Classical
variable {G : Type*} [AddCommGroup G]
def preserves (S : Set G) (t : G) : Prop := ∀ b : G, b ∈ S ↔ b+t ∈ S

def stabilizer (S : Set G) : AddSubgroup G where
  carrier := {t | preserves S t}
  zero_mem' := by show preserves S 0;intro b;simp
  add_mem' := by
    intro a b ha hb
    change preserves S a at ha
    change preserves S b at hb
    show preserves S (a+b)
    intro x
    simpa only [add_assoc] using (ha x).trans (hb (x+a))
  neg_mem' := by
    intro a ha
    change preserves S a at ha
    show preserves S (-a)
    intro x
    simpa only [add_assoc,neg_add_cancel,add_zero] using (ha (x + -a)).symm

def signature (S : Set G) (b : G) : Set G := {t | b+t ∈ S}

theorem same (S : Set G) (b c : G) :
    signature S b = signature S c ↔ c-b ∈ stabilizer S := by
  constructor
  · intro h
    show preserves S (c-b)
    intro x
    have hx : b+(x-b) ∈ S ↔ c+(x-b) ∈ S :=
      Set.ext_iff.mp h (x-b)
    rwa [show b+(x-b)=x by abel,show c+(x-b)=x+(c-b) by abel] at hx
  · intro e
    change preserves S (c-b) at e
    ext t
    change b+t ∈ S ↔ c+t ∈ S
    rw [e (b+t),show b+t+(c-b)=c+t by abel]

theorem blocks (S : Set G) (a : G → ℤ) (x y : G)
    (b : ∀ t, t ∈ S ↔ a (x-(t-y))+a t=a x+a y)
    (k : G) (hk : k ∈ stabilizer S) :
    Packing.Good a (AddSubgroup.zmultiples k) x y := by
  intro t
  have ty : (t:G) ∈ stabilizer S := (AddSubgroup.zmultiples_le.mpr hk) t.property
  change preserves S (t:G) at ty
  have hy : y ∈ S := (b y).mpr (by simp)
  have ht := (b (y+(t:G))).mp ((ty y).mp hy)
  simpa using ht

variable {X : Type*} [Fintype X] [DecidableEq X]
theorem forbid (f : X → ℂ) (K : Matrix X X ℂ)
    (h : Matrix.diagonal f * K = K * Matrix.diagonal f) (x y : X)
    (u : f x ≠ f y) : K x y=0 := by
  have e := congrArg (fun M => M x y) h
  simp only [Matrix.diagonal_mul,Matrix.mul_diagonal] at e
  exact (mul_eq_zero.mp (show (f x-f y)*K x y=0 by linear_combination e)).resolve_left
    (sub_ne_zero.mpr u)

theorem phase (d e b c : ℤ) (z : ℂ) (nz : z ≠ 0) (h : z^((d-e)*(b-c))=1) :
    z^(d*(b-c))=z^(e*(b-c)) := by
  rw [sub_mul,zpow_sub₀ nz,div_eq_one_iff_eq (zpow_ne_zero _ nz)] at h
  exact h

end Signature

#print axioms Signature.same
#print axioms Signature.blocks
#print axioms Signature.forbid
#print axioms Signature.phase
