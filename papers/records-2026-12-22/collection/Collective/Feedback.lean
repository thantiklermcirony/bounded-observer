import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Binomial feedback on a signed grid.

For k positive draws among n, the signed state y obeys n*y = 2*k - n.
The coefficient θ is HALF the log odds because a signed draw is ±1.
The state set in the cycle and balance criteria need only contain ±1.
The final weighted sums assume normalized mixing weights. The conditional
first and second moment formulas are inputs to the mixture calculation.
-/

namespace Feedback

open Finset

noncomputable def halfOdds (p : ℝ) : ℝ := Real.log (p / (1-p)) / 2

/-- Decompose an actual binomial log mass into a source term, a destination
term and the signed coupling. -/
theorem binomial_log {n k : ℕ} (hk : k ≤ n) {p y : ℝ} (hp : 0 < p) (hu : p < 1)
    (hy : (n : ℝ) * y = 2 * k - n) :
    Real.log ((n.choose k : ℝ) * p^k * (1-p)^(n-k)) =
      (n : ℝ) * (Real.log p + Real.log (1-p)) / 2 + Real.log (n.choose k : ℝ) +
        n * halfOdds p * y := by
  have hc : 0 < (n.choose k : ℝ) := by exact_mod_cast Nat.choose_pos hk
  have hm := sub_pos.mpr hu
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul hc.ne' (by positivity),
    Real.log_pow, Real.log_pow, Nat.cast_sub hk, halfOdds, Real.log_div hp.ne' hm.ne']
  rw [show (n : ℝ) * ((Real.log p - Real.log (1-p)) / 2) * y =
    (n : ℝ)*y * ((Real.log p - Real.log (1-p))/2) by ring, hy]
  ring

def logStep (N : ℝ) (θ r c : ℝ → ℝ) (x y : ℝ) : ℝ := r x + c y + N * θ x * y

def reversal (L : ℝ → ℝ → ℝ) (x y z : ℝ) : ℝ :=
  (L x y + L y z + L z x) - (L y x + L z y + L x z)

def balanced (L : ℝ → ℝ → ℝ) (S : Set ℝ) : Prop :=
  ∃ V : ℝ → ℝ, ∀ x ∈ S, ∀ y ∈ S, V x + L x y = V y + L y x

theorem triangle (N : ℝ) (θ r c : ℝ → ℝ) (x y z : ℝ) :
    reversal (logStep N θ r c) x y z =
      N * (θ x * (y-z) + θ y * (z-x) + θ z * (x-y)) := by
  unfold reversal logStep
  ring

theorem endpoint {N : ℝ} (hN : N ≠ 0) {θ r c : ℝ → ℝ} {x : ℝ}
    (h : reversal (logStep N θ r c) (-1) 1 x = 0) :
    θ x = (θ 1 - θ (-1)) / 2 * x + (θ 1 + θ (-1)) / 2 := by
  rw [triangle] at h
  have ht := (mul_eq_zero.mp h).resolve_left hN
  linarith only [ht]

theorem balance_cycles {L : ℝ → ℝ → ℝ} {S : Set ℝ} (h : balanced L S)
    (x : ℝ) (hx : x ∈ S) (y : ℝ) (hy : y ∈ S) (z : ℝ) (hz : z ∈ S) :
    reversal L x y z = 0 := by
  obtain ⟨V, hV⟩ := h
  unfold reversal
  linarith only [hV x hx y hy, hV y hy z hz, hV z hz x hx]

theorem affine_balance (N : ℝ) (θ r c : ℝ → ℝ) {S : Set ℝ}
    {a b : ℝ} (h : ∀ x ∈ S, θ x = a*x + b) :
    balanced (logStep N θ r c) S := by
  refine ⟨fun x => c x - r x + N*b*x, ?_⟩
  intro x hx y hy
  unfold logStep
  rw [h x hx, h y hy]
  ring

theorem cycles_iff_affine {N : ℝ} (hN : N ≠ 0) (θ r c : ℝ → ℝ)
    {S : Set ℝ} (hl : (-1 : ℝ) ∈ S) (hu : (1 : ℝ) ∈ S) :
    (∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, reversal (logStep N θ r c) x y z = 0) ↔
    ∃ a b : ℝ, ∀ x ∈ S, θ x = a*x + b := by
  constructor
  · intro h
    exact ⟨(θ 1 - θ (-1)) / 2, (θ 1 + θ (-1)) / 2,
      fun x hx => endpoint hN (h (-1) hl 1 hu x hx)⟩
  · rintro ⟨a, b, h⟩
    exact balance_cycles (affine_balance N θ r c h)

theorem balance_iff_affine {N : ℝ} (hN : N ≠ 0) (θ r c : ℝ → ℝ)
    {S : Set ℝ} (hl : (-1 : ℝ) ∈ S) (hu : (1 : ℝ) ∈ S) :
    balanced (logStep N θ r c) S ↔ ∃ a b : ℝ, ∀ x ∈ S, θ x = a*x + b := by
  constructor
  · exact fun h => (cycles_iff_affine hN θ r c hl hu).mp (balance_cycles h)
  · rintro ⟨a, b, h⟩
    exact affine_balance N θ r c h

theorem moment_identity (N μ q : ℝ) :
    1 - μ^2 + (N-1)*(q - μ^2) = 1 - q + N*(q - μ^2) := by ring

theorem strict_excess {N μ q : ℝ} (hn : 1 < N) (hv : 0 < q - μ^2) :
    1 - μ^2 < 1 - q + N*(q - μ^2) := by
  rw [← moment_identity]
  exact lt_add_of_pos_right _ (mul_pos (sub_pos.mpr hn) hv)

variable {ι : Type*} {s : Finset ι} {w m : ι → ℝ} {μ q : ℝ}

/-- Variance of a finite mixing distribution. -/
theorem weighted_variance (hw : ∑ i ∈ s, w i = 1)
    (hm : ∑ i ∈ s, w i * m i = μ) (hq : ∑ i ∈ s, w i * (m i)^2 = q) :
    (∑ i ∈ s, w i * (m i - μ)^2) = q - μ^2 := by
  calc
    _ = ∑ i ∈ s, (w i * (m i)^2 - w i * m i * (2*μ) + w i * μ^2) := by
      refine sum_congr rfl (fun i _ => ?_)
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul, hq, hm, hw]
      ring

theorem mixture (N : ℝ) (hw : ∑ i ∈ s, w i = 1)
    (hm : ∑ i ∈ s, w i * m i = μ) (hq : ∑ i ∈ s, w i * (m i)^2 = q) :
    (∑ i ∈ s, w i * (1 - (m i)^2 + N * (m i - μ)^2)) =
      1 - μ^2 + (N-1)*(q - μ^2) := by
  calc
    _ = ∑ i ∈ s, (w i - w i * (m i)^2 + N * (w i * (m i - μ)^2)) := by
      refine sum_congr rfl (fun i _ => ?_)
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, weighted_variance hw hm hq, hq, hw]
      exact (moment_identity N μ q).symm

/-- Two positive-weight states with distinct conditional means already
force strict excess over the single-mean value. -/
theorem mixture_strict {N : ℝ} (hn : 1 < N) (hw : ∑ i ∈ s, w i = 1)
    (hp : ∀ i ∈ s, 0 ≤ w i) (hm : ∑ i ∈ s, w i * m i = μ)
    {i j : ι} (hi : i ∈ s) (hj : j ∈ s) (wi : 0 < w i) (wj : 0 < w j)
    (hne : m i ≠ m j) :
    1 - μ^2 < ∑ k ∈ s, w k * (1 - (m k)^2 + N * (m k - μ)^2) := by
  let q := ∑ k ∈ s, w k * (m k)^2
  have hq : ∑ k ∈ s, w k * (m k)^2 = q := rfl
  rw [mixture N hw hm hq, moment_identity]
  apply strict_excess hn
  rw [← weighted_variance hw hm hq]
  refine sum_pos' (fun k hk => mul_nonneg (hp k hk) (sq_nonneg _)) ?_
  by_cases h : m i = μ
  · have hj' : m j ≠ μ := fun e => hne (h.trans e.symm)
    exact ⟨j, hj, mul_pos wj (sq_pos_of_ne_zero (sub_ne_zero.mpr hj'))⟩
  · exact ⟨i, hi, mul_pos wi (sq_pos_of_ne_zero (sub_ne_zero.mpr h))⟩

end Feedback

#print axioms Feedback.binomial_log
#print axioms Feedback.triangle
#print axioms Feedback.endpoint
#print axioms Feedback.balance_cycles
#print axioms Feedback.affine_balance
#print axioms Feedback.cycles_iff_affine
#print axioms Feedback.balance_iff_affine
#print axioms Feedback.moment_identity
#print axioms Feedback.strict_excess
#print axioms Feedback.weighted_variance
#print axioms Feedback.mixture
#print axioms Feedback.mixture_strict
