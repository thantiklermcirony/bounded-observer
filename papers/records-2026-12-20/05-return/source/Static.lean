import Mathlib

/-! S is the inverse static susceptibility. J is the lift of least norm.
The microscopic room may have any finite size. No gap or rank-two
assumption on the full fixed subspace is used. -/
noncomputable section
namespace StaticCost
open Matrix
variable {d r : Type} [Fintype d] [Fintype r]
variable (A : Matrix r d ℂ) (S : Matrix r r ℂ)
def lift := Aᴴ * S

theorem section_map [DecidableEq r] (hi : (A * Aᴴ) * S = 1) : A * lift A S = 1 := by
  unfold lift
  rwa [← Matrix.mul_assoc]

omit [Fintype d] in
theorem adjoint_lift (hs : Sᴴ = S) : (lift A S)ᴴ = S * A := by
  simp [lift,hs]

theorem metric [DecidableEq r] (hs : Sᴴ = S) (hi : (A * Aᴴ) * S = 1) :
    (lift A S)ᴴ * lift A S = S := by
  rw [adjoint_lift A S hs, Matrix.mul_assoc, section_map A S hi, Matrix.mul_one]

theorem orthogonal (hs : Sᴴ = S) (D : Matrix d r ℂ) (hd : A * D = 0) :
    (lift A S)ᴴ * D = 0 := by
  rw [adjoint_lift A S hs, Matrix.mul_assoc, hd, Matrix.mul_zero]

theorem fixed [DecidableEq d] (Z : Matrix d d ℂ) (hZ : Z * Zᴴ = 1) (ha : A * Z = A) :
    Z * lift A S = lift A S := by
  have eq : Zᴴ * Aᴴ = Aᴴ := by rw [← Matrix.conjTranspose_mul, ha]
  have p : Z * Aᴴ = Aᴴ := by
    calc
      _ = Z * (Zᴴ * Aᴴ) := by rw [eq]
      _ = _ := by rw [← Matrix.mul_assoc,hZ,Matrix.one_mul]
  unfold lift
  rw [← Matrix.mul_assoc,p]

theorem compressed (hs : Sᴴ = S) (V : Matrix d d ℂ) :
    S * (A * V * lift A S) = (lift A S)ᴴ * V * lift A S := by
  rw [adjoint_lift A S hs]
  simp only [Matrix.mul_assoc]

theorem symmetric (hs : Sᴴ = S) (V : Matrix d d ℂ) (hv : Vᴴ = V) :
    (A * V * lift A S)ᴴ * S = S * (A * V * lift A S) := by
  calc
    _ = (S * (A * V * lift A S))ᴴ := by simp only [Matrix.conjTranspose_mul,hs]
    _ = _ := by
      rw [compressed A S hs V]
      simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hv, Matrix.mul_assoc]

#print axioms section_map
#print axioms adjoint_lift
#print axioms metric
#print axioms orthogonal
#print axioms fixed
#print axioms compressed
#print axioms symmetric
end StaticCost
