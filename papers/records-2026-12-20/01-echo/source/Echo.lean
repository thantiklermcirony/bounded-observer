import Mathlib

/-!
A finite, monitored return identity. The port projection P has rank one
in the application. No assertion of physical Einstein gravity is made.
-/
open Matrix Filter Topology
open scoped BigOperators ComplexConjugate
namespace Echo
variable {d : ℕ}
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

/-- No-click propagation of an incoming wave. -/
def step (U P : Mat d) : Mat d := (1 - P) * U

theorem defect (U P : Mat d) (hu : U * Uᴴ = 1)
    (hp : Pᴴ = P) (hid : P * P = P) :
    step U P * (step U P)ᴴ = 1 - P := by
  rw [step, conjTranspose_mul, conjTranspose_sub, conjTranspose_one, hp,
      ← mul_assoc, mul_assoc (1 - P) U, hu, mul_one, sub_mul, one_mul,
      mul_sub, mul_one, hid, sub_self, sub_zero]

theorem telescope (A P : Mat d) (ha : A * Aᴴ = 1 - P) (N : ℕ) :
    ∑ k ∈ Finset.range N, A ^ k * P * (A ^ k)ᴴ = 1 - A ^ N * (A ^ N)ᴴ := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, pow_succ, conjTranspose_mul,
        ← mul_assoc (A ^ n * A) Aᴴ, mul_assoc (A ^ n) A Aᴴ, ha]
    simp only [mul_sub, sub_mul, mul_one]
    abel

noncomputable def tail (A : Mat d) (k : ℕ) : ℝ := (trace (A ^ k * (A ^ k)ᴴ)).re
noncomputable def survive (A P : Mat d) (k : ℕ) : ℝ :=
  (trace (A ^ k * P * (A ^ k)ᴴ)).re

theorem finite_count (A P : Mat d) (ha : A * Aᴴ = 1 - P) (N : ℕ) :
    ∑ k ∈ Finset.range N, survive A P k = (d : ℝ) - tail A N := by
  have h := congrArg (fun B : Mat d => (trace B).re) (telescope A P ha N)
  simpa [survive, tail, trace_sum, trace_sub, trace_one, Complex.re_sum] using h

theorem mean_count (U P : Mat d) (hu : U * Uᴴ = 1)
    (hp : Pᴴ = P) (hid : P * P = P)
    (hvis : Tendsto (tail (step U P)) atTop (𝓝 0)) :
    Tendsto (fun N => ∑ k ∈ Finset.range N, survive (step U P) P k)
      atTop (𝓝 (d : ℝ)) := by
  simp_rw [finite_count _ _ (defect U P hu hp hid)]
  simpa using (tendsto_const_nhds (x := (d : ℝ))).sub hvis

/-- A change of sector weights is observable with one return statistic
exactly when the two sector values differ by a common affine calibration.
Testing all single-sector differences is sufficient. -/
theorem calibration_iff {ι : Type} [Fintype ι] (L T : ι → ℝ) (c : ℝ) (o : ι) :
    (∀ v : ι → ℝ, (∑ i, v i) = 0 → (∑ i, v i * L i) = c * ∑ i, v i * T i) ↔
      ∃ b : ℝ, ∀ i, L i = b + c * T i := by
  classical
  constructor
  · intro h
    refine ⟨L o - c * T o, fun i => ?_⟩
    have g := h (fun j => (if i = j then 1 else 0) - (if o = j then 1 else 0))
      (by simp [Finset.sum_sub_distrib])
    simp [sub_mul, Finset.sum_sub_distrib, ite_mul] at g
    linarith
  · rintro ⟨b,h⟩ v hv
    simp_rw [h, mul_add, ← mul_assoc, Finset.sum_add_distrib]
    rw [← Finset.sum_mul, hv, zero_mul, zero_add, Finset.mul_sum]
    exact Finset.sum_congr rfl (fun i _ => by ring)

theorem equal_cells {ι : Type} [Fintype ι] (b : ι → ℕ) (v : ι → ℝ)
    (hv : (∑ i, v i) = 0) (bulk : ℕ) :
    (∑ i, v i * Real.log (2 ^ b i)) =
      Real.log 2 * ∑ i, v i * ((bulk : ℝ) + b i) := by
  simp_rw [Real.log_pow, mul_add, Finset.sum_add_distrib]
  rw [← Finset.sum_mul, hv, zero_mul, zero_add, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun i _ => by ring)

#print axioms defect
#print axioms telescope
#print axioms finite_count
#print axioms mean_count
#print axioms calibration_iff
#print axioms equal_cells
end Echo
