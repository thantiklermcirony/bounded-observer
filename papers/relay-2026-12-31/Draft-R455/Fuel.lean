import Mathlib.Analysis.Normed.Group.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Fuel455

open Finset

-- A level measurement is simultaneously a bounded binary test.
theorem binaryGain {n : ℕ} (p q z : Fin n → ℝ)
    (pn : ∑ i, p i = 1) (qn : ∑ i, q i = 1) :
    2 * (∑ i, (1 + z i)/2 * (p i - q i)) = ∑ i, z i * (p i - q i) := by
  rw [mul_sum]
  calc
    _ = ∑ i, ((p i - q i) + z i * (p i - q i)) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = _ := by rw [sum_add_distrib, sum_sub_distrib, pn, qn, sub_self, zero_add]

-- Any single reachable final orbit point bounds the energy that could be spent.
theorem supply (W p q r init final minimum eps : ℝ) (hw : 0 ≤ W)
    (accuracy : p - r ≤ eps)
    (energy : 2*W*(r-q) + final = init)
    (ground : minimum ≤ final) :
    2*W*(p-q-eps) ≤ init-minimum := by
  nlinarith [mul_le_mul_of_nonneg_left accuracy hw]

-- The two separate minima need not be reached by one common orbit point.
theorem split (b v orbit low floor : ℝ)
    (bound : low + floor ≤ orbit) :
    b+v-orbit ≤ (b-low)+(v-floor) := by linarith

theorem active (W gain eps work g : ℝ)
    (need : 2*W*(gain-eps) ≤ work+2*g) :
    W*(gain-eps)-g ≤ work/2 := by linarith

theorem passive (W gain eps g : ℝ)
    (need : 2*W*(gain-eps) ≤ 0+2*g) :
    W*(gain-eps) ≤ g := by linarith

-- Moving levels off the two extrema loses at most delta times the absolute change.
theorem spread (x z delta : ℝ) (pos : 0 ≤ x → 1-delta ≤ z)
    (neg : x < 0 → z ≤ delta-1) :
    (1-delta)*|x| ≤ z*x := by
  rcases le_or_gt 0 x with a | a
  · rw [abs_of_nonneg a]
    exact mul_le_mul_of_nonneg_right (pos a) a
  · rw [abs_of_neg a]
    nlinarith [mul_le_mul_of_nonpos_right (neg a) a.le]

theorem spreading {n : ℕ} (x z : Fin n → ℝ) (delta : ℝ)
    (pos : ∀ i, 0 ≤ x i → 1-delta ≤ z i)
    (neg : ∀ i, x i < 0 → z i ≤ delta-1) :
    (1-delta)*(∑ i, |x i|) ≤ ∑ i, z i*x i := by
  rw [mul_sum]
  exact sum_le_sum fun i _ => spread (x i) (z i) delta (pos i) (neg i)

-- The two-level unit-time decay bound uses survival s as a parameter.
theorem decay (W s eps fuel : ℝ)
    (supplyBound : 2*W*(1-s/2-1/2-eps) ≤ fuel) :
    W*(1-s-2*eps) ≤ fuel := by linarith

-- No joint work budget can be spent twice in a sequence without charging the reset.
theorem telescope (n : ℕ) (fuel : ℕ → ℝ) (gain : ℕ → ℝ)
    (step : ∀ i < n, gain i ≤ fuel i - fuel (i+1)) :
    ∑ i ∈ range n, gain i ≤ fuel 0 - fuel n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ]
    linarith [ih (fun i hi => step i (Nat.lt_succ_of_lt hi)), step n (Nat.lt_succ_self n)]

-- In a fixed-gap collision, each successful low-to-high transfer spends one unit.
theorem clipped (n l : ℕ) :
    min (n+1) l = min n l + if n < l then 1 else 0 := by
  split <;> omega

-- Finite variance bound used for the overflow probability.
theorem tailPoint (x mean slack : ℝ) (large : mean+slack ≤ x)
    (pos : 0 ≤ slack) :
    slack^2 ≤ (x-mean)^2 := by
  exact pow_le_pow_left₀ pos (by linarith) 2

-- A set of outputs with small cardinality cannot carry too much probability.
theorem typical {A : Type*} (T : Finset A) (p : A → ℝ)
    (m total target err : ℝ) (positive : 0 < total)
    (cap : ∀ i ∈ T, total * p i ≤ m)
    (mass : target - err ≤ ∑ i ∈ T, p i) :
    total * (target - err) ≤ T.card * m := by
  calc
    _ ≤ total * ∑ i ∈ T, p i := mul_le_mul_of_nonneg_left mass positive.le
    _ = _ := mul_sum T p total
    _ ≤ ∑ _i ∈ T, m := sum_le_sum cap
    _ = _ := by simp

-- Counting degeneracies for repeated independent d-level inputs.
theorem repeatedUniform (n : ℕ) (d : ℝ) (s : Fin n → ℝ) (hd : 0 < d) :
    d * ∑ i, (s i / d) = ∑ i, s i := by
  rw [mul_sum]
  exact sum_congr rfl fun i _ => mul_div_cancel₀ _ hd.ne'

-- Per-block charge remains within the two-sided reserve allowance.
theorem buffer (gain a x y delta b : ℝ) (incoming : |x| ≤ b*delta)
    (outgoing : |y| ≤ b*delta)
    (balance : gain = -b*a + x - y) :
    |gain + b*a| ≤ 2*b*delta := by
  obtain ⟨x1,x2⟩ := abs_le.mp incoming
  obtain ⟨y1,y2⟩ := abs_le.mp outgoing
  rw [abs_le]
  constructor <;> linarith

end Fuel455

#print axioms Fuel455.binaryGain
#print axioms Fuel455.supply
#print axioms Fuel455.split
#print axioms Fuel455.active
#print axioms Fuel455.passive
#print axioms Fuel455.spread
#print axioms Fuel455.spreading
#print axioms Fuel455.decay
#print axioms Fuel455.telescope
#print axioms Fuel455.clipped
#print axioms Fuel455.tailPoint
#print axioms Fuel455.typical
#print axioms Fuel455.repeatedUniform
#print axioms Fuel455.buffer
