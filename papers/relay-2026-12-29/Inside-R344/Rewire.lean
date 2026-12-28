import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring

/-!
R344. One matched two-level block, with the signal indices left open.

The low string is false and the high string is true. The two exchange
numerators p, q are independent complex numbers. For the physical
reader use a unit phase and its conjugate. For the source use p = q = 1.
The algebra applies more generally and makes no positivity claim for
arbitrary parameters or arbitrary wire multipliers.
-/

namespace Rewire344

noncomputable section

open Finset

abbrev Block := Bool → Bool → Bool → Bool → ℂ
abbrev Wire := Bool → Bool → ℂ

/-- Ordered indices (i,r,k,s) label the row (i,r) and column (k,s). -/
def exchange (p q : ℂ) : Block
  | true, false, false, true => p
  | false, true, true, false => q
  | _, _, _, _ => 0

/-- The Bell block. -/
def B (p q : ℂ) : Block := fun i r k s =>
  if i = k ∧ r = s then (if i = r then 0 else 1 / 2)
  else exchange p q i r k s / 2

/-- The separable block for physical exchange phases. -/
def S (p q : ℂ) : Block := fun i r k s =>
  if i = k ∧ r = s then 1 / 4 else exchange p q i r k s / 4

def identityEffect : Block := fun i r k s =>
  if i = k ∧ r = s then 1 else 0

/-- Open signal indices (i,k) at the source and (t,u) at the reader. -/
def K (ρ E : Block) (w : Wire) (i k t u : Bool) : ℂ :=
  ∑ r, ∑ s, ρ i r k s * w r s * E u s t r

/-- Equal diagonal multipliers suffice. Off-diagonal multipliers need
no relation to one another. -/
theorem yes (a b p q : ℂ) (w : Wire) (hw : w false false = w true true)
    (i k t u : Bool) :
    K (S a b) (B p q) w i k t u = K (B a b) (S p q) w i k t u := by
  cases i <;> cases k <;> cases t <;> cases u <;>
    simp [K, B, S, exchange, hw] <;> ring

/-- The same equality for the total of both outcomes. -/
theorem total (a b : ℂ) (w : Wire) (hw : w false false = w true true)
    (i k t u : Bool) :
    K (S a b) identityEffect w i k t u = K (B a b) identityEffect w i k t u := by
  cases i <;> cases k <;> cases t <;> cases u <;>
    simp [K, B, S, exchange, identityEffect, hw] <;> ring

theorem complement (ρ E : Block) (w : Wire) (i k t u : Bool) :
    K ρ (identityEffect - E) w i k t u =
      K ρ identityEffect w i k t u - K ρ E w i k t u := by
  simp only [K, Pi.sub_apply, mul_sub, sum_sub_distrib]

/-- The no effect is the complement on this block. -/
theorem no (a b p q : ℂ) (w : Wire) (hw : w false false = w true true)
    (i k t u : Bool) :
    K (S a b) (identityEffect - B p q) w i k t u =
      K (B a b) (identityEffect - S p q) w i k t u := by
  rw [complement, complement, total a b w hw, yes a b p q w hw]

/-- The two physical sources and both outcomes for any unit-diagonal wire. -/
theorem both_outcomes (p q : ℂ) (w : Wire) (hw : ∀ r, w r r = 1)
    (i k t u : Bool) :
    K (S 1 1) (B p q) w i k t u = K (B 1 1) (S p q) w i k t u ∧
    K (S 1 1) (identityEffect - B p q) w i k t u =
      K (B 1 1) (identityEffect - S p q) w i k t u := by
  have h := (hw false).trans (hw true).symm
  exact ⟨yes 1 1 p q w h i k t u, no 1 1 p q w h i k t u⟩

/-- A single open entry detects unequal diagonal weights. -/
theorem diagonal_gap (a b p q : ℂ) (w : Wire) :
    K (S a b) (B p q) w false false true true -
    K (B a b) (S p q) w false false true true =
      (w false false - w true true) / 8 := by
  simp [K, B, S, exchange]
  ring

/-- Exact boundary of the yes-array equality for entrywise multipliers.
This is a local tensor criterion, without a claim of experimental access. -/
theorem yes_iff (a b p q : ℂ) (w : Wire) :
    (∀ i k t u, K (S a b) (B p q) w i k t u = K (B a b) (S p q) w i k t u) ↔
      w false false = w true true := by
  refine ⟨fun h => ?_, yes a b p q w⟩
  have he := diagonal_gap a b p q w
  rw [h, sub_self] at he
  exact sub_eq_zero.mp ((div_eq_zero_iff.mp he.symm).resolve_right (by norm_num))

#print axioms yes
#print axioms total
#print axioms complement
#print axioms no
#print axioms both_outcomes
#print axioms diagonal_gap
#print axioms yes_iff

end

end Rewire344
