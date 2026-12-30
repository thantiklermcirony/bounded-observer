import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Echo427

open Finset
variable {ι : Type}

theorem timingTransfer (s : Finset ι) (w a b : ι → ℝ) (L U : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (lo : ∀ i ∈ s, L*a i ≤ b i)
    (hi : ∀ i ∈ s, b i ≤ U*a i) :
    L*(∑ i ∈ s, w i * a i) ≤ ∑ i ∈ s, w i * b i ∧
    ∑ i ∈ s, w i * b i ≤ U*(∑ i ∈ s, w i * a i) := by
  rw [mul_sum, mul_sum]
  constructor
  · apply sum_le_sum
    intro i h
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (lo i h) (hw i h)
  · apply sum_le_sum
    intro i h
    rw [mul_left_comm U]
    exact mul_le_mul_of_nonneg_left (hi i h) (hw i h)

theorem zeroTwoLags (s : Finset ι) (a b e : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (za : ∑ i ∈ s, a i = 0) (zb : ∑ i ∈ s, b i = 0)
    (frequencies : ∀ i ∈ s, a i = 0 → b i = 0 → e i = 0) :
    ∑ i ∈ s, e i = 0 := by
  apply sum_eq_zero
  intro i hi
  exact frequencies i hi ((sum_eq_zero_iff_of_nonneg ha).mp za i hi)
    ((sum_eq_zero_iff_of_nonneg hb).mp zb i hi)

theorem eventShift (s : Finset ι) (f g : ι → ℝ) (r : ℝ)
    (bound : ∑ i ∈ s, |f i-g i| ≤ r) :
    |(∑ i ∈ s, f i)-(∑ i ∈ s, g i)| ≤ r := by
  rw [← sum_sub_distrib]
  exact (abs_sum_le_sum_abs _ _).trans bound

theorem conditioning (s : Finset ι) (g q : ι → ℝ) (G e r : ℝ)
    (hg : ∀ i ∈ s, 0 ≤ g i) (hs : ∑ i ∈ s, g i = G)
    (hq : ∑ i ∈ s, q i = e) (hG : 0 < G) (he : 0 < e)
    (bound : ∑ i ∈ s, |g i-q i| ≤ r*e) :
    (∑ i ∈ s, |g i/G-q i/e|)/2 ≤ r := by
  have hge := eventShift s g q (r*e) bound
  rw [hs, hq] at hge
  have h1 : ∑ i ∈ s, |g i/G-g i/e| ≤ r := by
    simp_rw [show ∀ i, g i/G-g i/e = g i*(1/G-1/e) by intro i; ring, abs_mul]
    rw [← sum_mul, sum_congr rfl (fun i hi => abs_of_nonneg (hg i hi)), hs]
    rw [← abs_of_pos hG, ← abs_mul, abs_of_pos hG,
      show G*(1/G-1/e) = (e-G)/e by field_simp, abs_div, abs_of_pos he,
      div_le_iff₀ he, abs_sub_comm]
    exact hge
  have h2 : ∑ i ∈ s, |g i/e-q i/e| ≤ r := by
    simp_rw [← sub_div, abs_div, abs_of_pos he]
    rw [← sum_div, div_le_iff₀ he]
    exact bound
  have h := sum_le_sum (s:=s) (fun i _ => abs_sub_le (g i/G) (g i/e) (q i/e))
  rw [sum_add_distrib] at h
  linarith

theorem rejection (rate noise L e : ℝ) (record : rate ≤ L*e+noise)
    (excess : noise < rate) (pos : 0 ≤ L) : 0 < e := by
  by_contra! h
  linarith [mul_nonpos_of_nonneg_of_nonpos pos h]

end Echo427

#print axioms Echo427.timingTransfer
#print axioms Echo427.zeroTwoLags
#print axioms Echo427.eventShift
#print axioms Echo427.conditioning
#print axioms Echo427.rejection
