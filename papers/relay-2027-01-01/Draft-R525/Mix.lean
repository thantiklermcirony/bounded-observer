import Balance
import Mathlib.Algebra.Group.Equiv.Basic

namespace Inside525.Mix

open Matrix Finset
variable {I G : Type*} [Fintype I] [DecidableEq I] [Fintype G] [Group G]

set_option maxHeartbeats 800000

theorem symmetry (U : G →* Matrix I I ℂ)
    (unitary : ∀ g, U g * (U g)ᴴ = 1)
    (E : Matrix I I ℂ) (h : G) :
    U h * (∑ g, (U g)ᴴ * E * U g) = (∑ g, (U g)ᴴ * E * U g) * U h := by
  let S := ∑ g, (U g)ᴴ * E * U g
  have inv : (U h)ᴴ * S * U h = S := by
    have e := Equiv.sum_comp (Equiv.mulRight h) (fun g => (U g)ᴴ * E * U g)
    simp only [S, Finset.mul_sum,Finset.sum_mul, Matrix.mul_assoc]
    simpa only [Equiv.coe_mulRight, map_mul, conjTranspose_mul, Matrix.mul_assoc] using e
  have eq := congrArg (fun X => U h * X) inv
  simp only [← Matrix.mul_assoc,unitary,one_mul] at eq
  exact eq.symm

theorem twirl (U : G →* Matrix I I ℂ)
    (unitary : ∀ g, U g * (U g)ᴴ = 1)
    (only : ∀ X, (∀ h, U h * X = X * U h) → ∃ z : ℂ, X = z • (1 : Matrix I I ℂ))
    (B : Matrix I I ℂ) :
    (Fintype.card I : ℂ) • (∑ g, (B * U g)ᴴ * (B * U g)) =
    ((Fintype.card G : ℂ) * (Bᴴ * B).trace) • (1 : Matrix I I ℂ) := by
  let E := Bᴴ * B
  let S := ∑ g, (U g)ᴴ * E * U g
  obtain ⟨z,eq⟩ := only S (symmetry U unitary E)
  have each (g : G) : ((U g)ᴴ * E * U g).trace = E.trace := by
    rw [Matrix.mul_assoc,trace_mul_comm,Matrix.mul_assoc,unitary,mul_one]
  have tr := congrArg Matrix.trace eq
  simp only [S,trace_sum,each,sum_const,card_univ,nsmul_eq_mul,trace_smul,trace_one,
    smul_eq_mul] at tr
  have alt (g : G) : (B * U g)ᴴ * (B * U g) = (U g)ᴴ * E * U g := by
    simp only [E,conjTranspose_mul,Matrix.mul_assoc]
  simp_rw [alt]
  change (Fintype.card I : ℂ) • S = ((Fintype.card G : ℂ) * E.trace) • (1 : Matrix I I ℂ)
  rw [eq,smul_smul,tr,mul_comm]

end Inside525.Mix

#print axioms Inside525.Mix.symmetry
#print axioms Inside525.Mix.twirl
