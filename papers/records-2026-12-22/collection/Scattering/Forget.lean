import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two independent retention choices, a shared fresh fair sign and a finite
distribution of old labels. The state is a mean product, not a single draw.
-/

namespace Forget
open Filter Topology
noncomputable section

/-- Four possible keep/replace decisions at fixed mask h. -/
def branches (r u v x y h : ℝ) : ℝ :=
  r * r * (u * v) + r * (1-r) * (u * (h*y)) +
  (1-r) * r * ((h*x) * v) + (1-r) * (1-r) * ((h*x) * (h*y))

def masked (r u v x y : ℝ) : ℝ :=
  (branches r u v x y 1 + branches r u v x y (-1)) / 2

theorem fair_mask (r u v x y : ℝ) :
    masked r u v x y = r ^ 2 * (u * v) + (1-r) ^ 2 * (x * y) := by
  unfold masked branches
  ring

/-- Old labels may be correlated. The averaging identity uses only total weight one. -/
theorem correlation {ι : Type*} [Fintype ι] (p u v : ι → ℝ)
    (hp : ∑ i, p i = 1) (r x y : ℝ) :
    ∑ i, p i * masked r (u i) (v i) x y =
      r ^ 2 * (∑ i, p i * (u i * v i)) + (1-r) ^ 2 * (x * y) := by
  calc
    _ = ∑ i, (r ^ 2 * (p i * (u i * v i)) + p i * ((1-r) ^ 2 * (x * y))) := by
      apply Finset.sum_congr rfl
      intro i _
      rw [fair_mask]
      ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hp, one_mul]

def gain (r C : ℝ) : ℝ := C / ((1-r) / (1+r))
def step (r g target : ℝ) : ℝ := r ^ 2 * g + (1-r ^ 2) * target
def run (r g : ℝ) (future : List ℝ) : ℝ := future.foldl (step r) g

theorem gain_step {r : ℝ} (h0 : 0 ≤ r) (h1 : r < 1) (C x y : ℝ) :
    gain r (r ^ 2 * C + (1-r) ^ 2 * (x * y)) = step r (gain r C) (x * y) := by
  have hm : 0 < 1-r := sub_pos.mpr h1
  have hp : 0 < 1+r := by linarith
  unfold gain step
  field_simp
  ring

/-- Combining the finite expectation and rescaling gives the actual gain update. -/
theorem finite_update {ι : Type*} [Fintype ι] (p u v : ι → ℝ)
    (hp : ∑ i, p i = 1) {r : ℝ} (h0 : 0 ≤ r) (h1 : r < 1) (x y : ℝ) :
    gain r (∑ i, p i * masked r (u i) (v i) x y) =
      step r (gain r (∑ i, p i * (u i * v i))) (x * y) := by
  rw [correlation p u v hp, gain_step h0 h1]

/-- A fair independent extra flip on the second fresh bit makes the two
masks independent. The update then forgets without writing any association. -/
theorem independent_masks (r u v x y : ℝ) :
    (masked r u v x y + masked r u v x (-y)) / 2 = r ^ 2 * (u * v) := by
  rw [fair_mask, fair_mask]
  ring

/-- The normalized interval is invariant for admissible initial gain and inputs. -/
theorem invariant {r g : ℝ} (h0 : 0 ≤ r) (h1 : r < 1) (hg : |g| ≤ 1)
    (future : List ℝ) (hf : ∀ z ∈ future, |z| ≤ 1) : |run r g future| ≤ 1 := by
  induction future generalizing g with
  | nil => exact hg
  | cons z zs ih =>
    change |run r (step r g z) zs| ≤ 1
    apply ih _ (fun u hu => hf u (List.mem_cons_of_mem _ hu))
    have hr : 0 ≤ 1 - r ^ 2 := sub_nonneg.mpr (pow_lt_one₀ h0 h1 (by decide : 2 ≠ 0)).le
    unfold step
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg r), abs_of_nonneg hr]
    have hz := hf z (List.mem_cons_self ..)
    linarith only [mul_le_mul_of_nonneg_left hg (sq_nonneg r), mul_le_mul_of_nonneg_left hz hr]

/-- The remaining effect of any two pasts after the same list of future targets. -/
theorem contraction (r g k : ℝ) (future : List ℝ) :
    run r g future - run r k future = (r ^ 2) ^ future.length * (g - k) := by
  induction future generalizing g k with
  | nil => simp [run]
  | cons z zs ih =>
    change run r (step r g z) zs - run r (step r k z) zs = _
    rw [ih, List.length_cons, pow_succ]
    unfold step
    ring

theorem constant_target (r g z : ℝ) (n : ℕ) :
    run r g (List.replicate n z) = z + (r ^ 2) ^ n * (g - z) := by
  have fixed : run r z (List.replicate n z) = z := by
    induction n with
    | zero => rfl
    | succ m ih =>
      rw [List.replicate_succ]
      change run r (step r z z) (List.replicate m z) = z
      rw [show step r z z = z by unfold step; ring, ih]
  have h := contraction r g z (List.replicate n z)
  rw [fixed, List.length_replicate] at h
  linarith only [h]

theorem convergence {r : ℝ} (h0 : 0 ≤ r) (h1 : r < 1) (g z : ℝ) :
    Tendsto (fun n => run r g (List.replicate n z)) atTop (𝓝 z) := by
  have hp := tendsto_pow_atTop_nhds_zero_of_lt_one (sq_nonneg r)
    (pow_lt_one₀ h0 h1 (by decide : 2 ≠ 0))
  simp only [constant_target]
  simpa only [zero_mul, add_zero] using (hp.mul_const (g - z)).const_add z

/-- Starting from +1, a persistent change to −1 reverses the gain exactly
when the old weight has fallen below one half. -/
theorem reversal (r : ℝ) (n : ℕ) :
    run r 1 (List.replicate n (-1)) = 2 * (r ^ 2) ^ n - 1 ∧
    (run r 1 (List.replicate n (-1)) < 0 ↔ (r ^ 2) ^ n < 1 / 2) := by
  rw [constant_target]
  constructor
  · ring
  · constructor <;> intro h <;> linarith only [h]

/-- Swapping a pair exposes the extra weight of the more recent target. -/
theorem order_effect (r g x y : ℝ) :
    run r g [x, y] - run r g [y, x] = (1-r ^ 2) ^ 2 * (y - x) := by
  simp only [run, List.foldl_cons, List.foldl_nil, step]
  ring

end
end Forget

#print axioms Forget.fair_mask
#print axioms Forget.correlation
#print axioms Forget.gain_step
#print axioms Forget.finite_update
#print axioms Forget.independent_masks
#print axioms Forget.invariant
#print axioms Forget.contraction
#print axioms Forget.constant_target
#print axioms Forget.convergence
#print axioms Forget.reversal
#print axioms Forget.order_effect
