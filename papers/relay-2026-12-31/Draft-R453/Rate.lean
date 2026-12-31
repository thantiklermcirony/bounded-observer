import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Rate453

open Finset

-- The line through any competing density has this exact quadratic form.
-- Pick a witness t explicitly rather than assuming differentiability.
theorem centeredMax (R M D : ℝ) (d : 0 ≤ D)
    (optimal : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → R+t*(M-R)-t^2*D ≤ R) :
    M ≤ R := by
  by_contra! h
  have gap : 0 < M-R := sub_pos.mpr h
  let t := (M-R)/(D+(M-R))
  have den : 0 < D+(M-R) := by positivity
  have p : 0 < t := div_pos gap den
  have q : t ≤ 1 := (div_le_iff₀ den).mpr (by linarith)
  have formula : t*(D+(M-R)) = M-R := div_mul_cancel₀ _ den.ne'
  have bad : t*D < M-R := by nlinarith [mul_pos p gap]
  nlinarith [optimal t p.le q, mul_pos p (sub_pos.mpr bad)]

theorem uniqueShift (R cost d : ℝ) (nonneg : 0 ≤ d)
    (launch : R+d ≤ cost) (attain : cost ≤ R) : d = 0 := by
  linarith

-- For each real component of a test amplitude, its second moment
-- dominates the square of its mean in a classical mixture.
theorem secondMoment (n : ℕ) (w x : ℕ → ℝ) (p : ∀ i, 0 ≤ w i)
    (sumOne : ∑ i ∈ range n, w i = 1) :
    (∑ i ∈ range n, w i * x i)^2 ≤ ∑ i ∈ range n, w i * (x i)^2 := by
  have q := sum_sq_le_sum_mul_sum_of_sq_le_mul (range n)
    (fun i _ => p i) (fun i _ => mul_nonneg (p i) (sq_nonneg (x i)))
    (r := fun i => w i*x i) (fun i _ => by nlinarith [mul_pow (w i) (x i) 2])
  rw [sumOne, one_mul] at q
  exact q

-- The covariance argument in each complex direction after testing the output.
theorem covariance (n : ℕ) (w x y : ℕ → ℝ) (p : ∀ i, 0 ≤ w i)
    (sumOne : ∑ i ∈ range n, w i = 1) :
    (∑ i ∈ range n, w i * x i)^2 + (∑ i ∈ range n, w i * y i)^2 ≤
    ∑ i ∈ range n, w i * ((x i)^2 + (y i)^2) := by
  simp_rw [mul_add, sum_add_distrib]
  exact add_le_add (secondMoment n w x p sumOne) (secondMoment n w y p sumOne)

-- Common submeasure and two completions, without a factor of two.
theorem commonPart (realA modelA shared lost eta : ℝ)
    (a : shared ≤ realA) (b : realA ≤ shared + lost)
    (c : shared ≤ modelA) (d : modelA ≤ shared + lost)
    (cost : lost ≤ eta) : |realA-modelA| ≤ eta := by
  rw [abs_le]
  constructor <;> linarith

-- The normalized amplitudes of both trajectories are transported through
-- contractions, even when a true history revisits already used layers.
theorem pathLoss (d e : ℕ → ℝ) (start : d 0 = 0)
    (step : ∀ i, d (i+1) ≤ d i + e i) (n : ℕ) :
    d n ≤ ∑ i ∈ range n, e i := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    rw [sum_range_succ]
    linarith [step n]

theorem integratedLoss (r n : ℝ) (nn : 1 ≤ n) :
    n*(Real.sqrt n+r/2) ≤ n^2 + n*r/2 := by
  have hs : Real.sqrt n ≤ n := by
    nlinarith [Real.sq_sqrt (show 0 ≤ n by linarith), Real.sqrt_nonneg n]
  nlinarith

end Rate453

#print axioms Rate453.centeredMax
#print axioms Rate453.uniqueShift
#print axioms Rate453.secondMoment
#print axioms Rate453.covariance
#print axioms Rate453.commonPart
#print axioms Rate453.pathLoss
#print axioms Rate453.integratedLoss
