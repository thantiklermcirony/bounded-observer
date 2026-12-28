import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring

/-!
R346. A coherent two-site parity meter with a prepared pointer.

The sites of a ket are p, L, R, q in that order. The pointer starts in 10.
The two half exchanges, the switched full exchanges with common sign and
their inverses, the blank and the final pointer read are supplied operations.
The pulse sequence does not assert that the uncontrolled square has them.
-/

namespace Meter346

noncomputable section

open Complex
open scoped ComplexConjugate

abbrev Ket := Bool → Bool → Bool → Bool → ℂ
abbrev Input := Bool → Bool → ℂ

def t : ℂ := (↑(Real.sqrt 2) : ℂ)⁻¹

theorem half : t ^ 2 = 1 / 2 := by
  unfold t
  rw [inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by norm_num), Complex.ofReal_ofNat, one_div]

def launch (f : Input) : Ket := fun p a b q =>
  if p = true ∧ q = false then f a b else 0

def splitPQ (v : Ket) : Ket := fun p a b q =>
  if p = q then v p a b q else t * (v p a b q - I * v q a b p)

def splitRQ (v : Ket) : Ket := fun p a b q =>
  if b = q then v p a b q else t * (v p a b q - I * v p a q b)

/-- The phase on an unequal pair is +i or -i. Equal pairs are fixed. -/
def w (s : Bool) : ℂ := if s then I else -I

def swapPL (s : Bool) (v : Ket) : Ket := fun p a b q =>
  if p = a then v p a b q else w s * v a p b q

def swapLR (s : Bool) (v : Ket) : Ket := fun p a b q =>
  if a = b then v p a b q else w s * v p b a q

def carry (s : Bool) (v : Ket) : Ket := swapLR s (swapPL s v)

def undo (s : Bool) (v : Ket) : Ket := swapPL (!s) (swapLR (!s) v)

theorem inverse (s : Bool) (v : Ket) : undo s (carry s v) = v := by
  funext p a b q
  cases p <;> cases a <;> cases b <;> cases s <;>
    simp [undo, carry, swapPL, swapLR, w, ← mul_assoc, Complex.I_mul_I]

def meter (s : Bool) (v : Ket) : Ket :=
  undo s (splitRQ (carry s (splitPQ v)))

/-- Disjoint pointer outputs with one common phase for each parity.
The input is an arbitrary complex amplitude table, including superpositions. -/
theorem coherent (s : Bool) (f : Input) (p a b q : Bool) :
    meter s (launch f) p a b q =
      if a = b then (if p = true ∧ q = false then f a b else 0)
      else (if p = false ∧ q = true then -I * f a b else 0) := by
  cases p <;> cases a <;> cases b <;> cases q <;> cases s <;>
    simp [meter, undo, carry, splitPQ, splitRQ, swapPL, swapLR, w, launch] <;>
    ring_nf <;> simp [half, Complex.I_sq] <;> ring

def ket (u x y v : Bool) : Ket := fun p a b q =>
  if p = u ∧ a = x ∧ b = y ∧ q = v then 1 else 0

theorem basis (s a b : Bool) :
    meter s (ket true a b false) =
      if a = b then ket true a b false else (-I) • ket false a b true := by
  let f : Input := fun x y => if x = a ∧ y = b then 1 else 0
  have start : ket true a b false = launch f := by
    funext p x y q
    cases p <;> cases q <;> simp [ket, launch, f]
  rw [start]
  funext p x y q
  rw [coherent]
  cases p <;> cases q <;> cases a <;> cases b <;> cases x <;> cases y <;>
    simp [ket, launch, f]

/-- Reading q selects the odd branch exactly when q is occupied. -/
def mask (q : Bool) (f : Input) : Input := fun a b =>
  if (a != b) = q then f a b else 0

theorem branch (s q : Bool) (f : Input) (a b : Bool) :
    meter s (launch f) (!q) a b q =
      (if q then -I else 1) * mask q f a b := by
  rw [coherent]
  cases q <;> cases a <;> cases b <;> simp [mask]

/-- On every outer product the two common phases cancel. The surviving
matrix elements are exactly those of the parity projection on both sides.
Separate amplitudes f and g also allow other, untouched systems as labels. -/
theorem luders (s q : Bool) (f g : Input) (a b c d : Bool) :
    meter s (launch f) (!q) a b q * conj (meter s (launch g) (!q) c d q) =
      mask q f a b * conj (mask q g c d) := by
  rw [branch, branch]
  cases q
  · simp
  · simp only [ite_true, map_mul, map_neg, Complex.conj_I, neg_neg]
    rw [mul_mul_mul_comm]
    simp [Complex.I_mul_I]

end

end Meter346

#print axioms Meter346.half
#print axioms Meter346.inverse
#print axioms Meter346.coherent
#print axioms Meter346.basis
#print axioms Meter346.branch
#print axioms Meter346.luders
