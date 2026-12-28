import Mathlib.LinearAlgebra.Matrix.Hermitian
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring

/-!
R344. Interference of two controlled paths.

The input and output spaces may differ. A physical interpretation uses
a normalized density R, a binary effect E and coherent implementations
of the two maps. The trace identities require only Hermitian R and E.
All readings below are joint weights before any postselection.
-/

namespace Coherent344

open Matrix
open scoped ComplexConjugate

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

noncomputable section

def signal (E : Matrix κ κ ℂ) (R : Matrix ι ι ℂ) (A B : Matrix κ ι ℂ) : ℂ :=
  trace (E * A * R * Bᴴ)

def joint (E : Matrix κ κ ℂ) (R : Matrix ι ι ℂ) (C : Matrix κ ι ℂ) : ℝ :=
  (signal E R C C).re

/-- The half factor accounts for equal preparation and recombination. -/
def half (C : Matrix κ ι ℂ) : Matrix κ ι ℂ := ((1 / 2 : ℝ) : ℂ) • C

def difference (E : Matrix κ κ ℂ) (R : Matrix ι ι ℂ) (A B : Matrix κ ι ℂ) : ℝ :=
  joint E R (half (A + B)) - joint E R (half (A - B))

variable {E : Matrix κ κ ℂ} {R : Matrix ι ι ℂ}

/-- Exchanging paths conjugates the signal. -/
theorem reverse (hE : E.IsHermitian) (hR : R.IsHermitian) (A B : Matrix κ ι ℂ) :
    signal E R B A = conj (signal E R A B) := by
  unfold signal
  rw [← Complex.star_def, ← trace_conjTranspose, conjTranspose_mul,
    conjTranspose_conjTranspose, conjTranspose_mul, conjTranspose_mul, hR.eq, hE.eq]
  simp only [← Matrix.mul_assoc]
  rw [trace_mul_comm (B * R * Aᴴ) E]
  simp only [Matrix.mul_assoc]

theorem scaling (E : Matrix κ κ ℂ) (R : Matrix ι ι ℂ) (C : Matrix κ ι ℂ) :
    joint E R (half C) = joint E R C / 4 := by
  simp only [joint, signal, half, conjTranspose_smul, Complex.star_def,
    Complex.conj_ofReal, Matrix.mul_smul, Matrix.smul_mul, trace_smul,
    smul_eq_mul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im]
  ring

/-- A single difference gives the real part. -/
theorem real_part (hE : E.IsHermitian) (hR : R.IsHermitian) (A B : Matrix κ ι ℂ) :
    difference E R A B = (signal E R A B).re := by
  have h := congrArg Complex.re (reverse hE hR A B)
  simp only [signal, Complex.conj_re] at h
  rw [difference, scaling, scaling]
  simp only [joint, signal, conjTranspose_add, conjTranspose_sub,
    Matrix.mul_add, Matrix.add_mul, Matrix.mul_sub, Matrix.sub_mul,
    trace_add, trace_sub, Complex.add_re, Complex.sub_re, h]
  ring

/-- Putting a positive quarter turn on the second branch gives the
positive imaginary component because that branch is adjointed. -/
theorem imaginary_part (hE : E.IsHermitian) (hR : R.IsHermitian) (A B : Matrix κ ι ℂ) :
    difference E R A (Complex.I • B) = (signal E R A B).im := by
  rw [real_part hE hR]
  simp only [signal, conjTranspose_smul, Complex.star_def, Complex.conj_I,
    Matrix.mul_smul, trace_smul, smul_eq_mul, neg_mul, Complex.neg_re,
    Complex.I_mul_re, neg_neg]

/-- The sum is the arithmetic mean of the uncombined branch readings. -/
theorem sum_rule (E : Matrix κ κ ℂ) (R : Matrix ι ι ℂ) (A B : Matrix κ ι ℂ) :
    joint E R (half (A + B)) + joint E R (half (A - B)) =
      (joint E R A + joint E R B) / 2 := by
  rw [scaling, scaling]
  simp only [joint, signal, conjTranspose_add, conjTranspose_sub,
    Matrix.mul_add, Matrix.add_mul, Matrix.mul_sub, Matrix.sub_mul,
    trace_add, trace_sub, Complex.add_re, Complex.sub_re]
  ring

/-- Reconstruct the complex cross term from four joint readings. -/
theorem recover (hE : E.IsHermitian) (hR : R.IsHermitian) (A B : Matrix κ ι ℂ) :
    (difference E R A B : ℂ) + (difference E R A (Complex.I • B) : ℂ) * Complex.I =
      trace (E * A * R * Bᴴ) := by
  rw [real_part hE hR, imaginary_part hE hR]
  exact Complex.re_add_im _

/-- Identity on the second path yields a one-sided amplitude. -/
theorem one_sided [DecidableEq ι] {D : Matrix ι ι ℂ}
    (hD : D.IsHermitian) (hR : R.IsHermitian) (U : Matrix ι ι ℂ) :
    (difference D R U 1 : ℂ) + (difference D R U (Complex.I • (1 : Matrix ι ι ℂ)) : ℂ)
      * Complex.I = trace (D * U * R) := by
  rw [recover hD hR, conjTranspose_one, Matrix.mul_one]


/-- Arbitrary finite complex weights allow both averaging and Fourier
filtering. The weighted operation need not be a physical gate. -/
theorem weighted [DecidableEq ι] {D : Matrix ι ι ℂ} {J : Type*} [Fintype J]
    (hD : D.IsHermitian) (hR : R.IsHermitian) (U : J → Matrix ι ι ℂ) (w : J → ℂ) :
    ∑ j, w j * ((difference D R (U j) 1 : ℂ) +
      (difference D R (U j) (Complex.I • (1 : Matrix ι ι ℂ)) : ℂ) * Complex.I) =
      trace (D * (∑ j, w j • U j) * R) := by
  simp only [one_sided hD hR, Matrix.mul_sum, Matrix.sum_mul,
    Matrix.mul_smul, Matrix.smul_mul, trace_sum, trace_smul, smul_eq_mul]

end

#print axioms reverse
#print axioms scaling
#print axioms real_part
#print axioms imaginary_part
#print axioms sum_rule
#print axioms recover
#print axioms one_sided
#print axioms weighted

end Coherent344
