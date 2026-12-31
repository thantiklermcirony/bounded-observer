import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside525.Balance

open Matrix Finset
open scoped ComplexOrder

variable {I : Type*} [Fintype I]

theorem square (X : Matrix I I ℂ) : 0 ≤ (X * Xᴴ).trace.re := by
  have h := (posSemidef_self_mul_conjTranspose X).trace_nonneg
  exact h.1

theorem clear (X : Matrix I I ℂ) (h : (X * Xᴴ).trace.re ≤ 0) :
    X = 0 := by
  have t := (posSemidef_self_mul_conjTranspose X).trace_nonneg
  apply trace_mul_conjTranspose_self_eq_zero_iff.mp
  apply Complex.ext
  · exact le_antisymm h t.1
  · exact t.2.symm

set_option maxHeartbeats 800000

theorem turn (X : Matrix I I ℂ) :
    ((X * Xᴴ - Xᴴ * X) * (X * Xᴴ - Xᴴ * X)ᴴ).trace.re =
    2 * (((X * Xᴴ) * (X * Xᴴ)ᴴ).trace.re -
    ((X * X) * (X * X)ᴴ).trace.re) := by
  have u : ((Xᴴ * X) * (Xᴴ * X)).trace = ((X * Xᴴ) * (X * Xᴴ)).trace := by
    rw [Matrix.mul_assoc Xᴴ,trace_mul_comm Xᴴ]
    simp only [Matrix.mul_assoc]
  have v : ((Xᴴ * X) * (X * Xᴴ)).trace = ((X * X) * (Xᴴ * Xᴴ)).trace := by
    rw [Matrix.mul_assoc Xᴴ,trace_mul_comm Xᴴ]
    simp only [Matrix.mul_assoc]
  simp only [conjTranspose_sub,conjTranspose_mul,conjTranspose_conjTranspose,
    sub_mul,mul_sub,trace_sub,u,trace_mul_comm (X * Xᴴ) (Xᴴ * X),v,Complex.sub_re]
  ring

theorem noGain (X : Matrix I I ℂ) :
    ((X * X) * (X * X)ᴴ).trace.re ≤
    ((X * Xᴴ) * (X * Xᴴ)ᴴ).trace.re := by
  have h := square (X * Xᴴ - Xᴴ * X)
  rw [turn] at h
  linarith only [h]

theorem normal (X : Matrix I I ℂ)
    (h : ((X * Xᴴ) * (X * Xᴴ)ᴴ).trace.re ≤
      ((X * X) * (X * X)ᴴ).trace.re) :
    X * Xᴴ = Xᴴ * X := by
  apply sub_eq_zero.mp
  apply clear
  rw [turn]
  linarith only [h]

end Inside525.Balance

#print axioms Inside525.Balance.square
#print axioms Inside525.Balance.clear
#print axioms Inside525.Balance.turn
#print axioms Inside525.Balance.noGain
#print axioms Inside525.Balance.normal
