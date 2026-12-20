import Mathlib
/-!
Calibrated comparisons. d = differences of negative log probabilities,
k = independently specified gaps, g > 0 = thermometer spacing.
Arithmetic implication only. The ordering is a physical hypothesis.
-/
namespace Thermometer
variable {d k β g N l u : ℝ}

/-- No inversion between a repeated gap and any integer thermometer step.
The repeated gap and reference are expressed as energy and surprisal pairs. -/
def NoSwap (d k β g N : ℝ) : Prop :=
  ∀ m : ℤ, (N*k - m*g) * (N*d - m*(β*g)) ≥ 0

theorem bracket (hn : 0 < N) (_hg : 0 < g) (hb : 0 < β)
    (lo : l*g < N*k) (hi : N*k < u*g)
    (wl : N*k - l*g ≤ g) (wu : u*g - N*k ≤ g)
    (a : (N*k - l*g) * (N*d - l*(β*g)) ≥ 0)
    (b : (N*k - u*g) * (N*d - u*(β*g)) ≥ 0) :
    |d - β*k| ≤ β*g/N := by
  have L : 0 ≤ N*d - l*(β*g) := nonneg_of_mul_nonneg_right a (sub_pos.mpr lo)
  have U : N*d - u*(β*g) ≤ 0 := by
    by_contra! z
    exact (not_lt_of_ge b) (mul_neg_of_neg_of_pos (sub_neg.mpr hi) z)
  rw [le_div_iff₀ hn, ← abs_of_pos hn, ← abs_mul]
  exact abs_le.mpr ⟨by nlinarith only [L, mul_le_mul_of_nonneg_left wl hb.le],
    by nlinarith only [U, mul_le_mul_of_nonneg_left wu hb.le]⟩

theorem gap_bound (hn : 0 < N) (hg : 0 < g) (hb : 0 < β)
    (pass : NoSwap d k β g N) :
    |d - β*k| ≤ β*g/N := by
  let x := N*k/g
  have lo : (↑(⌈x⌉ - 1 : ℤ) : ℝ) < x := by
    push_cast
    linarith [Int.ceil_lt_add_one x]
  have hi : x < (↑(⌊x⌋ + 1 : ℤ) : ℝ) := by
    push_cast
    exact Int.lt_floor_add_one x
  apply bracket hn hg hb ((lt_div_iff₀ hg).mp lo) ((div_lt_iff₀ hg).mp hi) _ _
    (pass (⌈x⌉ - 1)) (pass (⌊x⌋ + 1))
  · have v := (div_le_iff₀ hg).mp (show N*k/g ≤ (⌈x⌉ : ℝ) from Int.le_ceil x)
    push_cast
    linarith
  · have v := (le_div_iff₀ hg).mp (show (⌊x⌋ : ℝ) ≤ N*k/g from Int.floor_le x)
    push_cast
    linarith

theorem calibrated_iff (hg : 0 < g) (hb : 0 < β) :
    (∀ n : ℕ, 0 < n → NoSwap d k β g n) ↔ d = β*k := by
  constructor
  · intro h
    by_contra ne
    have hp : 0 < |d - β*k| := abs_pos.mpr (sub_ne_zero.mpr ne)
    obtain ⟨n, hn⟩ := exists_nat_gt (β*g/|d - β*k|)
    have pos : (0:ℝ) < n := (div_pos (mul_pos hb hg) hp).trans hn
    have le := gap_bound pos hg hb (h n (by exact_mod_cast pos))
    have bad := (le_div_iff₀ pos).mp le
    linarith [(div_lt_iff₀ hp).mp hn]
  · intro eq n _ m
    rw [eq]
    convert mul_nonneg hb.le (sq_nonneg ((n:ℝ)*k-m*g)) using 1
    ring

theorem clock_bound {ι : Type} [Fintype ι] (s e v : ι → ℝ) (o : ι)
    (hv : ∑ i, v i = 0) (hn : 0 < N) (hg : 0 < g) (hb : 0 < β)
    (pass : ∀ i, NoSwap (s i - s o) (e i - e o) β g N) :
    |(∑ i, v i * s i) - β * ∑ i, v i * e i| ≤ (∑ i, |v i|) * (β*g/N) := by
  have step : (∑ i, v i * s i) - β * ∑ i, v i * e i =
      ∑ i, v i * ((s i - s o) - β * (e i - e o)) := by
    simp_rw [mul_sub, Finset.sum_sub_distrib, mul_left_comm (v _) β,
      ← Finset.mul_sum, ← Finset.sum_mul, hv, zero_mul, mul_zero, sub_zero]
  rw [step, Finset.sum_mul]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum ?_)
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (gap_bound hn hg hb (pass i)) (abs_nonneg _)

#print axioms bracket
#print axioms gap_bound
#print axioms calibrated_iff
#print axioms clock_bound
end Thermometer

