import Mathlib

/-!
A repeated word read by a finite quantum instrument. Within one output
sector there are m input columns. A successor b labels a block of output
rows. Blocks may be padded by zero rows. Columns have total squared norm
one. Their orthogonality is not needed. A fresh vector x is allowed on
each visit. All products refer to conditional probabilities along a
specified successful history. No independence between laps is assumed.
-/

namespace Cycle364
open Finset

/-- Equal-weight AM-GM with a total budget, for any positive number of visits. -/
theorem budget {n : ℕ} (hn : 0 < n) (p : Fin n → ℝ) (a : ℝ)
    (hp : ∀ i, 0 ≤ p i) (ha : ∑ i, p i ≤ a) :
    ∏ i, p i ≤ (a / n) ^ n := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have hg := Real.geom_mean_le_arith_mean (univ : Finset (Fin n))
    (fun _ => (1 : ℝ)) p (fun _ _ => zero_le_one) (by simpa using hn') (fun i _ => hp i)
  have h : (∏ i, p i) ^ ((n : ℝ)⁻¹) ≤ (∑ i, p i) / n := by simpa using hg
  have h0 : 0 ≤ ∏ i, p i := prod_nonneg (fun i _ => hp i)
  have h1 := pow_le_pow_left₀ (Real.rpow_nonneg h0 _)
    (h.trans (div_le_div_of_nonneg_right ha hn'.le)) n
  rwa [Real.rpow_inv_natCast_pow h0 hn.ne'] at h1

section Instrument

variable {B R : Type*} [Fintype B] [Fintype R] {m n : ℕ}

noncomputable def capacity (U : B → R → Fin m → ℂ) (b : B) : ℝ :=
  ∑ r, ∑ j, ‖U b r j‖ ^ 2

noncomputable def probability (U : B → R → Fin m → ℂ) (x : Fin m → ℂ) (b : B) : ℝ :=
  ∑ r, ‖∑ j, U b r j * x j‖ ^ 2

theorem capacity_sum (U : B → R → Fin m → ℂ)
    (hU : ∀ j, ∑ b, ∑ r, ‖U b r j‖ ^ 2 = (1 : ℝ)) :
    ∑ b, capacity U b = (m : ℝ) := by
  unfold capacity
  simp_rw [show ∀ b, (∑ r, ∑ j, ‖U b r j‖ ^ 2) = ∑ j, ∑ r, ‖U b r j‖ ^ 2 from
    fun _ => sum_comm]
  rw [sum_comm]
  simp [hU]

omit [Fintype B] in
theorem probability_le_capacity (U : B → R → Fin m → ℂ)
    (x : Fin m → ℂ) (b : B) (hx : ∑ j, ‖x j‖ ^ 2 = (1 : ℝ)) :
    probability U x b ≤ capacity U b := by
  apply sum_le_sum
  intro r _
  calc
    _ ≤ (∑ j, ‖U b r j * x j‖) ^ 2 := by
      exact pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) _
    _ = (∑ j, ‖U b r j‖ * ‖x j‖) ^ 2 := by simp only [norm_mul]
    _ ≤ (∑ j, ‖U b r j‖ ^ 2) * ∑ j, ‖x j‖ ^ 2 :=
      sum_mul_sq_le_sq_mul_sq _ _ _
    _ = _ := by rw [hx, mul_one]

/-- Distinct required successors spend the same m-column budget just once. -/
theorem distinct_budget (U : B → R → Fin m → ℂ)
    (hU : ∀ j, ∑ b, ∑ r, ‖U b r j‖ ^ 2 = (1 : ℝ))
    (f : Fin n → B) (hf : Function.Injective f) :
    ∑ i, capacity U (f i) ≤ (m : ℝ) := by
  classical
  rw [← capacity_sum U hU, ← sum_image hf.injOn]
  apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
  intro b _ _
  exact sum_nonneg (fun r _ => sum_nonneg (fun j _ => sq_nonneg _))

theorem instrument_lap (hn : 0 < n) (U : B → R → Fin m → ℂ)
    (hU : ∀ j, ∑ b, ∑ r, ‖U b r j‖ ^ 2 = (1 : ℝ))
    (f : Fin n → B) (hf : Function.Injective f) (x : Fin n → Fin m → ℂ)
    (hx : ∀ i, ∑ j, ‖x i j‖ ^ 2 = (1 : ℝ)) :
    ∏ i, probability U (x i) (f i) ≤ ((m : ℝ) / n) ^ n := by
  apply budget hn
  · intro i
    exact sum_nonneg (fun r _ => sq_nonneg _)
  · exact (sum_le_sum (fun i _ => probability_le_capacity U (x i) (f i) (hx i))).trans
      (distinct_budget U hU f hf)

end Instrument

theorem two (p : Fin 2 → ℝ) (hp : ∀ i, 0 ≤ p i) (h : ∑ i, p i ≤ 1) :
    ∏ i, p i ≤ 1 / 4 := by
  calc
    _ ≤ _ := budget (by decide) p 1 hp h
    _ = _ := by norm_num

theorem three (p : Fin 3 → ℝ) (hp : ∀ i, 0 ≤ p i) (h : ∑ i, p i ≤ 2) :
    ∏ i, p i ≤ 8 / 27 := by
  calc
    _ ≤ _ := budget (by decide) p 2 hp h
    _ = _ := by norm_num

/-- Prefix survival mass may include the probability of a training branch. -/
theorem iterate (S : ℕ → ℝ) (q : ℝ) (hq : 0 ≤ q) (K : ℕ)
    (step : ∀ k < K, S (k+1) ≤ S k * q) :
    S K ≤ S 0 * q ^ K := by
  induction K with
  | zero => simp
  | succ k ih =>
    calc
      S (k+1) ≤ S k * q := step k (Nat.lt_succ_self k)
      _ ≤ S 0 * q ^ k * q := mul_le_mul_of_nonneg_right
        (ih fun j hj => step j (Nat.lt_succ_of_lt hj)) hq
      _ = _ := by rw [pow_succ, mul_assoc]

theorem twelve_two (S : ℕ → ℝ) (h0 : S 0 ≤ 1)
    (step : ∀ k < 12, S (k+1) ≤ S k * (1/4)) :
    S 12 < 60 / 1000000000 := by
  calc
    _ ≤ _ := iterate S _ (by norm_num) 12 step
    _ ≤ 1 * (1/4 : ℝ) ^ 12 := mul_le_mul_of_nonneg_right h0 (by norm_num)
    _ < _ := by norm_num

theorem twelve (S : ℕ → ℝ) (h0 : S 0 ≤ 1)
    (step : ∀ k < 12, S (k+1) ≤ S k * (8/27)) :
    S 12 < 458 / 1000000000 := by
  calc
    _ ≤ _ := iterate S _ (by norm_num) 12 step
    _ ≤ 1 * (8/27 : ℝ) ^ 12 := mul_le_mul_of_nonneg_right h0 (by norm_num)
    _ < _ := by norm_num

section Campaign

variable {B R T : Type*} [Fintype B] [Fintype R] [Fintype T] {m n : ℕ}

omit [Fintype B] in
/-- The reported probability may arise from any mixture of unit vectors. -/
theorem mixed_capacity (U : B → R → Fin m → ℂ) (b : B)
    (p : ℝ) (w : T → ℝ) (x : T → Fin m → ℂ)
    (hw : ∀ t, 0 ≤ w t) (hs : ∑ t, w t = 1)
    (hx : ∀ t, ∑ j, ‖x t j‖ ^ 2 = (1 : ℝ))
    (hp : p = ∑ t, w t * probability U (x t) b) :
    0 ≤ p ∧ p ≤ capacity U b := by
  rw [hp]
  constructor
  · exact sum_nonneg (fun t _ => mul_nonneg (hw t) (sum_nonneg (fun _ _ => sq_nonneg _)))
  · calc
      _ ≤ ∑ t, w t * capacity U b := sum_le_sum (fun t _ =>
        mul_le_mul_of_nonneg_left (probability_le_capacity U (x t) b (hx t)) (hw t))
      _ = _ := by rw [← sum_mul, hs, one_mul]

/-- A fixed successor map and instrument, with arbitrary conditional mixtures.
S k is the mass still matching the target after k laps. The step hypothesis
keeps only the n selected transitions in the chain rule. -/
theorem campaign (hn : 0 < n) (U : B → R → Fin m → ℂ)
    (hU : ∀ j, ∑ b, ∑ r, ‖U b r j‖ ^ 2 = (1 : ℝ))
    (f : Fin n → B) (hf : Function.Injective f)
    (p : ℕ → Fin n → ℝ) (S : ℕ → ℝ) (K : ℕ)
    (hS : ∀ k < K, 0 ≤ S k)
    (step : ∀ k < K, S (k+1) ≤ S k * ∏ i, p k i)
    (mix : ∀ k < K, ∀ i, ∃ (w : T → ℝ) (x : T → Fin m → ℂ),
      (∀ t, 0 ≤ w t) ∧ (∑ t, w t = 1) ∧ (∀ t, ∑ j, ‖x t j‖ ^ 2 = (1 : ℝ)) ∧
      p k i = ∑ t, w t * probability U (x t) (f i)) :
    S K ≤ S 0 * (((m : ℝ) / n) ^ n) ^ K := by
  apply iterate S _ (by positivity)
  intro k hk
  have h (i : Fin n) : 0 ≤ p k i ∧ p k i ≤ capacity U (f i) := by
    obtain ⟨w, x, hw, hs, hx, hp⟩ := mix k hk i
    exact mixed_capacity U (f i) (p k i) w x hw hs hx hp
  refine (step k hk).trans (mul_le_mul_of_nonneg_left ?_ (hS k hk))
  exact budget hn (p k) m (fun i => (h i).1)
    ((sum_le_sum (fun i _ => (h i).2)).trans (distinct_budget U hU f hf))

/-- Additive excess over the respective capacities is charged once per lap.
The error allowance can vary by visit and only the total e matters. -/
theorem perturbed (hn : 0 < n) (U : B → R → Fin m → ℂ)
    (hU : ∀ j, ∑ b, ∑ r, ‖U b r j‖ ^ 2 = (1 : ℝ))
    (f : Fin n → B) (hf : Function.Injective f)
    (p δ : Fin n → ℝ) (e : ℝ) (hp : ∀ i, 0 ≤ p i)
    (hδ : ∀ i, p i ≤ capacity U (f i) + δ i)
    (he : ∑ i, δ i ≤ e) :
    ∏ i, p i ≤ (((m : ℝ) + e) / n) ^ n := by
  apply budget hn _ _ hp
  calc
    _ ≤ ∑ i, (capacity U (f i) + δ i) := sum_le_sum (fun i _ => hδ i)
    _ ≤ _ := by rw [sum_add_distrib]; exact add_le_add (distinct_budget U hU f hf) he

end Campaign

/-- If one to three visits are required, any positive shortfall
in the available dimension gives the common one-lap bound. -/
theorem shortfall (m n : ℕ) (hn : n = 1 ∨ n = 2 ∨ n = 3) (hm : m < n) :
    ((m : ℝ) / n) ^ n ≤ 8/27 := by
  rcases hn with rfl | rfl | rfl <;> interval_cases m <;> norm_num

/-- A target may depend on training. Bound each branch relative to its
own initial mass, then sum. There is no factor for the number of targets. -/
theorem trained_twelve {A : Type*} [Fintype A] (S : A → ℕ → ℝ)
    (h0 : ∑ a, S a 0 ≤ 1)
    (step : ∀ a, ∀ k < 12, S a (k+1) ≤ S a k * (8/27)) :
    ∑ a, S a 12 < 458 / 1000000000 := by
  calc
    _ ≤ ∑ a, S a 0 * (8/27 : ℝ) ^ 12 :=
      sum_le_sum (fun a _ => iterate (S a) _ (by norm_num) 12 (step a))
    _ ≤ 1 * (8/27 : ℝ) ^ 12 := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right h0 (by norm_num)
    _ < _ := by norm_num

#print axioms budget
#print axioms capacity_sum
#print axioms probability_le_capacity
#print axioms distinct_budget
#print axioms instrument_lap
#print axioms two
#print axioms three
#print axioms iterate
#print axioms twelve_two
#print axioms twelve
#print axioms mixed_capacity
#print axioms campaign
#print axioms perturbed
#print axioms shortfall
#print axioms trained_twelve

end Cycle364
