import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Ring

/-! Finite arrays with arbitrary weights and arbitrary retarded response.
    The continuum argument is in README.md. -/
namespace Collection
variable {ι : Type*} [Fintype ι]

def output (τ : ℝ) (q p x : ι → ℝ) (K : ι → ι → ℝ) (i : ι) : ℝ :=
  q i + τ * p i + x i - ∑ j, K i j * p j

def setting (τ : ℝ) (w : ι → ℝ) (K : ι → ι → ℝ) (i : ι) : ℝ :=
  τ * w i - ∑ j, w j * K j i

theorem corrected (τ : ℝ) (q p x w : ι → ℝ) (K : ι → ι → ℝ) :
    ∑ i, (w i * output τ q p x K i - setting τ w K i * p i) =
    ∑ i, w i * (q i + x i) := by
  have h (i : ι) :
      w i * output τ q p x K i - setting τ w K i * p i =
      w i * (q i + x i) - (∑ j, w i * K i j * p j) +
        ∑ j, w j * K j i * p i := by
    unfold output setting
    simp_rw [sub_mul, mul_sub, Finset.mul_sum, Finset.sum_mul, mul_assoc]
    ring
  simp_rw [h, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  rw [Finset.sum_comm (f := fun i j => w i * K i j * p j)]
  ring

theorem commuting (f g c : ι → ℝ) :
    ∑ i, (f i * (c i * g i) - (c i * f i) * g i) = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  ring

theorem partition {κ : Type*} [Fintype κ] (u : κ → ι → ℝ)
    (cover : ∀ i, ∑ j, u j i = 1) (r : ι → ℝ) :
    ∑ j, ∑ i, u j i * r i = ∑ i, r i := by
  rw [Finset.sum_comm]
  simp_rw [← Finset.sum_mul, cover, one_mul]

#print axioms corrected
#print axioms commuting
#print axioms partition
end Collection
