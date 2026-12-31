import InsideKernel.Law
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
open Finset

namespace Inside537.Reuse
open InsideKernel.Reconstruction Matrix
variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}

noncomputable def vec (Q : QuantumWeb M n) (x : M) :
    EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun t => Q.act x t.1 t.2

theorem entry (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x y : M) :
    inner ℂ (vec Q x) (vec Q y) = W (y * star x) := by
  rw [t,map_mul,Q.echo,EuclideanSpace.inner_eq_star_dotProduct]
  simp [vec,dotProduct,Fintype.sum_prod_type,trace,Matrix.mul_apply]

noncomputable def score (W : M → ℂ) (x : M) : ℝ := (W (x * star x)).re

theorem amount (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x : M) :
    score W x = ‖vec Q x‖^2 := by
  rw [score,← entry W Q t x x,inner_self_eq_norm_sq_to_K]
  simp [pow_two]

theorem failZero (W : M → ℂ) (law : Law W) (x : M) (h : score W x = 0)
    (y : M) : W (y * star x) = 0 := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have rep := fun j => (t j).symm
  rw [amount W Q rep] at h
  rw [← entry W Q rep, norm_eq_zero.mp (sq_eq_zero_iff.mp h),inner_zero_left]

theorem same (W : M → ℂ) (law : Law W) (x y : M)
    (h : score W x = 1) (cap : score W y ≤ 1) (cross : W (y * star x) = 1) :
    score W y = 1 := by
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have rep := fun j => (t j).symm
  rw [amount W Q rep] at h cap ⊢
  have s := norm_inner_le_norm (𝕜 := ℂ) (vec Q x) (vec Q y)
  rw [entry W Q rep, cross,norm_one] at s
  have hx : ‖vec Q x‖ = 1 := by nlinarith [norm_nonneg (vec Q x)]
  rw [hx,one_mul] at s
  nlinarith

theorem neighbour (W : M → ℂ) (law : Law W) (x y f g : M)
    (c : ℂ) (overlap : c ≠ 0) (sameData : c = c * W (y * star x) + W (g * star f))
    (left : score W x + score W f = 1)
    (right : score W y + score W g = 1) (perfect : score W x = 1) :
    score W y = 1 := by
  have zero := failZero W law f (by linarith) g
  obtain ⟨n,Q,t⟩ := (one_law_iff_quantum W).mp law
  have pos : 0 ≤ score W g := by
    rw [amount W Q (fun j => (t j).symm)]
    positivity
  apply same W law x y perfect (by linarith)
  rw [zero,add_zero] at sameData
  exact mul_left_cancel₀ overlap (by rw [mul_one];exact sameData.symm)

theorem passAlong {I : Type*} (W : M → ℂ) (law : Law W)
    (ok bad : I → M) (c : I → I → ℂ)
    (split : ∀ i, score W (ok i) + score W (bad i) = 1)
    (joint : ∀ i j, c i j = c i j * W (ok j * star (ok i)) + W (bad j * star (bad i)))
    (i j : I) (start : score W (ok i) = 1)
    (route : Relation.ReflTransGen (fun a b => c a b ≠ 0) i j) :
    score W (ok j) = 1 := by
  induction route with
  | refl => exact start
  | tail _ e ih => exact neighbour W law _ _ _ _ _ e (joint _ _) (split _) (split _) ih

end Inside537.Reuse

#print axioms Inside537.Reuse.entry
#print axioms Inside537.Reuse.amount
#print axioms Inside537.Reuse.failZero
#print axioms Inside537.Reuse.same
#print axioms Inside537.Reuse.neighbour
#print axioms Inside537.Reuse.passAlong
