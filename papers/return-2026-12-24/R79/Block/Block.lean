import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
  R79. Scalar consequences of the invariant measurement reduction.
  The physical sector decomposition and the Fourier estimator are in README.md.
-/

namespace Block
open Finset
noncomputable section

def forward (q x y : ℝ) : ℝ := ((1+q)*x + (1-q)*y)/2

def transfer (a x y : ℝ) : ℝ := ((1+a)*x + (1-a)*y)/2

theorem inverse (q a x y : ℝ) (ha : q*a=1) :
    forward q (transfer a x y) (transfer a y x)=x ∧
    forward (-q) (transfer a x y) (transfer a y x)=y := by
  constructor
  · unfold forward transfer
    linear_combination ((x-y)/2)*ha
  · unfold forward transfer
    linear_combination ((y-x)/2)*ha

theorem unique (q a x y : ℝ) (ha : q*a=1) :
    transfer a (forward q x y) (forward (-q) x y) = x := by
  unfold transfer forward
  linear_combination ((x-y)/2)*ha

theorem twoSteps (a x y z : ℝ) :
    transfer a (transfer a y x) (transfer a z y) =
    transfer a (transfer a y z) (transfer a x y) := by
  unfold transfer
  ring

theorem noFirst (a p : ℝ) (ha : 1<a) (hp : 0<p) :
    transfer a 0 p < 0 := by
  unfold transfer
  nlinarith [mul_pos (sub_pos.mpr ha) hp]

theorem noHalfLine (a : ℝ) (ha : 1<a) (p : ℕ → ℝ) (pos : ∀ n, 0≤p n)
    (start : 0 ≤ transfer a 0 (p 0))
    (step : ∀ n, 0 ≤ transfer a (p n) (p (n+1))) :
    ∀ n, p n = 0 := by
  intro n
  induction n with
  | zero =>
    exact le_antisymm (le_of_not_gt (fun h => (not_lt.mpr start) (noFirst a _ ha h))) (pos 0)
  | succ n ih =>
    have g := step n
    rw [ih] at g
    exact le_antisymm (le_of_not_gt (fun h => (not_lt.mpr g) (noFirst a _ ha h))) (pos _)

theorem unitModulus (a re im : ℝ) (norm : re^2+im^2=1) :
    (((1+a)+(1-a)*re)/2)^2+((1-a)*im/2)^2 =
    (((1-a)+(1+a)*re)/2)^2+((1+a)*im/2)^2 := by
  linear_combination -a*norm

-- Energy law p has first moment μ and second raw moment ν. A signed
-- convolution with masses 1−b at 0 and b at 1 changes its variance by b(1−b).
theorem shiftVariance (μ ν b : ℝ) :
    ν+b*(2*μ+1)-(μ+b)^2 = (ν-μ^2)+b*(1-b) := by ring

theorem price (a : ℝ) (ha : a^2=3) (μ ν : ℝ) :
    ν+((1+a)/2)*(2*μ+1)-(μ+(1+a)/2)^2 = (ν-μ^2)-1/2 := by
  linear_combination (-1/4:ℝ)*ha

-- Centered characteristic functions, in a single real direction.
theorem oppositeCost (x s t : ℝ) (ht : 0<t)
    (left : 1-x ≤ s*t^2/2) (right : 1+x ≤ s*t^2/2) :
    2/t^2 ≤ s := by
  apply (div_le_iff₀ (sq_pos_of_pos ht)).2
  linarith only [left, right]

-- Edge propagation in squared norm.  R is the maximum weight ratio.
theorem edgeStep (A B C D : ℝ) :
    (A*B+C*D)^2 ≤ (A^2+C^2)*(B^2+D^2) := by
  nlinarith only [sq_nonneg (A*D-C*B)]

def geom (R : ℝ) (k : ℕ) := ∑ j ∈ range (k+1), R^j

theorem geomSucc (R : ℝ) (k : ℕ) : geom R (k+1) = R*geom R k + 1 := by
  unfold geom
  rw [sum_range_succ', Finset.mul_sum]
  simp only [pow_zero, pow_succ']

-- delta counts locally rejected mass. energy k runs inwards from one endpoint.
theorem fromEdge (R C : ℝ) (hR : 0≤R) (hC : 0≤C)
    (p delta : ℕ → ℝ) (hd : ∀ k, 0≤delta k)
    (init : p 0 ≤ C*delta 0)
    (step : ∀ k, p (k+1) ≤ (Real.sqrt R * Real.sqrt (p k) +
      Real.sqrt C * Real.sqrt (delta (k+1)))^2) :
    ∀ k, p k ≤ C*geom R k * (∑ j ∈ range (k+1), delta j) := by
  intro k
  induction k with
  | zero => simpa [geom] using init
  | succ k ih =>
    let S := ∑ j ∈ range (k+1), delta j
    have hs : 0 ≤ S := Finset.sum_nonneg (fun j _ => hd j)
    have hg : 0 ≤ geom R k := Finset.sum_nonneg (fun _ _ => pow_nonneg hR _)
    have h : Real.sqrt R * Real.sqrt (p k) ≤ Real.sqrt (R*C*geom R k) * Real.sqrt S := by
      rw [← Real.sqrt_mul hR, ← Real.sqrt_mul (by positivity : 0 ≤ R*C*geom R k)]
      apply Real.sqrt_le_sqrt
      unfold S
      convert mul_le_mul_of_nonneg_left ih hR using 1
      ring
    refine (step k).trans ?_
    apply le_trans (sq_le_sq₀ (by positivity)
      (by positivity) |>.2 (add_le_add_left h (Real.sqrt C * Real.sqrt (delta (k+1)))))
    apply le_trans (edgeStep _ _ _ _)
    rw [Real.sq_sqrt (by positivity : 0 ≤ R*C*geom R k), Real.sq_sqrt hs,
      Real.sq_sqrt hC, Real.sq_sqrt (hd _), geomSucc, sum_range_succ]
    change (R*C*geom R k+C)*(S+delta (k+1)) ≤ _
    unfold S
    exact le_of_eq (by ring)

theorem edgeCost (I : Finset ℕ) (p G : ℕ → ℝ) (C e : ℝ)
    (mass : ∑ k ∈ I, p k = 1) (pos : 0<C) (g : 0 < ∑ k ∈ I, G k)
    (edge : ∀ k ∈ I, p k ≤ C*(4*e)*G k) :
    1/(4*C*(∑ k ∈ I, G k)) ≤ e := by
  have h := Finset.sum_le_sum edge
  rw [mass, ← Finset.mul_sum] at h
  apply (div_le_iff₀ (by positivity : 0 < 4*C*(∑ k ∈ I, G k))).2
  linarith only [h]

-- Product lower bounds for independent randomized groups.
theorem groupGain (I : Finset ℕ) (scores : ℕ → ℝ)
    (gain : ∀ i ∈ I, (1/2:ℝ) ≤ scores i) :
    (1/2:ℝ)^I.card ≤ ∏ i ∈ I, scores i := by
  induction I using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.card_insert_of_notMem hi, pow_succ', Finset.prod_insert hi]
    have h := gain i (Finset.mem_insert_self _ _)
    exact mul_le_mul h (ih (fun j hj => gain j (Finset.mem_insert_of_mem hj)))
      (by positivity) (by linarith)

theorem harmonicCost (n d e : ℝ) (nPos : 0<n)
    (gain : 1-10*d^2/n ≤ 2*e) :
    (1-2*e)*n/10 ≤ d^2 := by
  have b : (1-2*e)*n ≤ 10*d^2 := by
    apply (le_div_iff₀ nPos).mp
    linarith
  linarith

end
end Block

#print axioms Block.inverse
#print axioms Block.unique
#print axioms Block.twoSteps
#print axioms Block.noFirst
#print axioms Block.noHalfLine
#print axioms Block.unitModulus
#print axioms Block.shiftVariance
#print axioms Block.price
#print axioms Block.oppositeCost
#print axioms Block.edgeStep
#print axioms Block.geomSucc
#print axioms Block.fromEdge
#print axioms Block.edgeCost
#print axioms Block.groupGain
#print axioms Block.harmonicCost
