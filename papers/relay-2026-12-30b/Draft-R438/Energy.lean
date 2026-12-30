import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith

open Matrix Finset
namespace Energy438
noncomputable section
variable {R H F : Type*} [Fintype R] [Fintype H] [Fintype F]

def mass (M : Matrix R H ℂ) : ℝ := (M * Mᴴ).trace.re

theorem nonneg (M : Matrix R H ℂ) : 0 ≤ mass M := by
  unfold mass Matrix.trace
  rw [Complex.re_sum]
  apply Finset.sum_nonneg
  intro i _
  simp only [Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum]
  apply Finset.sum_nonneg
  intro j _
  change 0 ≤ (M i j * (starRingEnd ℂ) (M i j)).re
  rw [Complex.mul_conj, Complex.ofReal_re]
  exact Complex.normSq_nonneg _

variable [DecidableEq R] (B : Matrix R H ℂ) (D : Matrix R F ℂ) (C : Matrix R R ℂ)

theorem unitMass : mass (1 : Matrix R R ℂ) = Fintype.card R := by
  simp [mass]

theorem step (h : B * Bᴴ + D * Dᴴ + C * Cᴴ = 1) (n : ℕ) :
    mass (C^n * B) + mass (C^n * D) + mass (C^(n+1)) = mass (C^n) := by
  have e := congrArg (fun X => C^n * X * (C^n)ᴴ) h
  simp only [Matrix.mul_add, Matrix.add_mul, Matrix.mul_one, Matrix.mul_assoc] at e
  unfold mass
  rw [pow_succ, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, Matrix.conjTranspose_mul]
  simp only [Matrix.mul_assoc]
  rw [← Complex.add_re, ← Complex.add_re, ← Matrix.trace_add, ← Matrix.trace_add, e]

theorem count (h : B * Bᴴ + D * Dᴴ + C * Cᴴ = 1) (n : ℕ) :
    (∑ j ∈ range n, mass (C^j * B)) + (∑ j ∈ range n, mass (C^j * D)) +
      mass (C^n) = Fintype.card R := by
  induction n with
  | zero => simp [unitMass]
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    linarith only [ih, step B D C h n]

theorem capacity (h : B * Bᴴ + D * Dᴴ + C * Cᴴ = 1) (n : ℕ) :
    ∑ j ∈ range n, mass (C^j * B) ≤ Fintype.card R := by
  have p : 0 ≤ ∑ j ∈ range n, mass (C^j * D) :=
    Finset.sum_nonneg fun _ _ => nonneg _
  linarith only [p, nonneg (C^n), count B D C h n]

theorem retained (h : B * Bᴴ + D * Dᴴ + C * Cᴴ = 1) (n : ℕ) (η : ℝ)
    (ok : ∀ j < n, (1-η)*mass B ≤ mass (C^j * B)) :
    (n : ℝ)*((1-η)*mass B) ≤ Fintype.card R := by
  have p := Finset.sum_le_sum (s := range n)
    (f := fun _ => (1-η)*mass B) (g := fun j => mass (C^j * B))
    (fun j hj => ok j (mem_range.mp hj))
  simpa using p.trans (capacity B D C h n)

end

end Energy438

#print axioms Energy438.nonneg
#print axioms Energy438.unitMass
#print axioms Energy438.step
#print axioms Energy438.count
#print axioms Energy438.capacity
#print axioms Energy438.retained
