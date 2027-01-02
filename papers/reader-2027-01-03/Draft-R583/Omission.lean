import Mathlib

/-! Algebraic core of the omitted-qubit theorem. -/
open Matrix
namespace Omission

abbrev Q := Matrix (Fin 2) (Fin 2) ℂ

theorem sandwich (i j : Fin 2) (X : Q) :
    single i i (1:ℂ) * X * single j j 1 = X i j • single i j 1 := by
  ext a b
  by_cases h : a = i
  · subst a
    by_cases e : b = j
    · subst b
      simp [Matrix.mul_apply, Matrix.single_apply]
    · simp [Matrix.mul_apply, Matrix.single_apply, Ne.symm e]
  · simp [Matrix.mul_apply, Matrix.single_apply, Ne.symm h]

theorem recover_unit (A : Subalgebra ℂ Q)
    (p : ∀ i, single i i (1:ℂ) ∈ A)
    (X : Q) (hx : X ∈ A) (i j : Fin 2) (b : X i j ≠ 0) :
    single i j (1:ℂ) ∈ A := by
  have e := A.mul_mem (A.mul_mem (p i) hx) (p j)
  rw [sandwich] at e
  change single i j (1:ℂ) ∈ A.toSubmodule
  simpa only [inv_smul_smul₀ b] using A.toSubmodule.smul_mem (X i j)⁻¹ e

theorem all_units (A : Subalgebra ℂ Q)
    (starClosed : ∀ X : Q, X ∈ A → X.conjTranspose ∈ A)
    (p : ∀ i, single i i (1:ℂ) ∈ A)
    (X : Q) (hx : X ∈ A) (i j : Fin 2) (ij : i ≠ j) (b : X i j ≠ 0) :
    ∀ a b, single a b (1:ℂ) ∈ A := by
  have e := recover_unit A p X hx i j b
  have e' : single j i (1:ℂ) ∈ A := by simpa using starClosed _ e
  intro a b
  by_cases h : a = b
  · subst a; exact p b
  have t : a = i ∧ b = j ∨ a = j ∧ b = i := by omega
  rcases t with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact e
  · exact e'

theorem proper_diagonal (A : Subalgebra ℂ Q)
    (starClosed : ∀ X : Q, X ∈ A → X.conjTranspose ∈ A)
    (p : ∀ i, single i i (1:ℂ) ∈ A)
    (miss : ∃ a b, single a b (1:ℂ) ∉ A) :
    ∀ X : Q, X ∈ A → ∀ i j, i ≠ j → X i j = 0 := by
  obtain ⟨a,b,hab⟩ := miss
  intro X h i j hij
  by_contra e
  exact hab (all_units A starClosed p X h i j hij e a b)

variable {ι : Type*}
abbrev Bits (ι : Type*) := ι → Bool
def flip (s : Bits ι) : Bits ι := fun i => !(s i)

theorem support_iff (D : Matrix (Bits ι) (Bits ι) ℂ) :
    (∀ i x y, x i = y i → D x y = 0) ↔
    (∀ x y, y ≠ flip x → D x y = 0) := by
  constructor
  · intro h x y ne
    by_contra z
    apply ne
    funext i
    have n : x i ≠ y i := fun e => z (h i x y e)
    simp only [flip]
    cases a : x i <;> cases b : y i <;> simp_all
  · intro h i x y eq
    apply h x y
    intro e
    subst y
    simp [flip] at eq

theorem stationary_support [Fintype (Bits ι)] [DecidableEq (Bits ι)]
    (D : Matrix (Bits ι) (Bits ι) ℂ) (E : Bits ι → ℂ)
    (h : diagonal E * D = D * diagonal E) (x y : Bits ι)
    (nonzero : D x y ≠ 0) : E x = E y := by
  have eq := congrArg (fun M : Matrix (Bits ι) (Bits ι) ℂ => M x y) h
  simp only [diagonal_mul, mul_diagonal] at eq
  rw [mul_comm (D x y)] at eq
  exact mul_right_cancel₀ nonzero eq

end Omission
#print axioms Omission.sandwich
#print axioms Omission.recover_unit
#print axioms Omission.all_units
#print axioms Omission.proper_diagonal
#print axioms Omission.support_iff
#print axioms Omission.stationary_support
