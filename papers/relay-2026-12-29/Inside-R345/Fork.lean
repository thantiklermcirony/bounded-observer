import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.LinearCombination

/-!
R345. Exact occupation readout on a programmed four-site star.
The first argument of a ket is the hub. The other arguments are
the data, helper and record leaves in that order.
-/

namespace Fork345

noncomputable section

open Complex

abbrev Ket := Bool → Bool → Bool → Bool → ℂ

inductive Leaf where
  | data | helper | record

open Leaf

def t : ℂ := (↑(Real.sqrt 2) : ℂ)⁻¹

theorem half : t ^ 2 = 1 / 2 := by
  unfold t
  rw [inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by norm_num), Complex.ofReal_ofNat, one_div]

/-- For unequal occupations the partner has the two bits interchanged. -/
def gate (e : Leaf) (v : Ket) : Ket := fun h d x y =>
  match e with
  | data => if h = d then v h d x y else t * (v h d x y + I * v d h x y)
  | helper => if h = x then v h d x y else t * (v h d x y + I * v x d h y)
  | record => if h = y then v h d x y else t * (v h d x y + I * v y d x h)

/-- This map abbreviates two successive applications of the same gate. -/
def exchange (e : Leaf) (v : Ket) : Ket := fun h d x y =>
  match e with
  | data => if h = d then v h d x y else I * v d h x y
  | helper => if h = x then v h d x y else I * v x d h y
  | record => if h = y then v h d x y else I * v y d x h

theorem mix_twice (a b : ℂ) :
    t * (t * (a + I * b) + I * (t * (b + I * a))) = I * b := by
  linear_combination (a + I * b + I * (b + I * a)) * half + a / 2 * Complex.I_mul_I

theorem twice (e : Leaf) (v : Ket) : gate e (gate e v) = exchange e v := by
  funext h d x y
  cases e <;> cases h <;> cases d <;> cases x <;> cases y <;>
    simp [gate, exchange, mix_twice]

/-- The chronological gate list is 2 1 1 3 3 2 2 1. -/
def word (v : Ket) : Ket :=
  gate data (gate helper (gate helper (gate record
    (gate record (gate data (gate data (gate helper v)))))))

def ket (a b c f : Bool) : Ket := fun h d x y =>
  if h = a ∧ d = b ∧ x = c ∧ y = f then 1 else 0

theorem simplified (v : Ket) :
    word v = gate data (exchange helper (exchange record
      (exchange data (gate helper v)))) := by
  rw [word, twice, twice, twice]

/-- Both data values leave the data spin undisturbed and produce a
matching record. The hub carries the complementary occupation. -/
theorem record_bit (b : Bool) :
    word (ket true b false false) =
      (if b then I else (-1 : ℂ)) • ket (!b) b false b := by
  rw [simplified]
  funext h d x y
  cases b <;> cases h <;> cases d <;> cases x <;> cases y <;>
    simp [gate, exchange, ket] <;> ring_nf <;> simp [half, Complex.I_sq]
  ring

/-- The gate acts linearly on arbitrary amplitudes. -/
theorem gate_linear (e : Leaf) (a b : ℂ) (v w : Ket) :
    gate e (a • v + b • w) = a • gate e v + b • gate e w := by
  funext h d x y
  cases e <;> simp [gate] <;> split <;> ring

/-- The output of a coherent data input keeps both branch phases. -/
theorem coherent (a b : ℂ) :
    word (a • ket true false false false + b • ket true true false false) =
    (-a) • ket true false false false + (b * I) • ket false true false true := by
  simp only [word, gate_linear]
  change a • word (ket true false false false) + b • word (ket true true false false) = _
  rw [record_bit false, record_bit true]
  simp [smul_smul]

#print axioms half
#print axioms mix_twice
#print axioms twice
#print axioms simplified
#print axioms record_bit
#print axioms gate_linear
#print axioms coherent

end

end Fork345
