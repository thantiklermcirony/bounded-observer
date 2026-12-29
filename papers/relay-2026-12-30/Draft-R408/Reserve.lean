import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Reserve408

theorem reconstruct (r s h : ℝ) :
    (1+r)/6*(s+3*h) + (1-r)/6*(s-3*h) = s/3+r*h := by
  ring

theorem stateBudget (x y z : ℝ) (hx : x^2 ≤ (3*0.009)^2)
    (hy : y^2 ≤ (3*0.009)^2) (hz : z^2 ≤ (3*0.009)^2) :
    x^2+y^2+z^2 < (0.049:ℝ)^2 := by
  linarith

theorem jointReserve (mass D L Δ E : ℝ)
    (decomp : E = (1-mass)*L + mass*D) (hl : mass ≠ 0) :
    (1-mass)*L + mass*(D+Δ/mass) = E+Δ := by
  rw [decomp, mul_add, mul_div_cancel₀ _ hl, ← add_assoc]

theorem axisAverage (r u v w x y z : ℝ)
    (sum : u+v+w=1)
    (hx : x^2=1-r^2+r^2*u) (hy : y^2=1-r^2+r^2*v)
    (hz : z^2=1-r^2+r^2*w) :
    3*((x+y+z)/3)^2 ≤ 3-2*r^2 := by
  linarith [sq_nonneg (x-y), sq_nonneg (x-z), sq_nonneg (y-z),
    congrArg (fun t => r^2*t) sum]

theorem classicalBranch (r d a : ℝ) (hr : r ≤ 1) (hd : d^2=3)
    (havg : 3*a^2 ≤ 3-2*r^2) : d*a+2*r ≤ 3 := by
  by_contra! h
  have h1 : 0 < d*a-(3-2*r) := by linarith
  have h2 : 0 < d*a+(3-2*r) := by linarith
  linarith only [mul_pos h1 h2, sq_nonneg (1-r), havg,
    congrArg (fun t => t*a^2) hd]

theorem classicalTree {ι : Type*} (s : Finset ι) (p r a : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (unit : ∑ i ∈ s, p i = 1)
    (d W z : ℝ) (hd : 0 ≤ d)
    (branches : ∀ i ∈ s, d * a i + 2 * r i ≤ 3)
    (hw : W ≤ ∑ i ∈ s, p i * a i)
    (hz : z ≤ ∑ i ∈ s, p i * r i) : d*W+2*z ≤ 3 := by
  have hi : d*(∑ i ∈ s, p i*a i) + 2*(∑ i ∈ s, p i*r i)
      ≤ (∑ i ∈ s, p i)*3 := by
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i hj
    linarith [mul_le_mul_of_nonneg_left (branches i hj) (hp i hj)]
  rw [unit] at hi
  linarith [mul_le_mul_of_nonneg_left hw hd]

theorem robustExclusion (W z d : ℝ)
    (hw : 0.67098-0.009 ≤ W) (hz : 0.94413-0.009 ≤ z)
    (hd : 1.73205 ≤ d) : 3+0.0097*d < d*W + 2*z := by
  linarith [mul_nonneg (show 0 ≤ d by linarith)
    (show 0 ≤ W-(0.67098-0.009) by linarith)]

end Reserve408

#print axioms Reserve408.reconstruct
#print axioms Reserve408.stateBudget
#print axioms Reserve408.jointReserve
#print axioms Reserve408.axisAverage
#print axioms Reserve408.classicalBranch
#print axioms Reserve408.classicalTree
#print axioms Reserve408.robustExclusion
