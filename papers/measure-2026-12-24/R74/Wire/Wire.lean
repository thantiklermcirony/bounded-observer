import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Matrix Kronecker
open scoped Matrix

namespace DirectedWire

section
variable {α β : Type*} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]
variable (U A : Matrix α α ℂ) (V B : Matrix β β ℂ)

theorem disjointOrder :
    (U ⊗ₖ (1 : Matrix β β ℂ)) * ((1 : Matrix α α ℂ) ⊗ₖ V) =
    ((1 : Matrix α α ℂ) ⊗ₖ V) * (U ⊗ₖ (1 : Matrix β β ℂ)) := by
  simp only [← mul_kronecker_mul, Matrix.mul_one, Matrix.one_mul]

omit [DecidableEq α] [DecidableEq β] in
theorem conjugatePair :
    (U ⊗ₖ V)ᴴ * (A ⊗ₖ B) * (U ⊗ₖ V) = (Uᴴ * A * U) ⊗ₖ (Vᴴ * B * V) := by
  rw [conjTranspose_kronecker, ← mul_kronecker_mul, ← mul_kronecker_mul]

omit [DecidableEq α] in
theorem causalPull (h : Vᴴ * V = 1) :
    (U ⊗ₖ V)ᴴ * (A ⊗ₖ (1 : Matrix β β ℂ)) * (U ⊗ₖ V) =
      (Uᴴ * A * U) ⊗ₖ (1 : Matrix β β ℂ) := by
  rw [conjugatePair, Matrix.mul_one, h]

theorem offConeCommutes (h : Vᴴ * V = 1) :
    Commute ((U ⊗ₖ V)ᴴ * (A ⊗ₖ (1 : Matrix β β ℂ)) * (U ⊗ₖ V))
      ((1 : Matrix α α ℂ) ⊗ₖ B) := by
  rw [causalPull _ _ _ h]
  exact disjointOrder _ _

theorem pairIsometry (h : Uᴴ * U = 1) (k : Vᴴ * V = 1) :
    (U ⊗ₖ V)ᴴ * (U ⊗ₖ V) = 1 := by
  rw [conjTranspose_kronecker, ← mul_kronecker_mul, h, k, one_kronecker_one]

theorem outsideChannel {ι : Type*} [Fintype ι] (K : ι → Matrix β β ℂ)
    (h : ∑ i, (K i)ᴴ * K i = 1) :
    ∑ i, ((1 : Matrix α α ℂ) ⊗ₖ K i)ᴴ * (A ⊗ₖ (1 : Matrix β β ℂ)) *
      ((1 : Matrix α α ℂ) ⊗ₖ K i) = A ⊗ₖ (1 : Matrix β β ℂ) := by
  simp only [conjugatePair, conjTranspose_one, Matrix.one_mul, Matrix.mul_one]
  ext ⟨u,v⟩ ⟨x,y⟩
  simp only [Matrix.sum_apply, kroneckerMap_apply, ← Finset.mul_sum]
  have he := congrArg (fun m : Matrix β β ℂ => m v y) h
  simp only [Matrix.sum_apply] at he
  rw [he]

end

section
variable {α : Type*} [DecidableEq α] (A : Matrix α α ℂ)

theorem leftSeesNoPhase {i j : α} (h : i ≠ j) :
    (A ⊗ₖ (1 : Matrix α α ℂ)) (i,i) (j,j) = 0 := by
  simp [h]

theorem rightSeesNoPhase {i j : α} (h : i ≠ j) :
    ((1 : Matrix α α ℂ) ⊗ₖ A) (i,i) (j,j) = 0 := by
  simp [h]

omit [DecidableEq α] in
theorem bothSeePhase (i j : α) :
    (A ⊗ₖ A) (i,i) (j,j) = A i j * A i j := by
  rfl

variable [Fintype α]
theorem independentControl (U V : Matrix α α ℂ) (z : ℂ)
    (h : U * Uᴴ = 1) (k : Uᴴ * U = 1) :
    Uᴴ * V = z • (1 : Matrix α α ℂ) ↔ V = z • U := by
  constructor
  · intro e
    have g := congrArg (fun m : Matrix α α ℂ => U * m) e
    simpa only [← Matrix.mul_assoc, h, Matrix.one_mul, Matrix.mul_smul,
      Matrix.mul_one] using g
  · intro e
    rw [e, Matrix.mul_smul, k]

theorem reverseEdge (K : Matrix α α ℂ) (hk : K * K = 0) :
    (K+Kᴴ)*(K+Kᴴ) = Kᴴ*K + K*Kᴴ := by
  have h : Kᴴ*Kᴴ=0 := by rw [← conjTranspose_mul, hk, conjTranspose_zero]
  simp only [add_mul, mul_add, h, hk, add_zero, add_comm]

end

theorem signedTransport (s l r n : ℝ) :
    (l-s)-(r-s) = (n-r)-(n-l) := by ring

theorem freeCharge (s l r n a b u v : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hn : n=(1+b/a)*(l+r)/2-b/a*s) :
    (l-s)/a+u+((r-s)/a+v) = (n-r)/b+u+((n-l)/b+v) := by
  rw [hn]
  field_simp
  ring

theorem oldCharge (a b f : ℝ) (_ha : a ≠ 0) :
    (a*(1-f))^2/(2*a)+b*(f-f^2/2) = a/2+(b-a)*(f-f^2/2) := by
  field_simp
  ring

theorem writePrice (d f : ℝ) (hd : d ≠ 0) :
    d*(1-f)/d+f = 1 ∧ (d*(1-f))^2/(2*d)+d*(f-f^2/2) = d/2 := by
  constructor <;> field_simp <;> ring

theorem recoverBottom (l c₁ c₂ f g : ℝ)
    (h₁ : l-f = c₁) (h₂ : l-g = c₂) (he : c₁=c₂) : f=g := by
  linarith

end DirectedWire

#print axioms DirectedWire.disjointOrder
#print axioms DirectedWire.conjugatePair
#print axioms DirectedWire.causalPull
#print axioms DirectedWire.offConeCommutes
#print axioms DirectedWire.pairIsometry
#print axioms DirectedWire.outsideChannel
#print axioms DirectedWire.leftSeesNoPhase
#print axioms DirectedWire.rightSeesNoPhase
#print axioms DirectedWire.bothSeePhase
#print axioms DirectedWire.independentControl
#print axioms DirectedWire.reverseEdge
#print axioms DirectedWire.signedTransport
#print axioms DirectedWire.freeCharge
#print axioms DirectedWire.oldCharge
#print axioms DirectedWire.writePrice
#print axioms DirectedWire.recoverBottom
