import Parts
import Mathlib.Tactic.NoncommRing
open Matrix Kronecker
namespace Source
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
abbrev Mat (ι : Type*) := Matrix ι ι ℂ

def swap (ι : Type*) [DecidableEq ι] : Mat (ι × ι) :=
  (1 : Mat (ι × ι)).submatrix Prod.swap id

def drop (M : Mat (ι × ι)) : Mat ι :=
  Matrix.of fun i j => ∑ k, M (i,k) (j,k)

theorem left (M : Mat (ι × ι)) (i j : ι × ι) : (swap ι*M) i j = M i.swap j := by
  simp [swap,Matrix.mul_apply,Matrix.one_apply]

theorem right (M : Mat (ι × ι)) (i j : ι × ι) : (M*swap ι) i j = M i j.swap := by
  have x : ∀ a b : ι × ι, a.swap=b ↔ a=b.swap := by
    intro a b
    constructor
    · intro h
      rw [← h,Prod.swap_swap]
    · intro h
      rw [h,Prod.swap_swap]
  simp [swap,Matrix.mul_apply,Matrix.one_apply,x]

theorem cancel (A B : Mat ι) : swap ι * (A ⊗ₖ B) * swap ι = B ⊗ₖ A := by
  ext i j
  rw [right,left]
  simp [mul_comm]

theorem chain (A B : Mat ι) :
    drop (swap ι * (A ⊗ₖ B) + (A ⊗ₖ B) * swap ι) = B*A+A*B := by
  ext i j
  simp [drop,left,right,Finset.sum_add_distrib]
  rw [Matrix.mul_apply,Matrix.mul_apply]
  simp only [mul_comm]

theorem signs (M : Mat (ι × ι)) :
    (1+swap ι)*M*(1+swap ι) - (1-swap ι)*M*(1-swap ι) =
    (swap ι*M + M*swap ι) + (swap ι*M + M*swap ι) := by
  noncomm_ring

theorem oneTerm (A B U V : Mat ι) :
    (swap ι * (U ⊗ₖ V) * (swap ι * (A ⊗ₖ B)) * (Uᴴ ⊗ₖ Vᴴ)).trace =
      (A*Uᴴ*V).trace * (B*Vᴴ*U).trace := by
  rw [← mul_assoc,cancel, ← mul_kronecker_mul,← mul_kronecker_mul,trace_kronecker,
    mul_assoc V A,mul_assoc U B,trace_mul_comm V _,trace_mul_comm U _]

theorem twoSigns (A B U V : Mat ι) :
    (swap ι * (U ⊗ₖ V) * (swap ι * (A ⊗ₖ B) + (A ⊗ₖ B) * swap ι) *
      (Uᴴ ⊗ₖ Vᴴ)).trace =
      (A*Uᴴ*V).trace * (B*Vᴴ*U).trace + (B*Uᴴ*V).trace * (A*Vᴴ*U).trace := by
  have h : (A ⊗ₖ B) * swap ι = swap ι * (B ⊗ₖ A) := by
    ext i j
    rw [left,right]
    simp [mul_comm]
  rw [h,mul_add,add_mul,trace_add,oneTerm,oneTerm]

theorem returned (A U V : Mat ι) (h : Aᴴ=A) :
    (swap ι * (U ⊗ₖ V) * (swap ι * (A ⊗ₖ A) + (A ⊗ₖ A) * swap ι) *
      (Uᴴ ⊗ₖ Vᴴ)).trace =
      2 * ((A*Vᴴ*U).trace * star (A*Vᴴ*U).trace) := by
  have e : star (A*Vᴴ*U).trace = (A*Uᴴ*V).trace := by
    rw [← trace_conjTranspose,conjTranspose_mul,conjTranspose_mul,
      conjTranspose_conjTranspose,h,← mul_assoc,trace_mul_comm _ A,← mul_assoc]
  rw [twoSigns,e,two_mul,mul_comm (A*Uᴴ*V).trace]

end Source
#print axioms Source.left
#print axioms Source.right
#print axioms Source.cancel
#print axioms Source.chain
#print axioms Source.signs
#print axioms Source.oneTerm
#print axioms Source.twoSigns
#print axioms Source.returned
