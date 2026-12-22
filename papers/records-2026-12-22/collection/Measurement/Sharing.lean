import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two identical finite references. If F is the log partition weight,
adj F i is the log odds of (i, i+2) against (i+1, i+1).
One specified ordering is counted. No temperature limit is needed.
The statements concern exact probabilities on a connected grid.
-/

namespace Sharing
open Finset
noncomputable section

def adj (F : ℕ → ℝ) (i : ℕ) : ℝ := F i + F (i+2) - 2 * F (i+1)

def origin (F : ℕ → ℝ) : ℝ := 2 * (F 1 - F 0)

def logs (W : ℕ → ℝ) (i : ℕ) : ℝ := Real.log (W i)

variable {F G : ℕ → ℝ} {N : ℕ}

/-- The one-ordering odds give the second difference of log weights. -/
theorem log_odds {a b c : ℝ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    Real.log (a*c/b^2) = Real.log a + Real.log c - 2 * Real.log b := by
  rw [Real.log_div (mul_pos ha hc).ne' (pow_pos hb 2).ne',
    Real.log_mul ha.ne' hc.ne', Real.log_pow]
  norm_num

/-- At the origin the two outer sectors have equal weight by reflection. -/
theorem origin_odds {W : ℕ → ℝ} {neg : ℝ} (h : neg = W 1)
    (hw : 0 < W 1) (hz : 0 < W 0) :
    Real.log (neg * W 1 / W 0 ^ 2) = origin (logs W) := by
  rw [h, log_odds hw hz hw]
  unfold origin logs
  ring

/-- Consecutive observations telescope to the difference of the local slopes. -/
theorem slopes (F : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, adj F i = F (n+1) - F n - (F 1 - F 0) := by
  rw [← sum_range_sub (fun i => F (i+1) - F i) n]
  apply sum_congr rfl
  intro i _
  unfold adj
  ring

/-- A direct reconstruction, with an extra zero coefficient at the end. -/
theorem reconstruct (F : ℕ → ℝ) (n : ℕ) :
    F n - F 0 = n * (origin F / 2) +
      ∑ i ∈ range n, ((n : ℝ) - i - 1) * adj F i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    have h : (∑ i ∈ range n, ((n : ℝ) + 1 - i - 1) * adj F i) =
        (∑ i ∈ range n, ((n : ℝ) - i - 1) * adj F i) + ∑ i ∈ range n, adj F i := by
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      ring
    rw [h, slopes]
    unfold origin at *
    linarith only [ih]

/-- Through N, the interior log odds fix every log weight up to an affine term. -/
theorem affine (h : ∀ i, i + 2 ≤ N → adj F i = adj G i) (n : ℕ) (hn : n ≤ N) :
    F n - G n = (F 0 - G 0) + n * ((origin F - origin G) / 2) := by
  have hs : (∑ i ∈ range n, ((n : ℝ) - i - 1) * adj F i) =
      ∑ i ∈ range n, ((n : ℝ) - i - 1) * adj G i := by
    apply sum_congr rfl
    intro i hi
    have hil := mem_range.mp hi
    by_cases e : i + 1 = n
    · rw [← e, Nat.cast_add, Nat.cast_one]
      ring
    · rw [h i (by omega)]
  linarith only [hs, reconstruct F n, reconstruct G n]

/-- Every affine change is invisible, including a common chemical potential. -/
theorem invariant {a b : ℝ} (h : ∀ n ≤ N, F n - G n = a + n * b)
    (i : ℕ) (hi : i + 2 ≤ N) : adj F i = adj G i := by
  have h0 := h i (by omega)
  have h1 := h (i+1) (by omega)
  have h2 := h (i+2) hi
  rw [Nat.cast_add, Nat.cast_one] at h1
  rw [Nat.cast_add, Nat.cast_ofNat] at h2
  unfold adj
  linarith only [h0, h1, h2]

/-- The same complete ambiguity holds for an unbounded sequence of charges. -/
theorem all_charges :
    (∀ i, adj F i = adj G i) ↔ (∃ a b : ℝ, ∀ n : ℕ, F n - G n = a + n * b) := by
  constructor
  · intro h
    refine ⟨F 0 - G 0, (origin F - origin G) / 2, ?_⟩
    intro n
    exact affine (N := n) (fun i _ => h i) n le_rfl
  · rintro ⟨a, b, h⟩ i
    exact invariant (N := i+2) (a := a) (b := b) (fun n _ => h n) i le_rfl

/-- Adding the measured origin odds for reflected sectors removes the slope.
The surviving log offset cancels from every relative weight. -/
theorem relative {V W : ℕ → ℝ}
    (v : ∀ i ≤ N, 0 < V i) (w : ∀ i ≤ N, 0 < W i)
    (h0 : origin (logs V) = origin (logs W))
    (h : ∀ i, i + 2 ≤ N → adj (logs V) i = adj (logs W) i)
    (n : ℕ) (hn : n ≤ N) : V n / V 0 = W n / W 0 := by
  have hv := v 0 (Nat.zero_le _)
  have hw := w 0 (Nat.zero_le _)
  have e := affine h n hn
  rw [h0, sub_self, zero_div, mul_zero, add_zero] at e
  unfold logs at e
  have t : Real.log (V n / V 0) = Real.log (W n / W 0) := by
    rw [Real.log_div (v n hn).ne' hv.ne', Real.log_div (w n hn).ne' hw.ne']
    linarith only [e]
  have he := congrArg Real.exp t
  rw [Real.exp_log (div_pos (v n hn) hv), Real.exp_log (div_pos (w n hn) hw)] at he
  exact he

end
end Sharing

#print axioms Sharing.log_odds
#print axioms Sharing.origin_odds
#print axioms Sharing.slopes
#print axioms Sharing.reconstruct
#print axioms Sharing.affine
#print axioms Sharing.invariant
#print axioms Sharing.all_charges
#print axioms Sharing.relative
