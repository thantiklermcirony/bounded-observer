import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Normed.Module.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Growth211
noncomputable section
open Real Filter Topology Finset

-- A real normed space allows both real and complex coefficients.
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {S : Finset ℤ} {k : ℤ → ℤ} {c : ℤ → E} {a : ℝ}

def orbit (S : Finset ℤ) (k : ℤ → ℤ) (c : ℤ → E) (a s : ℝ) : E :=
  ∑ j ∈ S, exp ((k j : ℝ)*a*s) • c j

theorem exponential_decay {r : ℝ} (hr : r < 0) :
    Tendsto (fun s : ℝ => exp (r*s)) atTop (𝓝 0) :=
  Real.tendsto_exp_atBot.comp (tendsto_id.const_mul_atTop_of_neg hr)

-- Multiplying by the inverse of the largest nonzero exponential extracts
-- its coefficient in the limit. Zero coefficients above it are harmless.
theorem leading_coefficient (ha : 0 < a) (hk : Function.Injective k)
    {m : ℤ} (hm : m ∈ S) (top : ∀ j ∈ S, c j ≠ 0 → k j ≤ k m) :
    Tendsto (fun s => exp (-(k m : ℝ)*a*s) • orbit S k c a s) atTop (𝓝 (c m)) := by
  let f (j : ℤ) (s : ℝ) := exp ((((k j : ℝ) - (k m : ℝ))*a)*s) • c j
  have term (j : ℤ) (hj : j ∈ S) :
      Tendsto (f j) atTop (𝓝 (if j = m then c j else 0)) := by
    by_cases eq : j = m
    · subst j
      simp [f]
    rw [ite_eq_right eq]
    by_cases zero : c j = 0
    · simp [f, zero]
    have lt : k j < k m := lt_of_le_of_ne (top j hj zero) (hk.ne eq)
    have hlt : (k j : ℝ) < k m := by exact_mod_cast lt
    have neg := mul_neg_of_neg_of_pos (sub_neg.mpr hlt) ha
    simpa only [f, zero_smul] using (exponential_decay neg).smul_const (c j)
  have h := tendsto_finsetSum (a := fun j => if j = m then c j else 0) S term
  rw [sum_ite_eq', ite_eq_left hm] at h
  apply h.congr'
  filter_upwards with s
  rw [orbit, Finset.smul_sum]
  apply sum_congr rfl
  intro j _
  unfold f
  rw [smul_smul, ← Real.exp_add]
  congr 2
  ring

-- For a positive integer mode the extra normalization at infinity stays
-- bounded, even when the mode equals one.
theorem suppress_larger {f : ℝ → E} (ha : 0 < a)
    (small : Tendsto (fun s => exp (-a*s) • f s) atTop (𝓝 0))
    {d : ℤ} (hd : 0 < d) :
    Tendsto (fun s => exp (-(d : ℝ)*a*s) • f s) atTop (𝓝 0) := by
  have hd' : (1 : ℝ) ≤ d := by exact_mod_cast (show (1 : ℤ) ≤ d from hd)
  apply squeeze_zero_norm' _ (tendsto_zero_iff_norm_tendsto_zero.mp small)
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with s hs
  rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
    abs_of_pos (exp_pos _), abs_of_pos (exp_pos _)]
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  apply Real.exp_le_exp.mpr
  apply mul_le_mul_of_nonneg_right _ hs
  nlinarith

theorem positive_modes_vanish (ha : 0 < a) (hk : Function.Injective k)
    (small : Tendsto (fun s => exp (-a*s) • orbit S k c a s) atTop (𝓝 0))
    (j : ℤ) (hj : j ∈ S) (hp : 0 < k j) : c j = 0 := by
  classical
  by_contra hn
  let T := S.filter (fun i => c i ≠ 0)
  have hmem : j ∈ T := mem_filter.mpr ⟨hj, hn⟩
  obtain ⟨m, hm, hmax⟩ := T.exists_max_image k ⟨j, hmem⟩
  obtain ⟨hmS, hmc⟩ := mem_filter.mp hm
  have top (i : ℤ) (hi : i ∈ S) (hne : c i ≠ 0) : k i ≤ k m :=
    hmax i (mem_filter.mpr ⟨hi, hne⟩)
  have hpos := hp.trans_le (hmax j hmem)
  exact hmc (tendsto_nhds_unique (leading_coefficient ha hk hmS top)
    (suppress_larger ha small hpos))

theorem reverse_orbit (S : Finset ℤ) (k : ℤ → ℤ) (c : ℤ → E) (a s : ℝ) :
    orbit S (fun j => -k j) c a s = orbit S k c a (-s) := by
  unfold orbit
  apply sum_congr rfl
  intro i _
  rw [Int.cast_neg]
  congr 2
  ring

theorem constant_of_two_ends (ha : 0 < a) (hk : Function.Injective k)
    (right : Tendsto (fun s => exp (-a*s) • orbit S k c a s) atTop (𝓝 0))
    (left : Tendsto (fun s => exp (a*s) • orbit S k c a s) atBot (𝓝 0)) (s : ℝ) :
    orbit S k c a s = orbit S k c a 0 := by
  have rev : Tendsto (fun s => exp (-a*s) • orbit S (fun j => -k j) c a s)
      atTop (𝓝 0) := by
    apply (left.comp tendsto_neg_atTop_atBot).congr'
    filter_upwards with t
    simp only [Function.comp_apply, reverse_orbit, mul_neg, neg_mul]
  have inj : Function.Injective (fun j => -k j) := fun _ _ h => hk (neg_injective h)
  unfold orbit
  apply sum_congr rfl
  intro j hj
  rcases lt_trichotomy (k j) 0 with h | h | h
  · have hz := positive_modes_vanish ha inj rev j hj (neg_pos.mpr h)
    simp [hz]
  · simp [h]
  · have hz := positive_modes_vanish ha hk right j hj h
    simp [hz]

-- The displayed real Laurent sum of §4. The little-oh assumptions are
-- on the two ends separately. No positivity of individual coefficients enters.
theorem even_growth {f : ℝ → ℝ} {c : ℤ → ℝ}
    (rep : ∀ s, f s = ∑ j ∈ S, c j * exp (2 * (j : ℝ) * s))
    (right : Tendsto (fun s => f s / exp (2 * |s|)) atTop (𝓝 0))
    (left : Tendsto (fun s => f s / exp (2 * |s|)) atBot (𝓝 0)) (s : ℝ) :
    f s = f 0 := by
  have he (t : ℝ) : f t = orbit S id c 2 t := by
    rw [rep t, orbit]
    apply sum_congr rfl
    intro i _
    simp only [id_eq, smul_eq_mul]
    rw [mul_comm (c i), mul_comm (2 : ℝ)]
  rw [he s, he 0]
  apply constant_of_two_ends (by norm_num) Function.injective_id
  · apply right.congr'
    filter_upwards [eventually_ge_atTop (0 : ℝ)] with t ht
    rw [he t, abs_of_nonneg ht, neg_mul, exp_neg, smul_eq_mul, div_eq_mul_inv, mul_comm]
  · apply left.congr'
    filter_upwards [eventually_le_atBot (0 : ℝ)] with t ht
    rw [he t, abs_of_nonpos ht, mul_neg, exp_neg, smul_eq_mul, div_eq_mul_inv,
      inv_inv, mul_comm]

-- The same argument covers the bounded transverse polynomials of §5,
-- with arbitrary integer modes and real or complex coefficients.
theorem bounded_orbit (ha : 0 < a) (hk : Function.Injective k) {B : ℝ}
    (bound : ∀ s, ‖orbit S k c a s‖ ≤ B) (s : ℝ) :
    orbit S k c a s = orbit S k c a 0 := by
  have hd := (exponential_decay (neg_lt_zero.mpr ha)).mul_const B
  rw [zero_mul] at hd
  apply constant_of_two_ends ha hk
  · apply squeeze_zero_norm _ hd
    intro t
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (exp_pos _)]
    exact mul_le_mul_of_nonneg_left (bound t) (exp_pos _).le
  · apply squeeze_zero_norm _ (hd.comp tendsto_neg_atBot_atTop)
    intro t
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (exp_pos _)]
    simp only [Function.comp_apply, neg_mul_neg]
    exact mul_le_mul_of_nonneg_left (bound t) (exp_pos _).le

end
end Growth211

#print axioms Growth211.exponential_decay
#print axioms Growth211.leading_coefficient
#print axioms Growth211.suppress_larger
#print axioms Growth211.positive_modes_vanish
#print axioms Growth211.reverse_orbit
#print axioms Growth211.constant_of_two_ends
#print axioms Growth211.even_growth
#print axioms Growth211.bounded_orbit
