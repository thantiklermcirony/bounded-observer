import Mathlib

/-! A finite two-tick criterion for the complete compressed unitary dynamics.
The matrix called defect is four times the observed excess. -/
noncomputable section
open Matrix
open scoped ComplexOrder
namespace Echo
variable {m n : Type} [Fintype m] [Fintype n]

def read (J : Matrix n m ℂ) (U : Matrix n n ℂ) := Jᴴ * U * J
def spill (J : Matrix n m ℂ) (U : Matrix n n ℂ) :=
  (U + Uᴴ) * J - J * (read J U + (read J U)ᴴ)

omit [Fintype m] in
theorem adj_read (J : Matrix n m ℂ) (U : Matrix n n ℂ) :
    (read J U)ᴴ = read J Uᴴ := by
  simp only [read, conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc]

section
variable [DecidableEq m]

theorem residual (J X : Matrix n m ℂ) (h : Jᴴ * J = 1) :
    (X - J * (Jᴴ * X))ᴴ * (X - J * (Jᴴ * X)) =
    Xᴴ * X - (Jᴴ * X)ᴴ * (Jᴴ * X) := by
  have a : Jᴴ * (J * (Jᴴ * X)) = Jᴴ * X := by
    rw [← Matrix.mul_assoc, h, Matrix.one_mul]
  have b : (Jᴴ * X)ᴴ = Xᴴ * J := by simp
  rw [conjTranspose_sub, Matrix.sub_mul, Matrix.mul_sub, conjTranspose_mul J,
      Matrix.mul_assoc (Jᴴ * X)ᴴ, Matrix.mul_sub Jᴴ, a, sub_self,
      Matrix.mul_zero, sub_zero, b, Matrix.mul_assoc Xᴴ]

def defect (J : Matrix n m ℂ) (U : Matrix n n ℂ) :=
  (1 : Matrix m m ℂ) + 1 + read J (U*U) + (read J (U*U))ᴴ -
  ((read J U)*(read J U) + (read J U)ᴴ*(read J U)ᴴ) -
  ((read J U)*(read J U) + (read J U)ᴴ*(read J U)ᴴ)

variable [DecidableEq n]
theorem squares (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) :
    defect J U = (spill J U)ᴴ * spill J U +
      (read J U - (read J U)ᴴ)ᴴ * (read J U - (read J U)ᴴ) := by
  let X := (U+Uᴴ)*J
  have hx : Jᴴ * X = read J U + (read J U)ᴴ := by
    rw [adj_read]
    simp only [X, read, Matrix.add_mul, Matrix.mul_add, Matrix.mul_assoc]
  have hy : Xᴴ * X = read J (U*U) + 1 + (1 + (read J (U*U))ᴴ) := by
    unfold X
    rw [conjTranspose_mul, ← Matrix.mul_assoc, Matrix.mul_assoc Jᴴ,
        conjTranspose_add, conjTranspose_conjTranspose, Matrix.add_mul,
        Matrix.mul_add Uᴴ, Matrix.mul_add U, hu, hv]
    rw [adj_read]
    simp only [read, conjTranspose_mul, Matrix.mul_add, Matrix.add_mul,
      Matrix.mul_one, hJ]
    abel
  have eq := residual J X hJ
  rw [hy, hx] at eq
  change (spill J U)ᴴ * spill J U = _ at eq
  rw [eq,conjTranspose_add,conjTranspose_sub,conjTranspose_conjTranspose]
  unfold defect
  noncomm_ring

theorem positive (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) :
    (defect J U).PosSemidef := by
  rw [squares J U hJ hu hv]
  exact (posSemidef_conjTranspose_mul_self _).add (posSemidef_conjTranspose_mul_self _)

theorem zero_test (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) :
    (defect J U).trace = 0 ↔ spill J U = 0 ∧ read J U = (read J U)ᴴ := by
  rw [squares J U hJ hu hv, trace_add,
      add_eq_zero_iff_of_nonneg (posSemidef_conjTranspose_mul_self _).trace_nonneg
        (posSemidef_conjTranspose_mul_self _).trace_nonneg,
      trace_conjTranspose_mul_self_eq_zero_iff, trace_conjTranspose_mul_self_eq_zero_iff,
      sub_eq_zero]

def wave (A : Matrix m m ℂ) : ℕ → Matrix m m ℂ
  | 0 => 1
  | 1 => A
  | k+2 => wave A (k+1) * (A+A) - wave A k

theorem all_times (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1)
    (ht : (defect J U).trace = 0) (k : ℕ) :
    read J (U^k) = wave (read J U) k := by
  obtain ⟨he, ha⟩ := (zero_test J U hJ hu hv).mp ht
  unfold spill at he
  rw [sub_eq_zero, ← ha] at he
  induction k using Nat.twoStepInduction with
  | zero => simp [wave, read, hJ]
  | one => simp [wave]
  | more k ih0 ih1 =>
    rw [wave, ← ih0, ← ih1]
    have step : U^(k+1)*(U+Uᴴ) = U^(k+2)+U^k := by
      rw [Matrix.mul_add, ← pow_succ, pow_succ U k, Matrix.mul_assoc, hv, Matrix.mul_one]
    rw [eq_sub_iff_add_eq]
    unfold read
    rw [← Matrix.add_mul, ← Matrix.mul_add, ← step, ← Matrix.mul_assoc,
        Matrix.mul_assoc, Matrix.mul_assoc (Jᴴ * U^(k+1)), he, ← Matrix.mul_assoc]
    rw [Matrix.mul_assoc (Jᴴ * U^(k+1)) J]
    rfl


def mark (J : Matrix n m ℂ) := J * Jᴴ + J * Jᴴ - (1 : Matrix n n ℂ)

theorem echo_closes (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) :
    U * mark J * U * J = J ↔ (defect J U).trace = 0 := by
  rw [zero_test J U hJ hu hv]
  have eq : mark J * U * J = J * (read J U + read J U) - U * J := by
    simp only [mark, read, Matrix.sub_mul, Matrix.one_mul, Matrix.add_mul,
      Matrix.mul_add, Matrix.mul_assoc]
  constructor
  · intro h
    have ha := congrArg (fun Y => Uᴴ * Y) h
    change Uᴴ * (U * mark J * U * J) = Uᴴ * J at ha
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, ← Matrix.mul_assoc, hu, Matrix.one_mul,
        eq, sub_eq_iff_eq_add', ← Matrix.add_mul] at ha
    have hb := congrArg (fun Y => Jᴴ * Y) ha
    change Jᴴ * (J * (read J U + read J U)) = Jᴴ * ((U + Uᴴ) * J) at hb
    rw [← Matrix.mul_assoc, hJ, Matrix.one_mul, Matrix.add_mul, Matrix.mul_add,
        ← Matrix.mul_assoc Jᴴ U J, ← Matrix.mul_assoc Jᴴ Uᴴ J] at hb
    change read J U + read J U = read J U + read J Uᴴ at hb
    have hc : read J U = (read J U)ᴴ := by rw [adj_read]; exact add_left_cancel hb
    exact ⟨by rw [spill, ← hc, ha, sub_self],hc⟩
  · rintro ⟨ha,hb⟩
    rw [spill, sub_eq_zero, ← hb] at ha
    rw [Matrix.mul_assoc U (mark J) U, Matrix.mul_assoc,
      eq, ← ha, Matrix.add_mul, add_sub_cancel_left, ← Matrix.mul_assoc, hv, Matrix.one_mul]

theorem complete_test (J : Matrix n m ℂ) (U : Matrix n n ℂ)
    (hJ : Jᴴ * J = 1) (hu : Uᴴ * U = 1) (hv : U * Uᴴ = 1) :
    (defect J U).trace = 0 ↔
      ∀ k : ℕ, read J (U^k) = wave (read J U) k := by
  constructor
  · exact fun ht => all_times J U hJ hu hv ht
  · intro h
    have h2 := h 2
    rw [pow_two] at h2
    have hw : wave (read J U) 2 = read J U * (read J U + read J U) - 1 := rfl
    have hd : defect J U = 0 := by
      rw [defect,h2,hw,conjTranspose_sub,conjTranspose_mul,conjTranspose_add,
        conjTranspose_one]
      noncomm_ring
    rw [hd,trace_zero]
end
end Echo

#print axioms Echo.adj_read
#print axioms Echo.residual
#print axioms Echo.squares
#print axioms Echo.positive
#print axioms Echo.zero_test
#print axioms Echo.all_times

#print axioms Echo.echo_closes

#print axioms Echo.complete_test
