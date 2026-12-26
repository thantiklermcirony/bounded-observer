import Delay
import Energy

namespace OneRecord
noncomputable section
open Matrix Delay Energy
open scoped ComplexConjugate

variable {M S I : Type*} [Fintype M] [DecidableEq M] [Fintype S]
variable (U : Matrix M M ℂ)

def Quiet (K : M → S → ℝ) : Prop :=
  let D : Matrix M M ℂ := diagonal (fun i => ((∑ s, K i s : ℝ) : ℂ))
  cost (D * U - U * D) = 0

def First (K P : M → S → ℝ) (c : S → ℝ) (u : ℝ) (i : M) (s : S) :=
  once (c s) u (P i s) (K i s)

def Next (K P Q : M → S → ℝ) (c d g : S → ℝ) (u : ℝ) (i : M) (s : S) :=
  twice (c s) (d s) (g s) u (P i s) (Q i s) (K i s)

theorem quietBalance (left : U * Uᴴ = 1) (right : Uᴴ * U = 1)
    (K : M → S → ℝ) (zero : Quiet U K) :
    Balanced (change (weights U) K) :=
  balanced (unitaryTable U left right) K
    ((generatorCost U (fun i => ∑ s, K i s)).symm.trans zero)

omit [Fintype M] [DecidableEq M] [Fintype S] in
theorem firstChange (K P : M → S → ℝ) (c : S → ℝ) (u : ℝ)
    (x : Support (weights U)) (s : S) :
    once (c s) u (change (weights U) P x s) (change (weights U) K x s) =
      change (weights U) (First K P c u) x s := by
  unfold change First once
  ring

omit [Fintype M] [DecidableEq M] [Fintype S] in
theorem nextChange (K P Q : M → S → ℝ) (c d g : S → ℝ) (u : ℝ)
    (x : Support (weights U)) (s : S) :
    twice (c s) (d s) (g s) u (change (weights U) P x s)
       (change (weights U) Q x s) (change (weights U) K x s) =
      change (weights U) (Next K P Q c d g u) x s := by
  unfold change Next twice once
  simp only [div_eq_mul_inv]
  ring

theorem delayToGeometry [LinearOrder I] (left : U * Uᴴ = 1) (right : Uᴴ * U = 1)
    (K : M → S → ℝ) (P : I → M → S → ℝ) (c : I → S → ℝ)
    (g : I → I → S → ℝ) (diag : ∀ i a, g i i a = (c i a)^2 - 1)
    (symm : ∀ i j a, g i j a = g j i a)
    (connected : ∀ a b, Delay.Path (change (weights U) K) a b)
    (zero : Quiet U K)
    (single : ∀ i u, u = 1 ∨ u = -1 → Quiet U (First K (P i) (c i) u))
    (pair : ∀ i j, i < j → ∀ u, u = 1 ∨ u = -1 →
        Quiet U (Next K (P i) (P j) (c i) (c j) (g i j) u)) :
    (∀ i a b, c i a = c i b) ∧
    (∀ i, Balanced (change (weights U) (P i))) ∧ (∀ i j a b, g i j a = g i j b) := by
  have rk := (closedMemory U left right K zero connected).2
  apply energyToGeometry (change (weights U) K)
    (fun i => change (weights U) (P i)) c g rk diag symm
  · intro i u sign x
    simp_rw [firstChange]
    exact quietBalance U left right _ (single i u sign) x
  · intro i j lt u sign x
    simp_rw [nextChange]
    exact quietBalance U left right _ (pair i j lt u sign) x

end
end OneRecord

#print axioms OneRecord.quietBalance
#print axioms OneRecord.firstChange
#print axioms OneRecord.nextChange
#print axioms OneRecord.delayToGeometry
