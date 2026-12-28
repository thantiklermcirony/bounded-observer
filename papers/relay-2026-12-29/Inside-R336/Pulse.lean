import Mathlib.Data.Matrix.Basic
import Mathlib.Analysis.Real.Sqrt

/-!
R336. Raw pulse covariance on a finite edge space.

The harmonic basis has two columns in the application. The identities
hold for any finite column type. The input covariance and weighted Gram
identity are hypotheses. No independence assumption is used in the algebra.
-/

namespace Pulse336
noncomputable section
open Matrix

variable {ι κ : Type*} [Fintype ι]

/-- An idempotent with symmetric projected covariance needs only one
projection in the covariance formula. -/
theorem reduce {P Cov : Matrix ι ι ℝ} (h : P*P = P) (hs : (P*Cov)ᵀ = P*Cov) :
    P*Cov*Pᵀ = P*Cov := by
  calc
    _ = (P*Cov)ᵀ*Pᵀ := by rw [hs]
    _ = (P*(P*Cov))ᵀ := (transpose_mul _ _).symm
    _ = _ := by rw [← Matrix.mul_assoc,h,hs]

/-- Weighting both readings carries their covariance K to C K C
when the change of units is symmetric. -/
theorem dual (P C Cov K : Matrix ι ι ℝ) (hc : Cᵀ = C)
    (hk : P*Cov*Pᵀ = K) : (C*P)*Cov*(C*P)ᵀ = C*K*C := by
  rw [transpose_mul,hc,← hk]
  simp only [Matrix.mul_assoc]

variable [Fintype κ]

def projection (Z : Matrix ι κ ℝ) (C : Matrix ι ι ℝ) (A : ℝ) : Matrix ι ι ℝ :=
  (1/A) • (Z*Zᵀ*C)

variable {Z : Matrix ι κ ℝ} {C Cinv : Matrix ι ι ℝ} {A : ℝ}

theorem weighted (Z : Matrix ι κ ℝ) (A : ℝ) (hc : Cᵀ = C) :
    C*projection Z C A = (projection Z C A)ᵀ*C := by
  simp only [projection,transpose_smul,transpose_mul,transpose_transpose,hc,
    Matrix.mul_smul,Matrix.smul_mul,Matrix.mul_assoc]

theorem raw [DecidableEq ι] (Z : Matrix ι κ ℝ) (A : ℝ) (hi : C*Cinv = 1) :
    projection Z C A*Cinv = (1/A) • (Z*Zᵀ) := by
  rw [projection,Matrix.smul_mul,Matrix.mul_assoc _ C Cinv,hi,Matrix.mul_one]

variable [DecidableEq κ]

theorem fixes (ha : 0 < A) (gram : Zᵀ*C*Z = A • (1 : Matrix κ κ ℝ)) :
    projection Z C A * Z = Z := by
  rw [projection,Matrix.smul_mul,Matrix.mul_assoc Z Zᵀ C,Matrix.mul_assoc Z _ Z,
      gram,Matrix.mul_smul,Matrix.mul_one,smul_smul,one_div,inv_mul_cancel₀ ha.ne',one_smul]

theorem idempotent (ha : 0 < A) (gram : Zᵀ*C*Z = A • (1 : Matrix κ κ ℝ)) :
    projection Z C A * projection Z C A = projection Z C A := by
  let P := projection Z C A
  change P * ((1/A) • (Z*Zᵀ*C)) = (1/A) • (Z*Zᵀ*C)
  rw [Matrix.mul_smul,← Matrix.mul_assoc,← Matrix.mul_assoc]
  have h : P*Z = Z := fixes ha gram
  rw [h]

variable [DecidableEq ι]

/-- The covariance simplification needs only C Cinv = 1. -/
theorem covariance (ha : 0 < A) (gram : Zᵀ*C*Z = A • (1 : Matrix κ κ ℝ))
    (hi : C*Cinv = 1) :
    projection Z C A*Cinv*(projection Z C A)ᵀ = (1/A) • (Z*Zᵀ) := by
  have hs : (projection Z C A*Cinv)ᵀ = projection Z C A*Cinv := by
    rw [raw Z A hi,transpose_smul,transpose_mul,transpose_transpose]
  rw [reduce (idempotent ha gram) hs,raw Z A hi]

theorem weightedCovariance (ha : 0 < A) (gram : Zᵀ*C*Z = A • (1 : Matrix κ κ ℝ))
    (hc : Cᵀ = C) (hi : C*Cinv = 1) :
    (C*projection Z C A)*Cinv*(C*projection Z C A)ᵀ = (1/A) • ((C*Z)*(C*Z)ᵀ) := by
  rw [dual _ _ _ _ hc (covariance ha gram hi),transpose_mul,hc]
  simp only [Matrix.mul_smul,Matrix.smul_mul,Matrix.mul_assoc]

/-- All four claims for the two harmonic columns. -/
theorem pulse {Y : Matrix ι (Fin 2) ℝ}
    (ha : 0 < A) (gram : Yᵀ*C*Y = A • (1 : Matrix (Fin 2) (Fin 2) ℝ))
    (hc : Cᵀ = C) (hi : C*Cinv = 1) :
    let P := projection Y C A
    P*P=P ∧ P*Y=Y ∧ C*P=Pᵀ*C ∧ P*Cinv*Pᵀ=(1/A) • (Y*Yᵀ) := by
  exact ⟨idempotent ha gram,fixes ha gram,weighted Y A hc,covariance ha gram hi⟩

end

#print axioms reduce
#print axioms dual
#print axioms weighted
#print axioms raw
#print axioms fixes
#print axioms idempotent
#print axioms covariance
#print axioms weightedCovariance
#print axioms pulse

end Pulse336
