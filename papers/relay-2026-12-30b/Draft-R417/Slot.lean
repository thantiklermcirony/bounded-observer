import InsideKernel.Law

open Matrix
open scoped Matrix

namespace Slot417

variable {ν κ : Type*} [Fintype ν] [Fintype κ]

omit [Fintype κ] in
theorem difference [DecidableEq κ] (F : ℕ → Matrix ν κ ℂ) (t : ℕ → ℂ)
    (gram : ∀ i j, (F i)ᴴ * F j = t (max i j) • (1 : Matrix κ κ ℂ))
    (i j : ℕ) :
    (F i - F (i+1))ᴴ * (F j - F (j+1)) =
      if i=j then (t i-t (i+1)) • (1 : Matrix κ κ ℂ) else 0 := by
  rw [conjTranspose_sub, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub]
  simp only [gram]
  rcases lt_trichotomy i j with lt|eq|gt
  · simp [max_eq_right lt.le, max_eq_right (show i ≤ j+1 by omega),
      max_eq_right (show i+1 ≤ j by omega), max_eq_right (show i+1 ≤ j+1 by omega), lt.ne]
  · subst j
    rw [ite_eq_left rfl, max_self, max_self, max_eq_right (Nat.le_succ i),
      max_eq_left (Nat.le_succ i), sub_self, sub_zero, sub_smul]
  · simp [max_eq_left gt.le, max_eq_left (show j ≤ i+1 by omega),
      max_eq_left (show j+1 ≤ i by omega), max_eq_left (show j+1 ≤ i+1 by omega), gt.ne']

theorem slots {ι : Type*} [Fintype ι] [DecidableEq ι]
    (f : ι → (κ → ℂ) →ₗ[ℂ] (ν → ℂ))
    (g : ι → (ν → ℂ) →ₗ[ℂ] (κ → ℂ))
    (read : ∀ i j v, g i (f j v) = if i=j then v else 0) :
    Fintype.card ι * Fintype.card κ ≤ Fintype.card ν := by
  let enc : (ι → κ → ℂ) →ₗ[ℂ] (ν → ℂ) := {
    toFun := fun v => ∑ i, f i (v i)
    map_add' := by intros; simp [Finset.sum_add_distrib]
    map_smul' := by intros; simp [Finset.smul_sum] }
  have recover (v : ι → κ → ℂ) (i : ι) : g i (enc v) = v i := by
    simp [enc, map_sum, read]
  have inj : Function.Injective enc := by
    intro v w same
    funext i
    rw [← recover v i, ← recover w i, same]
  have h := LinearMap.finrank_le_finrank_of_injective inj
  simpa [Module.finrank_pi, Module.finrank_pi_fintype] using h

end Slot417

#print axioms Slot417.difference
#print axioms Slot417.slots
