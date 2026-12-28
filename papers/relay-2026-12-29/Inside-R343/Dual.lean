import Mathlib.Analysis.Matrix.Order
import Mathlib.Tactic.Linarith

/-!
R343. A finite dual certificate for any binary measurement with a fixed
Gram matrix. The measurement supplies C and G-C positive semidefinite.
The certificate supplies Z and Z-diagonal v positive semidefinite.
No full-rank hypothesis, dual optimizer or assumed minimum is needed.
-/

namespace Dual343

open Matrix
open scoped MatrixOrder

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {C G Z : Matrix ι ι ℝ} {v m e : ι → ℝ} {r : ℝ}

/-- The product of two positive semidefinite matrices has nonnegative trace.
The two matrices need not commute. -/
theorem trace_product {A B : Matrix ι ι ℝ} (hA : A.PosSemidef) (hB : B.PosSemidef) :
    0 ≤ trace (A * B) := by
  let X := CFC.sqrt B
  have hx : Xᴴ = X := (CFC.sqrt_nonneg B).posSemidef.isHermitian.eq
  have p := (hA.mul_mul_conjTranspose_same X).trace_nonneg
  rw [hx, trace_mul_cycle, show X * X = B from CFC.sqrt_mul_sqrt_self B hB.nonneg,
      trace_mul_comm] at p
  exact p

/-- A separating hyperplane bound in the space of measurement probabilities. -/
theorem diagonal_bound (hC : C.PosSemidef) (hG : (G-C).PosSemidef)
    (hZ : Z.PosSemidef) (hv : (Z-diagonal v).PosSemidef) :
    ∑ i, v i * C i i ≤ trace (Z * G) := by
  have left := trace_product hv hC
  have right := trace_product hZ hG
  rw [sub_mul, trace_sub] at left
  rw [mul_sub, trace_sub] at right
  have diag : trace (diagonal v * C) = ∑ i, v i * C i i := by
    simp only [trace, diag_apply, diagonal_mul]
  rw [diag] at left
  exact le_trans (sub_nonneg.mp left) (sub_nonneg.mp right)

/-- A deterministic coordinatewise tolerance gives a weighted bound,
including the case of negative witness weights. -/
theorem with_errors (hC : C.PosSemidef) (hG : (G-C).PosSemidef)
    (hZ : Z.PosSemidef) (hv : (Z-diagonal v).PosSemidef)
    (fit : ∀ i, |C i i - m i| ≤ r * e i) :
    ∑ i, v i * m i ≤ trace (Z * G) + r * ∑ i, |v i| * e i := by
  have step (i : ι) : v i * m i ≤ v i * C i i + r * (|v i| * e i) := by
    have h : v i * (m i - C i i) ≤ |v i| * (r * e i) := by
      apply le_trans (le_abs_self _)
      rw [abs_mul, abs_sub_comm]
      exact mul_le_mul_of_nonneg_left (fit i) (abs_nonneg _)
    linarith only [h]
  have s := Finset.sum_le_sum (s := Finset.univ) (fun i _ => step i)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at s
  exact s.trans (add_le_add_left (diagonal_bound hC hG hZ hv) _)

/-- Each verified upper bound on the trace yields a lower bound on the
fit radius when the weighted total uncertainty is positive. -/
theorem lower_bound (hC : C.PosSemidef) (hG : (G-C).PosSemidef)
    (hZ : Z.PosSemidef) (hv : (Z-diagonal v).PosSemidef)
    (fit : ∀ i, |C i i - m i| ≤ r * e i)
    (positive : 0 < ∑ i, |v i| * e i) {u : ℝ} (bound : trace (Z * G) ≤ u) :
    ((∑ i, v i * m i) - u) / (∑ i, |v i| * e i) ≤ r := by
  rw [div_le_iff₀ positive]
  linarith only [bound, with_errors hC hG hZ hv fit]

#print axioms trace_product
#print axioms diagonal_bound
#print axioms with_errors
#print axioms lower_bound

end Dual343
