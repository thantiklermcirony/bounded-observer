import Mathlib

/-! R378. A finite sign test under weight-preserving reversal.
The final numerical comparisons do not assert independence of runs. -/
namespace Parity378
open Finset
noncomputable section

variable {I : Type*} [Fintype I] {r : I → I} {p f : I → ℝ}

theorem half_on_support (hr : Function.Involutive r)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hw : ∀ i, p (r i) = p i) (hf : ∀ i, f (r i) = -f i)
    (ht : ∀ i, 0 < p i → f i ≠ 0) :
    (∑ i ∈ univ.filter (fun j => 0 < f j), p i) = 1/2 := by
  let g (i : I) := if 0 < f i then p i else 0
  let e : I ≃ I := ⟨r, r, hr, hr⟩
  have swap : (∑ i, g (r i)) = ∑ i, g i := Equiv.sum_comp e g
  have pair (i : I) : g i + g (r i) = p i := by
    unfold g
    rw [hf i, hw i]
    by_cases hi : 0 < p i
    · rcases lt_or_gt_of_ne (ht i hi) with h | h
      · simp [not_lt.mpr h.le, neg_pos.mpr h]
      · simp [h, not_lt.mpr (neg_nonpos.mpr h.le)]
    · have hz : p i = 0 := le_antisymm (le_of_not_gt hi) (hp i)
      simp [hz]
  have total : (∑ i, (g i + g (r i))) = ∑ i, p i := sum_congr rfl fun i _ => pair i
  rw [sum_add_distrib, swap, hn] at total
  rw [sum_filter]
  change (∑ i, g i) = 1/2
  linarith only [total]

theorem half_positive (hr : Function.Involutive r)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hw : ∀ i, p (r i) = p i) (hf : ∀ i, f (r i) = -f i)
    (ht : ∀ i, f i ≠ 0) :
    (∑ i ∈ univ.filter (fun j => 0 < f j), p i) = 1/2 :=
  half_on_support hr hp hn hw hf (fun i _ => ht i)

theorem four_short {x : ℝ} (hx : 0.95 ≤ x) : 0.05 < x/16 := by
  linarith only [hx]

theorem five_null : ((1 : ℝ)/2)^5 ≤ 0.05 := by
  norm_num

theorem five_alternative : (0.9913 : ℝ)^5 ≥ 0.95 := by
  norm_num

#print axioms half_on_support
#print axioms half_positive
#print axioms four_short
#print axioms five_null
#print axioms five_alternative

end
end Parity378
