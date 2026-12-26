import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Memory209
noncomputable section
open Finset

variable {ι : Type*} [Fintype ι] {p x : ι → ℝ} {c d w b : ℝ}

-- In the rate model, c and d are the records at one and two equal lags.
theorem variance_identity (h1 : ∑ i, p i = 1)
    (hc : ∑ i, p i * x i = c) (hd : ∑ i, p i * x i ^ 2 = d) :
    d - c^2 = ∑ i, p i * (x i - c)^2 := by
  symm
  calc
    _ = ∑ i, (p i * x i ^ 2 - p i * x i * (2*c) + p i * c^2) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = d - c^2 := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hc, hd, h1]
      ring

theorem variance_nonneg (hp : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1)
    (hc : ∑ i, p i * x i = c) (hd : ∑ i, p i * x i ^ 2 = d) :
    0 ≤ d - c^2 := by
  rw [variance_identity h1 hc hd]
  exact sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)

theorem variance_zero_iff (hp : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1)
    (hc : ∑ i, p i * x i = c) (hd : ∑ i, p i * x i ^ 2 = d) :
    d - c^2 = 0 ↔ ∀ i, 0 < p i → x i = c := by
  rw [variance_identity h1 hc hd, sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (hp i) (sq_nonneg _))]
  constructor
  · intro h i hi
    have he := (mul_eq_zero.mp (h i (mem_univ i))).resolve_left hi.ne'
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp he)
  · intro h i _
    rcases (hp i).eq_or_lt with he | hl
    · rw [← he, zero_mul]
    · rw [h i hl, sub_self, zero_pow (by decide : 2 ≠ 0), mul_zero]

theorem weighted_cauchy (q z : ι → ℝ) (hq : ∀ i, 0 ≤ q i) :
    (∑ i, q i * z i)^2 ≤ (∑ i, q i) * ∑ i, q i * z i ^ 2 := by
  have h := sum_mul_sq_le_sq_mul_sq univ (fun i => Real.sqrt (q i))
    (fun i => Real.sqrt (q i) * z i)
  simpa only [← mul_assoc, ← sq, mul_pow, Real.sq_sqrt (hq _)] using h

-- A subweight can include several copies of the same visible value b.
-- Cauchy is applied to the mass left after removing that subweight.
theorem visible_mass (h1 : ∑ i, p i = 1) (hc : ∑ i, p i * x i = c)
    (hd : ∑ i, p i * x i ^ 2 = d) {q : ι → ℝ} (hq : ∀ i, 0 ≤ q i)
    (hle : ∀ i, q i ≤ p i) (hw : ∑ i, q i = w) (hb : ∀ i, 0 < q i → x i = b) :
    w * (b-c)^2 ≤ (1-w) * (d-c^2) := by
  have remove : ∀ f : ℝ → ℝ, ∑ i, (p i - q i) * f (x i) =
      (∑ i, p i * f (x i)) - w * f b := by
    intro f
    simp only [sub_mul, sum_sub_distrib]
    rw [← hw, sum_mul]
    congr 1
    apply sum_congr rfl
    intro i _
    rcases (hq i).eq_or_lt with he | hl
    · rw [← he, zero_mul, zero_mul]
    · rw [hb i hl]
  have centered : ∑ i, p i * (x i - c) = 0 := by
    simp only [mul_sub, sum_sub_distrib]
    rw [← sum_mul, hc, h1, one_mul, sub_self]
  have h := weighted_cauchy (fun i => p i - q i) (fun i => x i - c)
    (fun i => sub_nonneg.mpr (hle i))
  rw [remove (fun z => z-c), remove (fun z => (z-c)^2),
    sum_sub_distrib, h1, hw, centered, ← variance_identity h1 hc hd] at h
  linarith only [h]

theorem visible_atom (hp : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1)
    (hc : ∑ i, p i * x i = c) (hd : ∑ i, p i * x i ^ 2 = d)
    (j : ι) (hb : x j = b) (hw : 0 < w) (hle : w ≤ p j) :
    w * (b-c)^2 ≤ (1-w) * (d-c^2) := by
  classical
  apply visible_mass h1 hc hd (q := fun i => if i = j then w else 0)
  · intro i
    split
    · exact hw.le
    · exact le_rfl
  · intro i
    split
    · next h => exact h.symm ▸ hle
    · exact hp i
  · simp
  · intro i hi
    by_cases h : i = j
    · exact h.symm ▸ hb
    · simp [h] at hi

end
end Memory209

#print axioms Memory209.variance_identity
#print axioms Memory209.variance_nonneg
#print axioms Memory209.variance_zero_iff
#print axioms Memory209.weighted_cauchy
#print axioms Memory209.visible_mass
#print axioms Memory209.visible_atom
