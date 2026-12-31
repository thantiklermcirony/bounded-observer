import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Source452

open Finset

-- Loss of the top layer along one history.
theorem layerProduct (x : ℕ → ℝ) (p : ∀ i, 0 ≤ x i) (q : ∀ i, x i ≤ 1) (n : ℕ) :
    1 - ∑ i ∈ range n, x i ≤ ∏ i ∈ range n, (1 - x i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, prod_range_succ]
    have h := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr (q n))
    have s : 0 ≤ ∑ i ∈ range n, x i := sum_nonneg (fun i _ => p i)
    nlinarith [mul_nonneg s (p n)]

-- rank directions, each of eigenvalue at most cap, cannot hide more than rank*cap
theorem rankLoss (mass miss cap : ℝ) (rank : ℕ) (dir : ℕ → ℝ)
    (small : ∀ j ∈ range rank, dir j ≤ cap)
    (split : mass = miss + ∑ j ∈ range rank, dir j) :
    mass - rank*cap ≤ miss := by
  have h := sum_le_sum small
  rw [sum_const, card_range, nsmul_eq_mul] at h
  linarith

-- Combine the support tests on mutually orthogonal layers.
theorem finiteWitness (n r : ℕ) (prob loss cap kept miss : ℕ → ℝ)
    (dir : ℕ → ℕ → ℝ) (eps : ℝ)
    (survive : ∀ i ∈ range n, prob i - loss i ≤ kept i)
    (small : ∀ i ∈ range n, ∀ j ∈ range r, dir i j ≤ cap i)
    (split : ∀ i ∈ range n, kept i = miss i + ∑ j ∈ range r, dir i j)
    (test : ∑ i ∈ range n, miss i ≤ eps) :
    (∑ i ∈ range n, prob i) - (∑ i ∈ range n, loss i) -
      r * (∑ i ∈ range n, cap i) ≤ eps := by
  rw [← sum_sub_distrib, mul_sum, ← sum_sub_distrib]
  refine le_trans (sum_le_sum ?_) test
  intro i hi
  exact (sub_le_sub (survive i hi) (le_refl _)).trans
    (rankLoss _ _ _ r (dir i) (small i hi) (split i hi))

-- Transport the accumulated change of a time-dependent sign across two ordered products.
theorem replaceFactors {X : Type*} [NormedAddCommGroup X] (A B : ℕ → X → X)
    (δ : ℕ → ℝ) (u v : ℕ → X) (start : u 0 = v 0)
    (left : ∀ i, u (i+1) = A i (u i)) (right : ∀ i, v (i+1) = B i (v i))
    (contract : ∀ i x y, ‖A i x - A i y‖ ≤ ‖x-y‖)
    (localCost : ∀ i, ‖A i (v i) - B i (v i)‖ ≤ δ i)
    (n : ℕ) : ‖u n - v n‖ ≤ ∑ i ∈ range n, δ i := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [left, right, sum_range_succ]
    exact (norm_sub_le_norm_sub_add_norm_sub _ (A n (v n)) _).trans
      (add_le_add ((contract n _ _).trans ih) (localCost n))

-- Tests spaced by one step with conditional firing probability at most p.
theorem firstAlarm (survive : ℕ → ℝ) (p : ℝ) (init : survive 0 = 1)
    (step : ∀ i, survive i - survive (i+1) ≤ p) (n : ℕ) :
    1 - survive n ≤ n*p := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    rw [Nat.cast_succ, add_mul, one_mul]
    linarith [step n]

theorem zeno (survive : ℕ → ℝ) (g t : ℝ) (n : ℕ) (hn : 0 < (n : ℝ))
    (init : survive 0 = 1)
    (step : ∀ i, survive i - survive (i+1) ≤ (g*t/n)^2) :
    1 - survive n ≤ (g*t)^2/n := by
  apply (firstAlarm survive _ init step n).trans
  apply le_of_eq
  field_simp

theorem requiredTail (h u eta : ℝ) (hu : u < 1)
    (mean : eta ≤ h + (1-h)*u) : (eta-u)/(1-u) ≤ h := by
  apply (div_le_iff₀ (sub_pos.mpr hu)).mpr
  nlinarith

-- A linear bandwidth requirement given an energy gap, conservation,
-- and a test accuracy strictly below the target departure probability.
theorem bandwidth (a K d eps p : ℝ) (ha : 0 < a) (hk : 0 ≤ K) (hd : 0 < d)
    (test : d^2 + eps ≤ p) (leak : p ≤ (2*K/a)^2 + eps) :
    a*d ≤ 2*K := by
  have hr : 0 ≤ 2*K/a := by positivity
  have h : d ≤ 2*K/a := by
    by_contra! bad
    have h₁ := mul_pos (sub_pos.mpr bad) (add_pos_of_pos_of_nonneg hd hr)
    nlinarith
  rw [mul_comm]
  exact (le_div_iff₀ ha).mp h

-- Iterating an integrated single-pair mismatch without charging n! labels.
theorem boundaryCost (a b : ℝ) (ha : 0 ≤ a) (d : ℕ → ℝ) (init : d 0 = 0)
    (step : ∀ i, d (i+1) ≤ a*d i + b*a^(i+1)) (n : ℕ) :
    d n ≤ n*b*a^n := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    apply (step n).trans
    have h := mul_le_mul_of_nonneg_left ih ha
    rw [Nat.cast_succ, pow_succ]
    nlinarith

-- The summed cost over unordered overlaps is quadratic in the Poisson mean.
theorem collapseBudget (rate mu V : ℝ) :
    (4*mu + 2*V*mu)*(2*rate) + 8*mu*(2*rate)^2 =
    mu*(8*rate + 4*rate*V + 32*rate^2) := by
  ring

-- Mixed private states. a and b are the two accepted measures on a finite alphabet.
-- The question using exactly the symbols with b > a is allowed.
theorem markedBound (n : ℕ) (a b f nu tau : ℕ → ℝ) (eps beta m : ℝ)
    (ap : ∀ i, 0 ≤ a i) (bp : ∀ i, 0 ≤ b i) (fp : ∀ i, 0 ≤ f i)
    (np : ∀ i, 0 ≤ nu i) (tp : ∀ i, 0 ≤ tau i)
    (device : ∀ i, a i ≤ f i * tau i) (target : ∀ i, b i ≤ nu i)
    (tests : ∀ s : Finset ℕ, s ⊆ range n → ∑ i ∈ s, (b i - a i) ≤ eps)
    (spread : ∑ i ∈ range n, f i * nu i ≤ beta) (weight : ∑ i ∈ range n, tau i = m) :
    (max 0 ((∑ i ∈ range n, b i) - eps))^2 ≤ beta*m := by
  classical
  let c := fun i => min (a i) (b i)
  have cp : ∀ i, 0 ≤ c i := fun i => le_min (ap i) (bp i)
  have hc : ∀ i ∈ range n, (c i)^2 ≤ f i * nu i * tau i := by
    intro i _
    rw [sq, mul_right_comm]
    exact mul_le_mul ((min_le_left _ _).trans (device i))
      ((min_le_right _ _).trans (target i)) (cp i) (mul_nonneg (fp i) (tp i))
  have h := sum_sq_le_sum_mul_sum_of_sq_le_mul (range n)
    (fun i _ => mul_nonneg (fp i) (np i)) (fun i _ => tp i) hc
  have d := tests ((range n).filter (fun i => a i < b i)) (filter_subset _ _)
  rw [sum_filter] at d
  have eq : (∑ i ∈ range n, b i) - (∑ i ∈ range n, c i) ≤ eps := by
    rw [← sum_sub_distrib]
    refine le_trans (sum_le_sum ?_) d
    intro i _
    dsimp [c]
    split
    · next hi => rw [min_eq_left (le_of_lt hi)]
    · next hi => rw [min_eq_right (le_of_not_gt hi), sub_self]
  have pos : 0 ≤ ∑ i ∈ range n, c i := sum_nonneg (fun i _ => cp i)
  have hs := max_le pos (show (∑ i ∈ range n, b i) - eps ≤ ∑ i ∈ range n, c i by linarith)
  rw [weight] at h
  have mp : 0 ≤ m := weight ▸ sum_nonneg (fun i _ => tp i)
  exact (pow_le_pow_left₀ (le_max_left _ _) hs 2).trans
    (h.trans (mul_le_mul_of_nonneg_right spread mp))

-- Real and imaginary parts of the off-diagonal multiplier of a jump channel.
theorem rateMinimum (rate gamma re im : ℝ) (hg : 0 ≤ gamma)
    (disk : re^2 + im^2 ≤ 1)
    (drift : gamma * (1-re) = 2 * rate) :
    rate ≤ gamma ∧ (0 < rate → gamma = rate → re = -1 ∧ im = 0) := by
  have h : -1 ≤ re := by nlinarith [sq_nonneg im, sq_nonneg (re+1)]
  constructor
  · nlinarith [mul_nonneg hg (show 0 ≤ re+1 by linarith)]
  intro hp he
  subst gamma
  have z : rate * (re+1) = 0 := by nlinarith
  have hr : re = -1 := by linarith [(mul_eq_zero.mp z).resolve_left hp.ne']
  exact ⟨hr, by nlinarith [sq_nonneg im]⟩

end Source452

#print axioms Source452.layerProduct
#print axioms Source452.rankLoss
#print axioms Source452.finiteWitness
#print axioms Source452.replaceFactors
#print axioms Source452.firstAlarm
#print axioms Source452.zeno
#print axioms Source452.requiredTail
#print axioms Source452.bandwidth
#print axioms Source452.boundaryCost
#print axioms Source452.collapseBudget
#print axioms Source452.markedBound
#print axioms Source452.rateMinimum
