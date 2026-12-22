import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/- Return correlations indexed by multiples of the spacing difference.
   See Lifetime.md for their derivation from the scatterer. -/
namespace Residence
open Filter Topology

/-- The complete boundary term of a weighted second difference. -/
theorem weighted (A C : ℕ → ℂ) (p q : ℂ)
    (step : ∀ j, A (j+1) = p*q*(2*C (j+1)-C j-C (j+2))) (N : ℕ) :
    ∑ j ∈ Finset.range N, ((j:ℂ)+1)*A (j+1) =
      p*q*(((N:ℂ)+1)*C N - (N:ℂ)*C (N+1) - C 0) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, step n, Nat.cast_succ]
    ring

/-- There is no implicit infinite boundary correction under the stated
    decays. Both follow from stable finite recurrence in the nonresonant case. -/
theorem sum_rule (A C : ℕ → ℂ) (p q : ℂ)
    (step : ∀ j, A (j+1) = p*q*(2*C (j+1)-C j-C (j+2)))
    (lo : Tendsto (fun N : ℕ => ((N:ℂ)+1)*C N) atTop (𝓝 0))
    (hi : Tendsto (fun N : ℕ => (N:ℂ)*C (N+1)) atTop (𝓝 0)) :
    Tendsto (fun N : ℕ => ∑ j ∈ Finset.range N, ((j:ℂ)+1)*A (j+1))
      atTop (𝓝 (-(p*q*C 0))) := by
  simp_rw [weighted A C p q step]
  simpa using ((lo.sub hi).sub_const (C 0)).const_mul (p*q)

/-- The residue generating relation has been supplied, after
    differentiating at one. The phase variable is nonzero and off resonance. -/
theorem lifetime (A C : ℕ → ℂ) (p q z d g : ℂ)
    (step : ∀ j, A (j+1) = p*q*(2*C (j+1)-C j-C (j+2)))
    (lo : Tendsto (fun N : ℕ => ((N:ℂ)+1)*C N) atTop (𝓝 0))
    (hi : Tendsto (fun N : ℕ => (N:ℂ)*C (N+1)) atTop (𝓝 0))
    (folded : Tendsto (fun N : ℕ => ∑ j ∈ Finset.range N, ((j:ℂ)+1)*A (j+1))
      atTop (𝓝 (z*d/(1-z)^2)))
    (hz : z ≠ 0) (away : 1-z ≠ 0) :
    (g*d*C 0) * (p*q*((1-z)*(1-z⁻¹))) = g*d^2 := by
  have h := tendsto_nhds_unique (sum_rule A C p q step lo hi) folded
  have e := (eq_div_iff (pow_ne_zero 2 away)).mp h
  have k : z * ((1-z)*(1-z⁻¹)) = -(1-z)^2 := by
    field_simp
    ring
  apply mul_left_cancel₀ hz
  calc
    _ = g*d*p*q*C 0 * (z*((1-z)*(1-z⁻¹))) := by ring
    _ = g*d*(-(p*q*C 0)*(1-z)^2) := by rw [k]; ring
    _ = _ := by rw [e]; ring

/-- Failure bound at a finite observation deadline for a decreasing survival. -/
theorem tail_bound (S : ℕ → ℝ) (mono : Antitone S) (H : ℕ) (B : ℝ)
    (total : ∑ i ∈ Finset.range (H+1), S i ≤ B) :
    ((H:ℝ)+1)*S H ≤ B := by
  have h : ∑ _i ∈ Finset.range (H+1), S H ≤ ∑ i ∈ Finset.range (H+1), S i :=
    Finset.sum_le_sum (fun _ hi => mono (Nat.le_of_lt_succ (Finset.mem_range.mp hi)))
  simpa using le_trans h total

end Residence
