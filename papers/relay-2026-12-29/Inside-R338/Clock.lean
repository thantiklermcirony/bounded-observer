import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Matrix.Block
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-!
R338. The algebra of a paired clock.

The cycle average used here is the arithmetic mean before and after
a sector swap. The physical identification of that average with a
linear response is a separate premise. Equal sector traces matter.
-/

namespace Clock338
noncomputable section
open Matrix

abbrev Sector := Matrix (Fin 2) (Fin 2) ℂ
abbrev Pair := Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ

def signal (A B : Sector) : Pair := fromBlocks A 0 0 B
def swap : Pair := fromBlocks (0 : Sector) 1 1 (0 : Sector)
def average (A B : Sector) : Pair :=
  (1/2 : ℂ) • (signal A B + swap * signal A B * swap)
def coupled (A B : Sector) (m : ℂ) : Pair :=
  fromBlocks A (m • (1 : Sector)) (m • (1 : Sector)) B

def tr (C : Sector) : ℂ := C 0 0 + C 1 1
def q (C : Sector) : ℂ := C 0 0 ^ 2 + C 0 1 * C 1 0

theorem swap_square : swap^2 = 1 := by
  simp [swap, sq, fromBlocks_multiply]

theorem exchanged (A B : Sector) : swap * signal A B * swap = signal B A := by
  simp [swap, signal, fromBlocks_multiply]

theorem scalar_blocks (t : ℂ) :
    t • (1 : Pair) = signal (t • (1 : Sector)) (t • (1 : Sector)) := by
  rw [← fromBlocks_one (l := Fin 2) (m := Fin 2), fromBlocks_smul, smul_zero]
  rfl

theorem mean (A B : Sector) :
    average A B = signal ((1/2 : ℂ) • (A+B)) ((1/2 : ℂ) • (A+B)) := by
  rw [average, exchanged]
  simp only [signal, fromBlocks_add, fromBlocks_smul, add_zero, smul_zero, add_comm B A]

variable {A B : Sector} {t : ℂ}

theorem scalar_mean : average A B = t • (1 : Pair) ↔ A+B = (2*t) • (1 : Sector) := by
  rw [mean, scalar_blocks]
  simp only [signal, fromBlocks_inj, true_and, and_self]
  constructor
  · intro h
    have e := congrArg (fun C : Sector => (2 : ℂ) • C) h
    simpa only [smul_smul, show (2 : ℂ)*(1/2) = 1 by norm_num, one_smul] using e
  · intro h
    rw [h, smul_smul, show (1/2 : ℂ)*(2*t) = t by ring]

theorem center (h : average A B = t • (1 : Pair)) (m : ℂ) :
    coupled A B m - t • (1 : Pair) =
      coupled (A - t • (1 : Sector)) (-(A - t • (1 : Sector))) m := by
  have hs : A+B = t • (1 : Sector) + t • (1 : Sector) := by
    rw [← add_smul, ← two_mul]
    exact scalar_mean.mp h
  have hb : B = t • (1 : Sector) + t • (1 : Sector) - A :=
    eq_sub_iff_add_eq.mpr ((add_comm B A).trans hs)
  rw [scalar_blocks, sub_eq_add_neg, coupled, signal, fromBlocks_neg, fromBlocks_add,
      neg_zero, add_zero, coupled, fromBlocks_inj]
  exact ⟨rfl, rfl, rfl, by rw [hb]; abel⟩

theorem block_square (C : Sector) (m : ℂ) :
    (coupled C (-C) m)^2 =
      signal (C^2 + m^2 • (1 : Sector)) (C^2 + m^2 • (1 : Sector)) := by
  simp only [coupled, sq, signal, fromBlocks_multiply, Matrix.smul_mul,
    Matrix.mul_smul, Matrix.mul_one, Matrix.one_mul, smul_smul, smul_neg,
    add_neg_cancel, neg_mul_neg]
  rw [add_comm ((m*m) • (1 : Sector))]

theorem traceless_square (C : Sector) (hc : tr C = 0) :
    C^2 = q C • (1 : Sector) := by
  have hd : C 1 1 = -(C 0 0) := eq_neg_of_add_eq_zero_right hc
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two, hd, q] <;> ring

theorem dispersion (h : average A B = t • (1 : Pair)) (ha : tr A = 2*t) (m : ℂ) :
    (coupled A B m - t • (1 : Pair))^2 =
      (m^2 + q (A - t • (1 : Sector))) • (1 : Pair) := by
  have hc : tr (A - t • (1 : Sector)) = 0 := by
    simp only [tr, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply_eq,
      smul_eq_mul, mul_one]
    rw [sub_add_sub_comm, ← two_mul, ← tr, ha, sub_self]
  rw [center h m, block_square, traceless_square _ hc, ← add_smul, add_comm (q _),
      scalar_blocks]

theorem equal_trace (h : average A B = t • (1 : Pair)) (ht : tr A = tr B) :
    tr A = 2*t := by
  have he := congrArg tr (scalar_mean.mp h)
  simp only [tr, Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul,
    mul_one] at he
  rw [add_add_add_comm, ← tr, ← tr, ← ht, ← two_mul, ← two_mul] at he
  exact mul_left_cancel₀ (by norm_num : (2 : ℂ) ≠ 0) he

theorem cayley (C : Sector) :
    C^2 = tr C • C + (C 0 1 * C 1 0 - C 0 0 * C 1 1) • (1 : Sector) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [sq, Matrix.mul_apply, Fin.sum_univ_two, tr] <;> ring

theorem square_criterion (C : Sector) :
    (∃ r : ℂ, C^2 = r • (1 : Sector)) ↔
    tr C = 0 ∨ ∃ u : ℂ, C = u • (1 : Sector) := by
  constructor
  · rintro ⟨r, hr⟩
    by_cases h : tr C = 0
    · exact Or.inl h
    right
    let d := C 0 1 * C 1 0 - C 0 0 * C 1 1
    have hs : tr C • C = (r-d) • (1 : Sector) := by
      rw [sub_smul, eq_sub_iff_add_eq, ← hr]
      exact (cayley C).symm
    refine ⟨(tr C)⁻¹ * (r-d), ?_⟩
    rw [← smul_smul, ← hs, smul_smul, inv_mul_cancel₀ h, one_smul]
  · rintro (hc | ⟨u, rfl⟩)
    · exact ⟨q C, traceless_square C hc⟩
    · exact ⟨u*u, by rw [sq, Matrix.smul_mul, Matrix.one_mul, smul_smul]⟩

/-- A scalar swap average leaves one obstruction. A nonscalar centered
sector must have zero trace for the full square to be scalar. -/
theorem exact_condition (h : average A B = t • (1 : Pair)) (m : ℂ) :
    (∃ r : ℂ, (coupled A B m - t • (1 : Pair))^2 = r • (1 : Pair)) ↔
    tr (A - t • (1 : Sector)) = 0 ∨
      ∃ u : ℂ, A - t • (1 : Sector) = u • (1 : Sector) := by
  rw [center h, block_square, ← square_criterion]
  constructor
  · rintro ⟨r, hr⟩
    rw [scalar_blocks, signal, signal, fromBlocks_inj] at hr
    exact ⟨r-m^2, by rw [sub_smul, eq_sub_iff_add_eq]; exact hr.1⟩
  · rintro ⟨r, hr⟩
    exact ⟨r+m^2, by rw [hr, ← add_smul, scalar_blocks]⟩

end

#print axioms swap_square
#print axioms exchanged
#print axioms scalar_blocks
#print axioms mean
#print axioms scalar_mean
#print axioms center
#print axioms block_square
#print axioms traceless_square
#print axioms dispersion
#print axioms equal_trace
#print axioms cayley
#print axioms square_criterion
#print axioms exact_condition

end Clock338
