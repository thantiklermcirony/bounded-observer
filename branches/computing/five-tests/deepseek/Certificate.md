# A Lean check for the rare-token bound

[Read the proof and sampler assumptions](README.md) · [Numerical checks](sharp.py)

The certificate checks the finite sum inequality, the cubic optimum and its stable root, and the scalar upper bound and equality identity. In the notation of the proof, take `k = n - 1`, `e = ε`, and `t = e*k`. The event, probability law and attainable distribution are supplied by the paper proof. This is an auxiliary code example outside the numbered study index.

For a repeatable check, use Lean 4.37.0-rc2 with [this Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Save the following block as `Sharp.lean` and run `lake env lean -DwarningAsError=true Sharp.lean` from the Mathlib project.

~~~lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

open Finset
namespace TailBound
noncomputable section

/-- Pointwise supporting line. The remainder is a square. -/
theorem tangent (x e k s d : ℝ) (hd : e * d = x * (e - x)) :
    k * (e*k) * d ≤ k * (e*k - 2*s) * x + s^2 := by
  nlinarith only [sq_nonneg (k*x-s), congrArg (fun y => k^2*y) hd]

/-- Sums of deficits over at most k small coordinates obey a parabola. -/
theorem envelope {ι : Type*} (B : Finset ι) (p d : ι → ℝ) (e k s : ℝ)
    (hk : 0 < k) (hc : (B.card : ℝ) ≤ k) (hs : ∑ i ∈ B, p i = s)
    (hd : ∀ i ∈ B, e * d i = p i * (e - p i)) :
    (e*k) * ∑ i ∈ B, d i ≤ s * (e*k-s) := by
  have H := sum_le_sum (s := B) (fun i hi => tangent (p i) e k s (d i) (hd i hi))
  rw [← mul_sum, sum_add_distrib, ← mul_sum, hs, sum_const, nsmul_eq_mul] at H
  apply le_of_mul_le_mul_left _ hk
  nlinarith only [H, mul_le_mul_of_nonneg_right hc (sq_nonneg s)]

/-- g(t,s)/t is the upper envelope for event probability displacement. -/
def g (t s : ℝ) := (1-s)*s*(t-s)

/-- No calculus needed to maximize the cubic. -/
theorem optimum (t u s : ℝ) (root : t - 2*(1+t)*u + 3*u^2 = 0)
    (hu : 2*u ≤ t) (hs : s ≤ 1) : g t s ≤ g t u := by
  have h : 0 ≤ (s-u)^2 * (1+t-2*u-s) := mul_nonneg (sq_nonneg _) (by linarith)
  unfold g
  nlinarith only [h, congrArg (fun y => (u-s)*y) root]

/-- D is total lost mass, b the part on the deficient event of probability s. -/
theorem transfer (t s D b u : ℝ) (ht : 0 < t) (hs : 0 ≤ s) (hs' : s ≤ 1)
    (hb : b ≤ D) (he : t*b ≤ s*(t-s))
    (root : t - 2*(1+t)*u + 3*u^2 = 0) (hu : 2*u ≤ t) :
    t * (b - s*D) ≤ g t u := by
  apply le_trans _ (optimum t u s root hu hs')
  unfold g
  have h₁ := mul_le_mul_of_nonneg_left hb (mul_nonneg ht.le hs)
  have h₂ := mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hs')
  nlinarith only [h₁, h₂]

/-- A flat rare tail of mass u and one lossless head attains the bound. -/
theorem attain (t u D : ℝ) (h : t*D = u*(t-u)) :
    t*(D-u*D) = g t u := by
  unfold g
  linear_combination (1-u)*h

/-- The stable closed form satisfies the polynomial and selects the small root. -/
theorem chooseRoot (t r u : ℝ) (ht : 0 < t) (hr : 0 ≤ r)
    (hr2 : r^2 = 1-t+t^2) (hu : (1+t+r)*u = t) :
    t - 2*(1+t)*u + 3*u^2 = 0 ∧ 2*u ≤ t := by
  have hden : 0 < 1+t+r := by linarith
  have hr' : 1-t ≤ r := by nlinarith
  have hu' : 0 ≤ u := nonneg_of_mul_nonneg_right (hu.symm ▸ ht.le : 0 ≤ (1+t+r)*u) hden
  constructor
  · apply mul_left_cancel₀ ht.ne'
    rw [mul_zero]
    linear_combination (t-(1+t-r)*u)*(-hu) + u^2 * hr2
  · nlinarith only [hu, mul_le_mul_of_nonneg_right hr' hu']

#print axioms tangent
#print axioms chooseRoot
#print axioms envelope
#print axioms optimum
#print axioms transfer
#print axioms attain
end
end TailBound
~~~

## Recorded Lean output

~~~text
'TailBound.tangent' depends on axioms: [propext, Classical.choice, Quot.sound]
'TailBound.chooseRoot' depends on axioms: [propext, Classical.choice, Quot.sound]
'TailBound.envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TailBound.optimum' depends on axioms: [propext, Classical.choice, Quot.sound]
'TailBound.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'TailBound.attain' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~
