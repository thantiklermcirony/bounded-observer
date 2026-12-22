import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Scalar determinant stage for the 3 + 2 split.

Inputs are a finite symmetric shift sequence p[-k] = p[k], the mixed
multiplicity test, and the reduced formulas for the two running costs and
the minimum charge trace in units q = 6Y. Only the nonnegative half of p
is stored. The certificate concerns the arithmetic after this reduction.
-/

namespace ScalarTrace

open Finset

def supported (p : ℕ → ℤ) (N : ℕ) : Prop :=
  (N = 0 ∨ p N ≠ 0) ∧ ∀ k, N < k → p k = 0

def triple (p : ℕ → ℤ) : Prop := ∃ j, 3 ≤ |p j|

def tail (p : ℕ → ℤ) (N : ℕ) : ℤ := ∑ i ∈ range N, |p (i+1)|

def variation (p : ℕ → ℤ) (n : ℕ) : ℤ := ∑ i ∈ range n, |p i - p (i+1)|

def weak (p : ℕ → ℤ) (N : ℕ) : ℤ :=
  3*|p 0| + 6*tail p N + variation p (N+1)

def colour (p : ℕ → ℤ) (N : ℕ) : ℤ :=
  2*|p 0| + 4*tail p N + 2*∑ i ∈ range (N+1), |p i + p (i+1)|

def row (p : ℕ → ℤ) (i : ℕ) : ℤ :=
  (432*((i : ℤ)+1)^2 + 12)*|p (i+1)| +
  3*((6*(i : ℤ)+4)^2 + (6*(i : ℤ)+2)^2)*|p i + p (i+1)| +
  2*(6*(i : ℤ)+3)^2*|p i - p (i+1)| +
  (6*((i : ℤ)+1))^2*|p i - p (i+2)|

def charge (p : ℕ → ℤ) (N : ℕ) : ℤ :=
  6*|p 0| + ∑ i ∈ range (N+1), row p i

variable {p : ℕ → ℤ} {N : ℕ}

theorem variation_segment (p : ℕ → ℤ) {j n : ℕ} (hj : j ≤ n) :
    |p j - p n| ≤ variation p n - variation p j := by
  induction n, hj using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    have step : variation p (n+1) = variation p n + |p n - p (n+1)| :=
      sum_range_succ _ _
    rw [step]
    have h := abs_sub_le (p j) (p n) (p (n+1))
    omega

theorem tail_at (p : ℕ → ℤ) {i N : ℕ} (hi : i < N) :
    |p (i+1)| ≤ tail p N :=
  single_le_sum (f := fun k => |p (k+1)|) (fun _ _ => abs_nonneg _) (mem_range.mpr hi)

/-- A triple away from the centre costs at least 24 in the weak budget. -/
theorem displaced_triple (hs : supported p N) {i : ℕ} (h : 3 ≤ |p (i+1)|) :
    24 ≤ weak p N := by
  have hi : i < N := by
    by_contra h'
    rw [hs.2 (i+1) (by omega), abs_zero] at h
    omega
  have ht := tail_at p hi
  have h₁ := variation_segment p (show 0 ≤ i+1 by omega)
  have h₂ := variation_segment p (show i+1 ≤ N+1 by omega)
  rw [hs.2 (N+1) (by omega), sub_zero] at h₂
  rw [show variation p 0 = 0 by simp [variation], sub_zero] at h₁
  have h₃ := abs_sub (p 0) (p 0 - p (i+1))
  rw [sub_sub_cancel] at h₃
  have h₄ := abs_nonneg (p 0)
  unfold weak
  omega

/-- With a triple and the strict weak budget, the centre has magnitude
three to five. A nonconstant sequence must have centre magnitude three
and total absolute multiplicity one on the positive half. -/
theorem weak_cut (hs : supported p N) (hm : triple p) (hw : weak p N < 22) :
    3 ≤ |p 0| ∧ |p 0| ≤ 5 ∧ (N ≠ 0 → |p 0| = 3 ∧ tail p N = 1) := by
  have h₀ : 3 ≤ |p 0| := by
    obtain ⟨j, hj⟩ := hm
    cases j with
    | zero => exact hj
    | succ i => have := displaced_triple hs (i := i) hj; omega
  have ht : 0 ≤ tail p N := sum_nonneg (fun _ _ => abs_nonneg _)
  have hv := variation_segment p (show 0 ≤ N+1 by omega)
  rw [hs.2 (N+1) (by omega), sub_zero, show variation p 0 = 0 by simp [variation],
    sub_zero] at hv
  unfold weak at hw
  refine ⟨h₀, by omega, ?_⟩
  intro hn
  have hp := abs_pos.mpr (hs.1.resolve_left hn)
  have hu := tail_at p (show N-1 < N by omega)
  rw [show N-1+1 = N by omega] at hu
  omega

theorem row_bound (p : ℕ → ℤ) (i : ℕ) :
    (432*((i : ℤ)+1)^2 + 12)*|p (i+1)| ≤ row p i := by
  unfold row
  exact le_add_of_le_of_nonneg (le_add_of_le_of_nonneg (le_add_of_nonneg_right
    (by positivity)) (by positivity)) (by positivity)

/-- For shifts two or farther the extreme mixed pair suffices. -/
theorem far_shift (hs : supported p N) (hn : 2 ≤ N) : 1740 ≤ charge p N := by
  have hp : 1 ≤ |p N| := by
    have := abs_pos.mpr (hs.1.resolve_left (by omega))
    omega
  have h₁ : 1740 ≤ 432*((N : ℤ))^2 + 12 := by
    have hN : (2 : ℤ) ≤ N := by omega
    nlinarith
  have h₂ : 1740 ≤ (432*((N : ℤ))^2 + 12)*|p N| := by nlinarith
  have h₃ := row_bound p (N-1)
  rw [show N-1+1 = N by omega, show ((N-1 : ℕ) : ℤ)+1 = N by omega] at h₃
  have h₄ : row p (N-1) ≤ ∑ i ∈ range (N+1), row p i := by
    apply single_le_sum (f := row p) _ (mem_range.mpr (show N-1 < N+1 by omega))
    exact fun i _ => le_trans (by positivity) (row_bound p i)
  unfold charge
  have := abs_nonneg (p 0)
  omega

theorem first_shift_formula (hs : supported p 1) :
    charge p 1 = 42*|p 0| + 1242*|p 1| + 60*|p 0 + p 1| + 18*|p 0 - p 1| := by
  norm_num [charge, sum_range_succ, row, hs.2 2 (by decide), hs.2 3 (by decide)]
  ring

theorem first_shift_bound (hs : supported p 1) :
    120*|p 0| + 1200*|p 1| ≤ charge p 1 := by
  have h₁ := abs_sub (p 0 + p 1) (p 1)
  rw [add_sub_cancel_right] at h₁
  have h₂ := abs_add_le (p 0 + p 1) (p 0 - p 1)
  rw [show p 0 + p 1 + (p 0 - p 1) = 2*p 0 by ring, abs_mul,
    abs_of_pos (by decide : (0 : ℤ) < 2)] at h₂
  rw [first_shift_formula hs]
  omega

/-- A nonconstant sequence reaching 1560 or lower has exactly the two
opposite-sign solutions, related by reversing all signs. No weak or
colour bound is required for this statement. -/
theorem near_classification (hs : supported p N) (hm : triple p)
    (hn : N ≠ 0) (hq : charge p N ≤ 1560) :
    N = 1 ∧ |p 0| = 3 ∧ |p 1| = 1 ∧ p 0 = -3 * p 1 ∧ charge p N = 1560 := by
  have he : N = 1 := by
    by_contra h'
    have := far_shift hs (by omega)
    omega
  subst N
  have h₁ := first_shift_bound hs
  have h₂ := abs_pos.mpr (hs.1.resolve_left (by decide))
  have h₃ := abs_nonneg (p 0)
  have hb : |p 1| = 1 := by omega
  have ha : |p 0| = 3 := by
    obtain ⟨j, hj⟩ := hm
    rcases (show j = 0 ∨ j = 1 ∨ 1 < j by omega) with hj' | hj' | hj'
    · subst j; omega
    · subst j; omega
    · rw [hs.2 j hj', abs_zero] at hj; omega
  refine ⟨rfl, ha, hb, ?_, by omega⟩
  rw [first_shift_formula hs] at hq
  rcases (abs_eq (by decide : (0 : ℤ) ≤ 3)).mp ha with ha' | ha' <;>
    rcases (abs_eq (by decide : (0 : ℤ) ≤ 1)).mp hb with hb' | hb' <;>
    norm_num [ha', hb'] at hq <;> omega

theorem nonconstant_floor (hs : supported p N) (hm : triple p) (hn : N ≠ 0) :
    1560 ≤ charge p N := by
  by_contra h
  have := (near_classification hs hm hn (by omega)).2.2.2.2
  omega

theorem constant_costs (hs : supported p 0) :
    weak p 0 = 4*|p 0| ∧ colour p 0 = 4*|p 0| ∧ charge p 0 = 120*|p 0| := by
  norm_num [weak, colour, tail, variation, charge, sum_range_succ, row, hs.2 1 (by decide),
    hs.2 2 (by decide)]
  omega

/-- A strict trace cap below 1560 removes all determinant shifts. -/
theorem selection (hs : supported p N) (hm : triple p) (hw : weak p N < 22)
    (hq : charge p N < 1560) :
    N = 0 ∧ (∀ k, 0 < k → p k = 0) ∧ 3 ≤ |p 0| ∧ |p 0| ≤ 5 ∧
    weak p N = 4*|p 0| ∧ colour p N = 4*|p 0| ∧ charge p N = 120*|p 0| := by
  have hn : N = 0 := by
    by_contra h
    have := nonconstant_floor hs hm h
    omega
  subst N
  obtain ⟨hl, hu, _⟩ := weak_cut hs hm hw
  exact ⟨rfl, hs.2, hl, hu, constant_costs hs⟩

/-- A cap below 480 forces exactly three copies even without either
nonabelian budget. H may include extra nonnegative contributions. -/
theorem exactly_three (hs : supported p N) (hm : triple p)
    {H : ℤ} (hl : charge p N ≤ H) (hu : H < 480) :
    N = 0 ∧ (∀ k, 0 < k → p k = 0) ∧ |p 0| = 3 ∧ charge p N = 360 := by
  have hn : N = 0 := by
    by_contra h
    have := nonconstant_floor hs hm h
    omega
  subst N
  have hq := (constant_costs hs).2.2
  obtain ⟨j, hj⟩ := hm
  have he : j = 0 := by
    by_contra h
    rw [hs.2 j (by omega), abs_zero] at hj
    omega
  subst j
  exact ⟨rfl, hs.2, by omega, by omega⟩

def shifted (i : ℕ) : ℤ := if i = 0 then 3 else if i = 1 then -1 else 0

/-- Equality at 1560 is allowed by both strict running budgets. -/
theorem shifted_witness :
    supported shifted 1 ∧ triple shifted ∧ weak shifted 1 = 20 ∧
    colour shifted 1 = 16 ∧ charge shifted 1 = 1560 := by
  refine ⟨⟨Or.inr (by decide), ?_⟩, ⟨0, by decide⟩, ?_, ?_, ?_⟩
  · intro i hi
    simp [shifted, show i ≠ 0 by omega, show i ≠ 1 by omega]
  all_goals norm_num [weak, colour, tail, variation, charge, row, sum_range_succ, shifted]

def four (i : ℕ) : ℤ := if i = 0 then 4 else 0

/-- Equality at 480 allows four copies. -/
theorem four_witness :
    supported four 0 ∧ triple four ∧ weak four 0 = 16 ∧
    colour four 0 = 16 ∧ charge four 0 = 480 := by
  refine ⟨⟨Or.inl rfl, ?_⟩, ⟨0, by decide⟩, ?_, ?_, ?_⟩
  · intro i hi
    simp [four, show i ≠ 0 by omega]
  all_goals norm_num [weak, colour, tail, variation, charge, row, sum_range_succ, four]

end ScalarTrace

#print axioms ScalarTrace.variation_segment
#print axioms ScalarTrace.tail_at
#print axioms ScalarTrace.displaced_triple
#print axioms ScalarTrace.weak_cut
#print axioms ScalarTrace.row_bound
#print axioms ScalarTrace.far_shift
#print axioms ScalarTrace.first_shift_formula
#print axioms ScalarTrace.first_shift_bound
#print axioms ScalarTrace.near_classification
#print axioms ScalarTrace.nonconstant_floor
#print axioms ScalarTrace.constant_costs
#print axioms ScalarTrace.selection
#print axioms ScalarTrace.exactly_three
#print axioms ScalarTrace.shifted_witness
#print axioms ScalarTrace.four_witness
