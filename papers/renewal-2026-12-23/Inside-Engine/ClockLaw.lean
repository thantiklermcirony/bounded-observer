import Mathlib
import Triples

namespace ClockLaw
open Spacing Selection Counting Triples

/-- The number of ordered pairs at the total energy of input pair (i,l). -/
def equalSums (a : ℕ → ℤ) (m i l : ℕ) : ℤ :=
  ∑ j ∈ Finset.range m, ∑ k ∈ Finset.range m, collision a i l j k

noncomputable def probability (a : ℕ → ℤ) (m : ℕ) : ℝ :=
  (∑ i ∈ Finset.range m, ∑ l ∈ Finset.range m, (equalSums a m i l:ℝ)) / (m:ℝ)^3

noncomputable def limit (m : ℕ) : ℝ := (2+1/(m:ℝ)^2)/3

theorem count (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) (hm : 0 < m) :
    probability a m*(m:ℝ)^3 + 4*missing a m = (2*(m:ℝ)^3+m)/3 := by
  have e : 3*(box m (collision a):ℝ) + 12*(missing a m:ℝ) = 2*(m:ℝ)^3+m := by
    exact_mod_cast countLaw a inc m
  have val : probability a m*(m:ℝ)^3=(box m (collision a):ℝ) := by
    rw [probability, div_mul_cancel₀ _ (by positivity)]
    simp [box,equalSums]
  rw [val]
  linarith

theorem exactGap (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) (hm : 0 < m) :
    limit m - probability a m = 4*missing a m/(m:ℝ)^3 :=
  deficit m (probability a m) (missing a m) (by positivity) (count a inc m hm)

theorem optimal (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) (hm : 0 < m) :
    probability a m ≤ limit m ∧ (probability a m = limit m ↔ Progression a m) := by
  constructor
  · have h := exactGap a inc m hm
    apply sub_nonneg.mp; rw [h]; positivity
  · exact sharp a m hm _ (count a inc m hm)

theorem discrete (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) (hm : 0 < m)
    (p : limit m - 4/(m:ℝ)^3 < probability a m) : missing a m = 0 := by
  by_contra q
  have e : 1 ≤ (missing a m:ℝ) := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr q
  have le := div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left e (by norm_num : (0:ℝ) ≤ 4))
      (show 0 ≤ (m:ℝ)^3 by positivity)
  rw [mul_one] at le
  linarith [exactGap a inc m hm]

/-- A certified lower bound for the unknown-origin comparison fixes every frequency
in the symmetric primitive case, even below the optimum. -/
theorem chooseSpectrum (a : ℕ → ℤ) (inc : StrictMono a) (m : ℕ) (big : 2 ≤ m)
    (p : Primitive a m) (symm : a (m-1)+a 0 = -1)
    (read : ℝ) (sound : read ≤ probability a m)
    (near : limit m - 4/(m:ℝ)^3 < read) :
    ∀ j < m, 2*a j + 1 = 2*(j:ℤ)+1-m := by
  exact centred a m big (inc (by decide)) p
    (discrete a inc m (by omega) (lt_of_lt_of_le near sound)) symm

theorem eight : limit 8 - 4/(8:ℝ)^3 = 85/128 := by norm_num [limit]

end ClockLaw

#print axioms ClockLaw.count
#print axioms ClockLaw.exactGap
#print axioms ClockLaw.optimal
#print axioms ClockLaw.discrete
#print axioms ClockLaw.chooseSpectrum
#print axioms ClockLaw.eight
