import Mathlib

namespace Switches
open Finset

theorem work (a b c d : ℝ) (hc : c^2 = 1) :
    -(a+b+c+d) + (c*a+c*b+c+d) = -(a+b)*(1-c) ∧
    (c=1 ∨ c= -1) := by
  constructor
  · ring
  · have h : (c-1)*(c+1)=0 := by nlinarith
    rcases mul_eq_zero.mp h with x | x
    · left; linarith
    · right; linarith

theorem separate (a b c : ℝ) :
    (((a*c+b*c)/2 + (-(a+b)/2))/2) = -(a+b)*(1-c)/4 := by ring

theorem witness {ι : Type*} (s : Finset ι) (p a b c : ι → ℝ)
    (h : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i * ((1+(((a i*c i+b i*c i)/2 + (-(a i+b i)/2))/2))/2)) =
      1/2 + (∑ i ∈ s, p i * (-(a i+b i)*(1-c i)))/8 := by
  have eq (i : ι) : p i * ((1+(((a i*c i+b i*c i)/2 + (-(a i+b i)/2))/2))/2)
      = p i/2 + p i * (-(a i+b i)*(1-c i))/8 := by ring
  simp_rw [eq]
  rw [sum_add_distrib, ← sum_div, ← sum_div, h]

theorem local_ratio :
    (139/200 + 5/200 : ℝ) = 4*(31/200+5/200) ∧
    (16/41 + 4/41 : ℝ) = 4*(1/41+4/41) := by norm_num

theorem gains :
    (4*(31/200-5/200) : ℝ) = 13/25 ∧
    (4*(1/41-4/41) : ℝ) = -12/41 ∧
    (1/2+(13/25)/8 : ℝ) = 113/200 := by norm_num

theorem recurrence (n : ℕ) (m : ℕ → ℝ) (t e : ℝ)
    (ht : 0 < t) (he : 0 ≤ e)
    (first : m 0 = 0) (last : m n = 0)
    (eq : ∀ j, 0 < j → j < n →
      |m j - (t/(1+t^2))*(m (j-1)+m (j+1))| ≤ e) (i : ℕ) (hi : i ≤ n) :
    (1-t)^2 * |m i| ≤ (1+t^2) * e := by
  have ne : (range (n+1)).Nonempty := ⟨0, mem_range.mpr (by omega)⟩
  obtain ⟨j, hj, hm⟩ := exists_max_image (range (n+1)) (fun j => |m j|) ne
  have hn := mem_range.mp hj
  apply le_trans (mul_le_mul_of_nonneg_left (hm i (mem_range.mpr (by omega)))
    (sq_nonneg (1-t)))
  by_cases h : j=0 ∨ j=n
  · rcases h with h | h <;> simp only [h,first,last,abs_zero,mul_zero] <;> positivity
  have hp := hm (j-1) (mem_range.mpr (by omega))
  have hq := hm (j+1) (mem_range.mpr (by omega))
  let c := t/(1+t^2)
  have hc : 0 < c := by unfold c; positivity
  have hw : |m j| ≤ e+c*(|m j|+|m j|) := by
    have htri := abs_add_le (m j - c*(m (j-1)+m (j+1))) (c*(m (j-1)+m (j+1)))
    rw [sub_add_cancel] at htri
    apply le_trans (htri.trans (add_le_add (eq j (by omega) (by omega)) le_rfl))
    rw [abs_mul, abs_of_pos hc]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
      ((abs_add_le _ _).trans (add_le_add hp hq)) hc.le)
  have h0 := mul_le_mul_of_nonneg_left hw (show (0:ℝ) ≤ 1+t^2 by positivity)
  have h1 : (1+t^2)*c = t := by unfold c; field_simp
  rw [mul_add, ← mul_assoc, h1] at h0
  nlinarith

end Switches
#print axioms Switches.work
#print axioms Switches.separate
#print axioms Switches.witness
#print axioms Switches.local_ratio
#print axioms Switches.gains
#print axioms Switches.recurrence
