import Mathlib

namespace Reload

open Finset

/-- The first-failure probabilities imply a measurable tail constraint. -/
theorem tail (f w : ℕ → ℝ) (p : ℝ) (h0 : f 0 = 1)
    (hb : ∀ i, f i - f (i+1) ≤ w i * (1-p)) (d : ℕ) :
    1 - f d ≤ (∑ j ∈ range d, w j) * (1-p) := by
  rw [Finset.sum_mul]
  calc
    1 - f d = ∑ j ∈ range d, (f j - f (j+1)) := by
      rw [Finset.sum_range_sub', h0]
    _ ≤ _ := Finset.sum_le_sum fun i _ => hb i

theorem cap (s p t : ℝ) (hs : 0 < s) (h : 1 - t ≤ s*(1-p)) :
    p ≤ (1 - 1/s) + t/s := by
  field_simp
  nlinarith

/-- A zero total slack forces each of the measured deficits to vanish. -/
theorem tight (f w : ℕ → ℝ) (p : ℝ) (h0 : f 0 = 1)
    (hb : ∀ i, f i - f (i+1) ≤ w i * (1-p)) (d : ℕ)
    (eq : 1 - f d = (∑ j ∈ range d, w j) * (1-p))
    (i : ℕ) (hi : i < d) : f i - f (i+1) = w i * (1-p) := by
  by_contra ne
  have lt : (∑ j ∈ range d, (f j - f (j+1))) < ∑ j ∈ range d, w j * (1-p) :=
    Finset.sum_lt_sum (fun j _ => hb j) ⟨i, mem_range.mpr hi, lt_of_le_of_ne (hb i) ne⟩
  rw [Finset.sum_range_sub', h0, ← Finset.sum_mul] at lt
  exact (ne_of_lt lt) eq

theorem missing_mass (s p t l a : ℝ) (hs : 0 < s) (ht' : 0 ≤ t) (ha : 0 ≤ a)
    (has : a ≤ s) (hl : 1-l ≤ a*(1-p)) (hu : l-t ≤ (s-a)*(1-p)) :
    |l - (1-a/s)| ≤ t + |s*(1-p)-1| := by
  have upper := abs_nonneg (s*(1-p)-1)
  have b : 0 ≤ s-a := by linarith
  have high : s*(1-p)-1 ≤ |s*(1-p)-1| := le_abs_self _
  rw [abs_le]
  constructor
  · field_simp
    nlinarith [mul_nonneg hs.le ht', mul_le_mul_of_nonneg_left high ha,
      mul_le_mul_of_nonneg_right has upper]
  · field_simp
    nlinarith [mul_le_mul_of_nonneg_left high b, mul_nonneg ha upper]

theorem gap_cost (c x y w k a r : ℝ) (hk : 0 < k)
    (hw : Real.pi ≤ w) (hg : k*w ≤ c)
    (hx : a*Real.pi/2 ≤ x) (hy : r*a*Real.pi/2 ≤ y) :
    Real.pi*(k+(1+r)*a/2) ≤ c+x+y ∧
    (c+x+y = Real.pi*(k+(1+r)*a/2) → w = Real.pi) := by
  have h := mul_le_mul_of_nonneg_left hw hk.le
  constructor
  · linarith
  · intro he
    by_contra ne
    have l := mul_lt_mul_of_pos_left (lt_of_le_of_ne hw (Ne.symm ne)) hk
    linarith
end Reload

#print axioms Reload.tail
#print axioms Reload.cap
#print axioms Reload.tight
#print axioms Reload.missing_mass
#print axioms Reload.gap_cost
