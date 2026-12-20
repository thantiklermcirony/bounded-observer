import Mathlib
/-! Scalar-commutant uniqueness of a unitary tick from intertwining
constraints. The construction of the constraints is given in the paper. -/
noncomputable section
namespace OneBit
open Matrix
variable {d k : Type} [Fintype d] [DecidableEq d]

theorem commute (X Y : k → Matrix d d ℂ) (U V : Matrix d d ℂ)
    (unit : U * Uᴴ = 1) (unit' : Uᴴ * U = 1)
    (a : ∀ i, X i * U = U * Y i) (b : ∀ i, X i * V = V * Y i) :
    ∀ i, X i * (V * Uᴴ) = (V * Uᴴ) * X i := by
  intro i
  have q : Y i * Uᴴ = Uᴴ * X i := by
    calc
      _ = (Uᴴ * U) * Y i * Uᴴ := by rw [unit',one_mul]
      _ = Uᴴ * (U * Y i) * Uᴴ := by rw [Matrix.mul_assoc Uᴴ U]
      _ = _ := by rw [← a i]; simp only [Matrix.mul_assoc,unit,mul_one]
  rw [← Matrix.mul_assoc, b, Matrix.mul_assoc, q, Matrix.mul_assoc]

theorem unique (X Y : k → Matrix d d ℂ) (U V : Matrix d d ℂ)
    (unit : U * Uᴴ = 1) (unit' : Uᴴ * U = 1)
    (a : ∀ i, X i * U = U * Y i) (b : ∀ i, X i * V = V * Y i)
    (scalar : ∀ Z, (∀ i, X i * Z = Z * X i) → ∃ c : ℂ, Z = c • (1 : Matrix d d ℂ)) :
    ∃ c : ℂ, V = c • U := by
  obtain ⟨c,h⟩ := scalar _ (commute X Y U V unit unit' a b)
  refine ⟨c,?_⟩
  have e := congrArg (fun A : Matrix d d ℂ => A * U) h
  simpa only [Matrix.mul_assoc,unit',Matrix.mul_one,Matrix.smul_mul,Matrix.one_mul] using e

theorem phase (U V : Matrix d d ℂ) (i : d) (c : ℂ)
    (hu : U * Uᴴ = 1) (hv : V * Vᴴ = 1) (eq : V = c • U) :
    c * star c = 1 := by
  rw [eq,Matrix.conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,hu] at hv
  have e := congrArg (fun A : Matrix d d ℂ => A i i) hv
  simpa using e

#print axioms commute
#print axioms unique
#print axioms phase
end OneBit
