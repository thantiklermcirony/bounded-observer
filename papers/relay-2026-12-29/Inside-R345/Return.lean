import InsideKernel.Law
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring

/-!
R345. The programmed square as a prepared return in a whole matrix room.

The first ten lemmas establish the four-site orbit.
The matrix columns below are the actual sixth iterates. The pulse, launch
and choice of sites are specified here and do not follow from the Law.
-/

namespace Return345

noncomputable section

open InsideKernel.Reconstruction
open Complex

abbrev Ket := Bool → Bool → Bool → Bool → ℂ

def ket (a b c d : Bool) : Ket := fun w x y z =>
  if w = a ∧ x = b ∧ y = c ∧ z = d then 1 else 0

def t : ℂ := (↑(Real.sqrt 2) : ℂ)⁻¹

theorem half : t ^ 2 = 1 / 2 := by
  unfold t
  rw [inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by norm_num), Complex.ofReal_ofNat, one_div]

inductive Edge where
  | e01 | e23 | e12 | e30

open Edge

/-- Equal occupations stay fixed. Unequal ones mix with the exchanged string. -/
def gate (e : Edge) (v : Ket) : Ket := fun w x y z =>
  match e with
  | e01 => if w = x then v w x y z else t * (v w x y z + I * v x w y z)
  | e23 => if y = z then v w x y z else t * (v w x y z + I * v w x z y)
  | e12 => if x = y then v w x y z else t * (v w x y z + I * v w y x z)
  | e30 => if z = w then v w x y z else t * (v w x y z + I * v z x y w)

def U (v : Ket) : Ket := gate e30 (gate e12 (gate e23 (gate e01 v)))

def A := ket true false false false
def B := ket true true false false

def A₁ : Ket := (1/2 : ℂ) •
  (A + I • ket false true false false - ket false false true false +
    I • ket false false false true)

def A₃ : Ket := (1/2 : ℂ) •
  (A - I • ket false true false false - ket false false true false -
    I • ket false false false true)

def B₁ : Ket := (1/2 : ℂ) •
  (B + I • ket true false true false + I • ket false true false true -
    ket false false true true)

def B₂ : Ket := (1/2 : ℂ) •
  (B - ket false true true false - ket true false false true -
    ket false false true true)

theorem first_A : U A = A₁ := by
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, A₁, A, ket] <;> ring_nf <;> simp [half] <;> ring

theorem second_A : U^[2] A = -ket false false true false := by
  change U (U A) = _
  rw [first_A]
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, A₁, A, ket] <;> ring_nf <;> simp [half]
  ring

theorem third_A : U^[3] A = A₃ := by
  rw [Function.iterate_succ_apply', second_A]
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, A₃, A, ket] <;> ring_nf <;> simp [half] <;> ring

theorem fourth_A : U^[4] A = A := by
  rw [Function.iterate_succ_apply', third_A]
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, A₃, A, ket] <;> ring_nf <;> simp [half]
  ring

theorem sixth_A : U^[6] A = -ket false false true false := by
  rw [show 6 = 2 + 4 by rfl, Function.iterate_add_apply, fourth_A, second_A]

theorem first_B : U B = B₁ := by
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, B₁, B, ket] <;> ring_nf <;> simp [half] <;> ring

theorem second_B : U^[2] B = B₂ := by
  change U (U B) = _
  rw [first_B]
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, B₁, B₂, B, ket, -mul_eq_zero] <;> ring_nf <;> simp [half] <;> ring

theorem third_B : U^[3] B = B := by
  rw [Function.iterate_succ_apply', second_B]
  funext w x y z
  cases w <;> cases x <;> cases y <;> cases z <;>
    simp [U, gate, B₂, B, ket, -mul_eq_zero] <;> ring_nf <;> simp [half, show t ^ 4 = 1/4 by
      rw [show 4 = 2 * 2 by rfl, pow_mul, half]
      ring] <;> ring

theorem sixth_B : U^[6] B = B := by
  rw [show 6 = 3 + 3 by rfl, Function.iterate_add_apply, third_B, third_B]

/-! The full matrix algebra and the count of each string. -/

open scoped ComplexOrder

abbrev Bits := Bool × Bool × Bool × Bool
abbrev Room := Matrix Bits Bits ℂ

def point (j : Bits) : Room := Matrix.single j j 1

/-- Realize the whole return on the sixteen-dimensional space. -/
theorem whole : Law (Matrix.trace : Room → ℂ) := by
  apply (one_law_iff_quantum _).mpr
  let e := Fintype.equivFin Bits
  refine ⟨_, ⟨⟨⟨fun a => a.submatrix e.symm e.symm, ?_⟩, fun a b => ?_⟩,
    fun a => ?_⟩, fun a => ?_⟩
  · rw [Matrix.submatrix_one_equiv]
  · rw [Matrix.submatrix_mul_equiv]
  · rfl
  · exact e.symm.sum_comp (fun i => a i i)

theorem point_projector (j : Bits) :
    star (point j) = point j ∧ point j * point j = point j ∧
    (point j).trace = 1 := by
  simp only [point, Matrix.star_eq_conjTranspose, Matrix.conjTranspose_single, star_one,
    Matrix.single_mul_single_same, one_mul, Matrix.trace_single_eq_same, and_self]

theorem point_positive (j : Bits) : (point j).PosSemidef := by
  have h := Matrix.posSemidef_conjTranspose_mul_self (point j)
  rwa [← Matrix.star_eq_conjTranspose, (point_projector j).1, (point_projector j).2.1] at h

theorem complete : (∑ j : Bits, point j) = 1 := Matrix.sum_single_one

/-- Every whole satisfying the Law counts all point preparations alike. -/
theorem same_count {W : Room → ℂ} (hw : Law W) (i j : Bits) :
    W (point i) = W (point j) := by
  have h := hw.start (Matrix.single i j 1) (Matrix.single j i 1)
  simpa only [point, Matrix.single_mul_single_same, one_mul] using h

def launch (x : Bool) : Bits := (true, x, false, false)
def finish (x : Bool) : Bits := (x, x, !x, false)

def initial (j : Bits) : Ket := ket j.1 j.2.1 j.2.2.1 j.2.2.2

/-- One column for each of the sixteen inputs. -/
def M : Room := Matrix.of fun i j =>
  (U^[6] (initial j)) i.1 i.2.1 i.2.2.1 i.2.2.2

theorem column (x : Bool) (i : Bits) :
    M i (launch x) = if i = finish x then (if x then (1 : ℂ) else -1) else 0 := by
  rcases i with ⟨w,p,y,z⟩
  cases x
  · change (U^[6] A) w p y z = _
    rw [sixth_A]
    simp [finish, ket]
    split <;> simp
  · change (U^[6] B) w p y z = _
    rw [sixth_B]
    simp [finish, B, ket]

theorem transport_entry (T : Room) (i j k : Bits) :
    (T * point k * star T) i j = T i k * star (T j k) := by
  rw [point, Matrix.star_eq_conjTranspose, Matrix.mul_apply, Finset.sum_eq_single k]
  · rw [Matrix.mul_single_apply_same, mul_one, Matrix.conjTranspose_apply]
  · intro l _ h
    rw [Matrix.mul_single_apply_of_ne _ _ _ _ _ h, zero_mul]
  · exact fun h => (h (Finset.mem_univ _)).elim

/-- The relative minus sign cancels in each prepared rank-one density. -/
theorem transport (x : Bool) :
    M * point (launch x) * star M = point (finish x) := by
  ext i j
  rw [transport_entry, column, column]
  by_cases hi : i = finish x <;> by_cases hj : j = finish x <;>
    cases x <;> simp [point, Matrix.single_apply, hi, hj] <;> grind

/-- Test membership of an arbitrary set of output strings. -/
def test (q : Bits → Bool) : Room := Matrix.diagonal fun i => if q i then 1 else 0

theorem choose (q : Bits → Bool) (j : Bits) :
    test q * point j = if q j then point j else 0 := by
  ext i k
  rw [test, Matrix.diagonal_mul]
  by_cases h : i = j
  · subst i
    cases q j <;> simp
  · cases q j <;> simp [point, Ne.symm h]

/-- The Law compares the returned point with the launched point. It does
not assert that an arbitrary whole has the calibration of the trace. -/
theorem return_event {W : Room → ℂ} (hw : Law W) (x : Bool) (q : Bits → Bool) :
    W (test q * (M * point (launch x) * star M)) =
      if q (finish x) then W (point (launch x)) else W 0 := by
  rw [transport, choose, apply_ite W, same_count hw (finish x) (launch x)]

theorem trace_event (x : Bool) (q : Bits → Bool) :
    Matrix.trace (test q * (M * point (launch x) * star M)) =
      if q (finish x) then 1 else 0 := by
  rw [return_event whole, (point_projector _).2.2, Matrix.trace_zero]

theorem return_point {W : Room → ℂ} (hw : Law W) (x : Bool) (i : Bits) :
    W (point i * (M * point (launch x) * star M)) =
      if i = finish x then W (point (launch x)) else W 0 := by
  rw [transport]
  split
  · next h => rw [h, (point_projector _).2.1, same_count hw (finish x) (launch x)]
  · next h =>
    have zero : point i * point (finish x) = 0 :=
      Matrix.single_mul_single_of_ne _ i _ _ h _
    rw [zero]

/-- Same four-site room and same six ticks for both choices of the data.
Every final string has a specified prepared return. -/
theorem square :
    Law (Matrix.trace : Room → ℂ) ∧
    ∀ (x : Bool) (i : Bits),
      Matrix.trace (point i * (M * point (launch x) * star M)) =
        if i = finish x then 1 else 0 := by
  refine ⟨whole, fun x i => ?_⟩
  rw [return_point whole, (point_projector _).2.2, Matrix.trace_zero]

/-- Sites 0 and 1 carry the same bit, jointly, with full prepared weight. -/
theorem joint (x : Bool) :
    Matrix.trace (test (fun i => (i.1 == x) && (i.2.1 == x)) *
      (M * point (launch x) * star M)) = 1 := by
  rw [trace_event]
  simp [finish]

end

end Return345

#print axioms Return345.half
#print axioms Return345.first_A
#print axioms Return345.second_A
#print axioms Return345.third_A
#print axioms Return345.fourth_A
#print axioms Return345.sixth_A
#print axioms Return345.first_B
#print axioms Return345.second_B
#print axioms Return345.third_B
#print axioms Return345.sixth_B
#print axioms Return345.whole
#print axioms Return345.point_projector
#print axioms Return345.point_positive
#print axioms Return345.complete
#print axioms Return345.same_count
#print axioms Return345.column
#print axioms Return345.transport_entry
#print axioms Return345.transport
#print axioms Return345.choose
#print axioms Return345.return_event
#print axioms Return345.trace_event
#print axioms Return345.return_point
#print axioms Return345.square
#print axioms Return345.joint
