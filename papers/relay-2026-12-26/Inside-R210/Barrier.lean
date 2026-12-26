import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Barrier210
noncomputable section
open Real Finset

variable {ι : Type*} [Fintype ι] {p ν h : ι → ℝ} {u v m Bu Bv : ℝ}

def F (p ν h : ι → ℝ) (t : ℝ) :=
  (∑ i, p i * exp (2*t*h i)) - ∑ i, ν i * exp (-2*t*h i)

def weight (p h : ι → ℝ) (m : ℝ) :=
  ∑ i, if m ≤ h i then p i else 0

def gain (u v a : ℝ) := exp (2*v*a) - exp (2*u*a)

theorem gain_pos (huv : u < v) (hm : 0 < m) : 0 < gain u v m := by
  apply sub_pos.mpr
  exact exp_lt_exp.mpr (mul_lt_mul_of_pos_right (by linarith) hm)

theorem gain_mono (hu : 0 ≤ u) (huv : u ≤ v) (hm : 0 ≤ m)
    {a : ℝ} (ha : m ≤ a) : gain u v m ≤ gain u v a := by
  have factor (z : ℝ) : gain u v z = exp (2*u*z) * (exp (2*(v-u)*z) - 1) := by
    rw [gain, mul_sub, ← exp_add, mul_one, show 2*u*z + 2*(v-u)*z = 2*v*z by ring]
  rw [factor, factor]
  have hd : 0 ≤ 2*(v-u) := by linarith
  apply mul_le_mul
  · exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left ha (by positivity))
  · exact sub_le_sub (exp_le_exp.mpr (mul_le_mul_of_nonneg_left ha hd)) le_rfl
  · exact sub_nonneg.mpr (one_le_exp_iff.mpr (mul_nonneg hd hm))
  · exact (exp_pos _).le

-- Both the increase of the forward term and the decrease of the reverse
-- term contribute with the same sign, even at a zero of the difference.
theorem rise (hp : ∀ i, 0 ≤ p i) (hν : ∀ i, 0 ≤ ν i) (hh : ∀ i, 0 ≤ h i)
    (hu : 0 < u) (huv : u < v) (hm : 0 < m) :
    gain u v m * weight p h m ≤ F p ν h v - F p ν h u := by
  have rev : (∑ i, ν i * exp (-2*v*h i)) ≤ ∑ i, ν i * exp (-2*u*h i) := by
    apply sum_le_sum
    intro i _
    exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr
      (mul_le_mul_of_nonneg_right (by linarith) (hh i))) (hν i)
  have fwd : gain u v m * weight p h m ≤
      (∑ i, p i * exp (2*v*h i)) - ∑ i, p i * exp (2*u*h i) := by
    rw [weight, mul_sum, ← sum_sub_distrib]
    apply sum_le_sum
    intro i _
    rw [← mul_sub, mul_comm (p i)]
    split
    · next hi => exact mul_le_mul_of_nonneg_right (gain_mono hu.le huv.le hm.le hi) (hp i)
    · rw [mul_zero]
      exact mul_nonneg (sub_nonneg.mpr (exp_le_exp.mpr
        (mul_le_mul_of_nonneg_right (by linarith) (hh i)))) (hp i)
  unfold F
  linarith only [fwd, rev]

theorem envelope (hp : ∀ i, 0 ≤ p i) (hν : ∀ i, 0 ≤ ν i) (hh : ∀ i, 0 ≤ h i)
    (hu : 0 < u) (huv : u < v) (hm : 0 < m)
    (lo : |F p ν h u| ≤ Bu) (hi : |F p ν h v| ≤ Bv) :
    gain u v m * weight p h m ≤ Bu + Bv := by
  apply (rise hp hν hh hu huv hm).trans
  linarith only [(abs_le.mp lo).1, (abs_le.mp hi).2]

theorem two_zeros (hp : ∀ i, 0 ≤ p i) (hν : ∀ i, 0 ≤ ν i) (hh : ∀ i, 0 ≤ h i)
    (hu : 0 < u) (huv : u < v) (hm : 0 < m)
    (lo : F p ν h u = 0) (hi : F p ν h v = 0) :
    weight p h m = 0 := by
  have hr := rise hp hν hh hu huv hm
  rw [hi, lo, sub_zero] at hr
  have hn : 0 ≤ weight p h m := by
    apply sum_nonneg
    intro i _
    split
    · exact hp i
    · exact le_rfl
  exact le_antisymm (le_of_mul_le_mul_left (by rwa [mul_zero]) (gain_pos huv hm)) hn

theorem positive_atoms_vanish (hp : ∀ i, 0 ≤ p i) (hν : ∀ i, 0 ≤ ν i)
    (hh : ∀ i, 0 ≤ h i) (hu : 0 < u) (huv : u < v)
    (lo : F p ν h u = 0) (hi : F p ν h v = 0) (j : ι) (hj : 0 < h j) : p j = 0 := by
  have hw := two_zeros hp hν hh hu huv hj lo hi
  have hn : ∀ i ∈ (univ : Finset ι), 0 ≤ if h j ≤ h i then p i else 0 := by
    intro i _
    split
    · exact hp i
    · exact le_rfl
  have he := (sum_eq_zero_iff_of_nonneg hn).mp hw j (mem_univ j)
  simpa using he

-- Only the reverse total needs an upper bound for a single reading.
theorem single_reading (hp : ∀ i, 0 ≤ p i) (hν : ∀ i, 0 ≤ ν i)
    (hh : ∀ i, 0 ≤ h i) (hv : 0 ≤ v) (total : ∑ i, ν i ≤ 1) (m : ℝ) :
    exp (2*v*m) * weight p h m - 1 ≤ F p ν h v := by
  unfold F
  apply sub_le_sub
  · rw [weight, mul_sum]
    apply sum_le_sum
    intro i _
    split
    · next hi =>
        rw [mul_comm (p i)]
        exact mul_le_mul_of_nonneg_right
          (exp_le_exp.mpr (mul_le_mul_of_nonneg_left hi (by positivity))) (hp i)
    · rw [mul_zero]
      exact mul_nonneg (hp i) (exp_pos _).le
  · apply le_trans _ total
    apply sum_le_sum
    intro i _
    apply mul_le_of_le_one_right (hν i)
    exact exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (by linarith) (hh i))

end
end Barrier210

#print axioms Barrier210.gain_pos
#print axioms Barrier210.gain_mono
#print axioms Barrier210.rise
#print axioms Barrier210.envelope
#print axioms Barrier210.two_zeros
#print axioms Barrier210.positive_atoms_vanish
#print axioms Barrier210.single_reading
