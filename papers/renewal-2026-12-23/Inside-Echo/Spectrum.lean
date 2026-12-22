import Mathlib

/-! Clock multiples are in units of π/r. Extra windings give absolute frequency ≥ r+1. -/
namespace Spectrum

theorem oddSquares (m : ℕ) : ∑ j ∈ Finset.range m, (2*(j:ℝ)+1)^2 =
    (m:ℝ)*(4*(m:ℝ)^2-1)/3 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, ih,Nat.cast_succ]
    ring

theorem speed (m : ℕ) (h : m ≠ 0) :
    (∑ j ∈ Finset.range m, (2*(j:ℝ)+1)^2) / ((m:ℝ)*(2*m:ℝ)^2) =
      (1-1/(2*m:ℝ)^2)/3 := by
  rw [oddSquares]
  have hn : (m:ℝ) ≠ 0 := by exact_mod_cast h
  field_simp
  ring

theorem firstAlias (r w v : ℝ) (ha : |w| ≤ r-1) (hb : r+1 ≤ |v|) :
    w^2 + 4*r ≤ v^2 := by
  have a := pow_le_pow_left₀ (abs_nonneg _) ha 2
  have b := pow_le_pow_left₀ (by linarith [abs_nonneg w] : 0 ≤ r+1) hb 2
  rw [sq_abs] at a b
  linarith

theorem totalGap {ι : Type*} [Fintype ι] (r : ℝ) (p w v : ι → ℝ) (bad : Finset ι)
    (nonneg : ∀ j, 0 ≤ p j)
    (far : ∀ j ∈ bad, (w j)^2 + 4*r ≤ (v j)^2)
    (near : ∀ j ∉ bad, w j = v j) :
    (∑ j, p j*(w j)^2) + 4*r*(∑ j ∈ bad, p j) ≤ ∑ j, p j*(v j)^2 := by
  classical
  have he : (∑ j ∈ bad, p j) = ∑ j, if j ∈ bad then p j else 0 := by
    rw [←Finset.sum_filter]; simp
  rw [he,Finset.mul_sum,←Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  by_cases h : i ∈ bad
  · simp only [h,↓reduceIte]
    have u := mul_le_mul_of_nonneg_left (far i h) (nonneg i)
    linarith
  · simp [h,near i h]

theorem sampleIrrational (x : ℝ) (h : Irrational x) (k z : ℤ)
    (e : (k:ℝ)*x = (z:ℝ)) : k = 0 := by
  by_contra hn
  have hk : (k:ℝ) ≠ 0 := by exact_mod_cast hn
  apply h
  refine ⟨(z:ℚ)/k, ?_⟩
  push_cast
  exact (div_eq_iff hk).mpr (by linarith)

theorem finiteCutoff (p gap err : ℝ) (hg : 0 < gap)
    (cost : gap^2*p ≤ err^2) : p ≤ (err/gap)^2 := by
  rw [div_pow, le_div_iff₀ (by positivity)]
  linarith

end Spectrum

#print axioms Spectrum.oddSquares
#print axioms Spectrum.speed
#print axioms Spectrum.firstAlias
#print axioms Spectrum.totalGap
#print axioms Spectrum.sampleIrrational
#print axioms Spectrum.finiteCutoff
