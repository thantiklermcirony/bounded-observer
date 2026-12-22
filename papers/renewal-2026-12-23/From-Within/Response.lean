import Mathlib

noncomputable section
namespace Response

variable {X : Type*} [AddCommGroup X] [Module ℝ X]

/-- Both intervals run forward. The first argument moves with the state,
the second moves with the measured effect. -/
def recovered (B : X →ₗ[ℝ] X →ₗ[ℝ] ℝ) (L R : ℝ → X) :=
  B (L 1) (R 2) + B (L 2) (R 1) - B (L 1) (R 1) - B (L 2) (R 2)

theorem twoRates (B : X →ₗ[ℝ] X →ₗ[ℝ] ℝ) (C V : X) :
    recovered B (fun r => C - r • V) (fun r => C + r • V) = B V V := by
  simp only [recovered, map_sub, map_add, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul]
  ring

theorem oneRate (B : X →ₗ[ℝ] X →ₗ[ℝ] ℝ) (C V : X) (r : ℝ)
    (sym : B C V = B V C) :
    B (C - r • V) (C + r • V) = B C C - r^2 * B V V := by
  simp only [map_sub, map_add, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul,sym]
  ring

def gap (n W erased : ℝ) := (n-2)*W - n*erased

variable {ι : Type*} [Fintype ι]

def total (w : ι → ℝ) := ∑ i, w i
def retained (n : ℝ) (w : ι → ℝ) (s : ι → ℕ) :=
  ∑ i, (1 - (s i : ℝ)/n)*w i

theorem excess (n : ℝ) (hn : 0 < n) (w : ι → ℝ) (s : ι → ℕ) :
    gap n (total w) (retained n w s) = ∑ i, ((s i : ℝ)-2)*w i := by
  unfold gap total retained
  rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  field_simp
  ring

theorem certify (n : ℝ) (hn : 0 < n) (w : ι → ℝ) (s : ι → ℕ)
    (pos : ∀ i, 0 ≤ w i) (floorSize : ∀ i, w i ≠ 0 → 2 ≤ s i) :
    gap n (total w) (retained n w s) = 0 ↔ ∀ i, w i ≠ 0 → s i = 2 := by
  have nn (i : ι) (_ : i ∈ Finset.univ) : 0 ≤ ((s i : ℝ)-2)*w i := by
    by_cases h : w i = 0
    · simp [h]
    exact mul_nonneg (sub_nonneg.mpr (by exact_mod_cast floorSize i h)) (pos i)
  rw [excess n hn,Finset.sum_eq_zero_iff_of_nonneg nn]
  constructor
  · intro h i hi
    have e := sub_eq_zero.mp ((mul_eq_zero.mp (h i (Finset.mem_univ _))).resolve_right hi)
    exact_mod_cast e
  · intro h i _
    by_cases u : w i = 0
    · simp [u]
    simp [h i u]

theorem tail (n : ℝ) (hn : 0 < n) (w : ι → ℝ) (s : ι → ℕ)
    (pos : ∀ i, 0 ≤ w i) (floorSize : ∀ i, w i ≠ 0 → 2 ≤ s i) :
    (∑ i, if 2 < s i then w i else 0) ≤ gap n (total w) (retained n w s) := by
  rw [excess n hn]
  apply Finset.sum_le_sum
  intro i _
  by_cases z : w i = 0
  · simp [z]
  have lo := floorSize i z
  split
  · next h =>
      have u : (3 : ℝ) ≤ (s i : ℝ) := by exact_mod_cast (show 3 ≤ s i by omega)
      exact le_mul_of_one_le_left (pos i) (by linarith)
  · next h =>
      rw [show s i = 2 by omega]
      simp

/-- Distinct costs. An active resonance on two sites forces equal spacing. -/
theorem spacing {a b : ℝ} (ha : 0 < a) (hab : a < b)
    (x y : ℝ) (hx : x = 0 ∨ x = a ∨ x = b) (hy : y = 0 ∨ y = b)
    (e : 2*a = x+y) :
    b = 2*a := by
  rcases hx with h|h|h <;> rcases hy with u|u <;> linarith

end Response

#print axioms Response.twoRates
#print axioms Response.oneRate
#print axioms Response.excess
#print axioms Response.certify
#print axioms Response.tail
#print axioms Response.spacing
