import Capacity
noncomputable section
open Capacity Finset
namespace Pairs

variable {X : Type} [Fintype X]

def moment (p x : X → ℝ) (k : ℕ) := power p (fun i => (x i)^k)

theorem variance (p x : X → ℝ) (norm : ∑ i, p i = 1) :
    power p (fun i => (x i ^ 2 - moment p x 2)^2) =
      moment p x 4 - (moment p x 2)^2 := by
  let a := moment p x 2
  calc
    _ = ∑ i, (p i * x i^4 - 2 * a * (p i * x i^2) + a^2 * p i) := by
      exact sum_congr rfl fun i _ => by dsimp [a]; ring
    _ = _ := by
      rw [sum_add_distrib, sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, norm]
      change moment p x 4 - 2*a*a + a^2*1 = moment p x 4 - a^2
      ring

theorem detect (p x : X → ℝ) (norm : ∑ i, p i = 1) (pos : ∀ i, 0 < p i) :
    moment p x 4 = (moment p x 2)^2 ↔ ∀ i, x i ^ 2 = moment p x 2 := by
  rw [← sub_eq_zero, ← variance p x norm]
  unfold power
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (pos i).le (sq_nonneg _))]
  simp [mul_eq_zero,(pos _).ne',sub_eq_zero]

theorem tolerance (p x : X → ℝ) (norm : ∑ i, p i = 1) (pos : ∀ i, 0 ≤ p i)
    (A : Finset X) (s : ℝ) (hs : s ≤ moment p x 2)
    (bad : ∀ i ∈ A, x i ^ 2 ≤ s) :
    (moment p x 2 - s)^2 * weight p A ≤ moment p x 4 - (moment p x 2)^2 := by
  rw [← variance p x norm]
  refine Capacity.floor _ _ A _ pos (fun _ => sq_nonneg _) (fun i hi => ?_)
  rw [← neg_sq (x i ^ 2 - _),neg_sub]
  exact pow_le_pow_left₀ (sub_nonneg.mpr hs) (sub_le_sub_left (bad i hi) _) 2

def draw (b : Bool) : ℝ := if b then 64/81 else 17/81
def strength (b : Bool) : ℝ := if b then 9/10 else 0

theorem exampleValues : (∑ b, draw b) = 1 ∧
    moment draw strength 2 = (4/5)^2 ∧
    moment draw strength 4 - (4/5)^4 = 68/625 := by
  norm_num [moment,power,draw,strength]

theorem outage (e : Bool → ℝ) (m : ℕ)
    (high : e true ≤ 1) (dead : e false = 1 / 2^m) :
    power draw e ≤ 64/81 + (17/81) * (1 / 2^m) := by
  simp [power,draw,dead]
  linarith

end Pairs

#print axioms Pairs.variance
#print axioms Pairs.detect
#print axioms Pairs.tolerance
#print axioms Pairs.exampleValues
#print axioms Pairs.outage
