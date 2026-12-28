import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-!
R338. Two complete encoding ranges with scalar compression blocks.

The four scalar compressions are inputs. Once given, the expansion and
quadratic relation only need VVᴴ + WWᴴ = I. They hold even without
Hermiticity. No error correction or rank argument is implicit here.
-/

namespace Memory338
noncomputable section
open Matrix

variable {E L : Type*} [Fintype E] [Fintype L] [DecidableEq E]
variable {V W : Matrix E L ℂ} {A B : Matrix E E ℂ} {a b c d : ℂ}

def centered (A : Matrix E E ℂ) (a d : ℂ) : Matrix E E ℂ :=
  A - ((a+d)/2) • (1 : Matrix E E ℂ)

/-- Agreement on the two encoding maps suffices for operator equality. -/
theorem ext_pair (full : V * Vᴴ + W * Wᴴ = 1)
    (hv : A * V = B * V) (hw : A * W = B * W) : A = B := by
  calc
    A = A * (V * Vᴴ + W * Wᴴ) := by rw [full, Matrix.mul_one]
    _ = B * (V * Vᴴ + W * Wᴴ) := by
      simp only [Matrix.mul_add, ← Matrix.mul_assoc, hv, hw]
    _ = B := by rw [full, Matrix.mul_one]

theorem expansion (full : V * Vᴴ + W * Wᴴ = 1)
    (hv : A * V = a • V + c • W) (hw : A * W = b • V + d • W) :
    A = a • (V * Vᴴ) + b • (V * Wᴴ) + c • (W * Vᴴ) + d • (W * Wᴴ) := by
  calc
    A = A * (V * Vᴴ + W * Wᴴ) := by rw [full, Matrix.mul_one]
    _ = _ := by
      rw [Matrix.mul_add, ← Matrix.mul_assoc, ← Matrix.mul_assoc, hv, hw]
      simp only [Matrix.add_mul, Matrix.smul_mul]
      abel

omit [Fintype L] in
theorem center_action (hv : A * V = a • V + c • W) (hw : A * W = b • V + d • W) :
    centered A a d * V = ((a-d)/2) • V + c • W ∧
    centered A a d * W = b • V + (-((a-d)/2)) • W := by
  have ha : (a-d)/2 = a - (a+d)/2 := by ring
  have hd : -((a-d)/2) = d - (a+d)/2 := by ring
  constructor
  · rw [centered, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, hv, ha, sub_smul]
    abel
  · rw [centered, Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, hw, hd, sub_smul]
    abel

omit [DecidableEq E] [Fintype L] in
theorem square_column (hv : B * V = a • V + c • W)
    (hw : B * W = b • V + (-a) • W) :
    B * (B * V) = (a^2 + b*c) • V := by
  rw [hv, Matrix.mul_add, Matrix.mul_smul, Matrix.mul_smul, hv, hw,
      smul_add, smul_add, smul_smul, smul_smul, smul_smul, smul_smul,
      add_add_add_comm, ← add_smul, ← add_smul]
  have h : a*c + c*(-a) = 0 := by ring
  rw [h, zero_smul, add_zero, sq, mul_comm b c]

theorem square (full : V * Vᴴ + W * Wᴴ = 1)
    (hv : B * V = a • V + c • W) (hw : B * W = b • V + (-a) • W) :
    B^2 = (a^2 + b*c) • (1 : Matrix E E ℂ) := by
  apply ext_pair full
  · rw [sq, Matrix.mul_assoc, square_column hv hw, Matrix.smul_mul, Matrix.one_mul]
  · have hw' : B * W = (-a) • W + b • V := hw.trans (add_comm _ _)
    have hv' : B * V = c • W + (- -a) • V := by rw [hv, neg_neg, add_comm]
    rw [sq, Matrix.mul_assoc, square_column hw' hv', Matrix.smul_mul, Matrix.one_mul,
        neg_sq, mul_comm c b]

/-- Two centered signals on the same pair have a scalar anticommutator. -/
theorem polarization (full : V * Vᴴ + W * Wᴴ = 1) {r s t : ℂ}
    (hav : A * V = a • V + c • W) (haw : A * W = b • V + (-a) • W)
    (hbv : B * V = r • V + t • W) (hbw : B * W = s • V + (-r) • W) :
    A * B + B * A = (2*a*r + b*t + c*s) • (1 : Matrix E E ℂ) := by
  have h₁ : (A+B) * V = (a+r) • V + (c+t) • W := by
    rw [Matrix.add_mul, hav, hbv, add_smul, add_smul]
    abel
  have h₂ : (A+B) * W = (b+s) • V + (-(a+r)) • W := by
    rw [Matrix.add_mul, haw, hbw, neg_add, add_smul, add_smul]
    abel
  calc
    _ = (A+B)^2 - A^2 - B^2 := by
      simp only [sq, Matrix.add_mul, Matrix.mul_add]
      abel
    _ = _ := by
      rw [square full h₁ h₂, square full hav haw, square full hbv hbw,
          ← sub_smul, ← sub_smul]
      congr 1
      ring

variable [DecidableEq L]

theorem from_column (full : V * Vᴴ + W * Wᴴ = 1) {X : Matrix E L ℂ}
    (hv : Vᴴ * A * X = a • (1 : Matrix L L ℂ))
    (hw : Wᴴ * A * X = c • (1 : Matrix L L ℂ)) :
    A * X = a • V + c • W := by
  calc
    A * X = (V * Vᴴ + W * Wᴴ) * (A * X) := by rw [full, Matrix.one_mul]
    _ = _ := by
      rw [Matrix.add_mul, Matrix.mul_assoc V, Matrix.mul_assoc W,
          ← Matrix.mul_assoc Vᴴ, ← Matrix.mul_assoc Wᴴ, hv, hw,
          Matrix.mul_smul, Matrix.mul_smul, Matrix.mul_one, Matrix.mul_one]

/-- The same two-dimensional scalar matrix acts on all logical inputs.
The quadratic identity is for the full carrier. -/
theorem memory (full : V * Vᴴ + W * Wᴴ = 1)
    (hvv : Vᴴ * A * V = a • (1 : Matrix L L ℂ))
    (hvw : Vᴴ * A * W = b • (1 : Matrix L L ℂ))
    (hwv : Wᴴ * A * V = c • (1 : Matrix L L ℂ))
    (hww : Wᴴ * A * W = d • (1 : Matrix L L ℂ)) :
    A = a • (V * Vᴴ) + b • (V * Wᴴ) + c • (W * Vᴴ) + d • (W * Wᴴ) ∧
    (A - ((a+d)/2) • (1 : Matrix E E ℂ))^2 =
      (((a-d)/2)^2 + b*c) • (1 : Matrix E E ℂ) := by
  have hv := from_column full hvv hwv
  have hw := from_column full hvw hww
  obtain ⟨h₁, h₂⟩ := center_action hv hw
  exact ⟨expansion full hv hw, square full h₁ h₂⟩

open scoped ComplexConjugate

omit [Fintype L] [DecidableEq E] in
theorem adjoint_blocks (j : L) (hs : Aᴴ = A)
    (hv : Vᴴ * A * W = a • (1 : Matrix L L ℂ))
    (hw : Wᴴ * A * V = b • (1 : Matrix L L ℂ)) : conj a = b := by
  have hh := congrArg Matrix.conjTranspose hv
  rw [conjTranspose_mul, conjTranspose_mul, hs, conjTranspose_conjTranspose,
      ← Matrix.mul_assoc, hw, conjTranspose_smul, conjTranspose_one] at hh
  have h := congrArg (fun M : Matrix L L ℂ => M j j) hh.symm
  change star a = b
  simpa only [Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul, mul_one] using h

omit [Fintype L] [DecidableEq E] in
/-- A Hermitian signal has a real nonnegative squared splitting. -/
theorem hermitian_radius (j : L) (hs : Aᴴ = A)
    (hvv : Vᴴ * A * V = a • (1 : Matrix L L ℂ))
    (hvw : Vᴴ * A * W = b • (1 : Matrix L L ℂ))
    (hwv : Wᴴ * A * V = c • (1 : Matrix L L ℂ))
    (hww : Wᴴ * A * W = d • (1 : Matrix L L ℂ)) :
    ((a-d)/2)^2 + b*c = ((Complex.normSq ((a-d)/2) + Complex.normSq b : ℝ) : ℂ) := by
  have h₁ := adjoint_blocks j hs hvv hvv
  have h₂ := adjoint_blocks j hs hvw hwv
  have h₃ := adjoint_blocks j hs hww hww
  rw [Complex.ofReal_add, ← Complex.mul_conj, ← Complex.mul_conj, map_div₀,
      map_sub, h₁, h₂, h₃, map_ofNat, sq]

end

#print axioms ext_pair
#print axioms expansion
#print axioms center_action
#print axioms square_column
#print axioms square
#print axioms polarization
#print axioms from_column
#print axioms memory
#print axioms adjoint_blocks
#print axioms hermitian_radius

end Memory338
