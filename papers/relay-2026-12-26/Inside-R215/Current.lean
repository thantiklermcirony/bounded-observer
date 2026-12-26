import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Current215
noncomputable section
open Finset

-- One field at a point. Coordinate differentiation, the wave equation
-- and spatial product rules feed the scalar contractions below.
structure Entry where
  u : ℝ           -- field value
  t : ℝ           -- time derivative
  d : ℝ           -- alpha . grad u
  g : ℝ           -- grad u . B grad u
  q : ℝ           -- centre velocity . grad u
  z : ℝ           -- y . grad u
  zt : ℝ          -- y . grad (time derivative of u)
  divJ : ℝ        -- divergence of j
  bend : ℝ        -- j . (spatial Hessian of u applied to y)
  force : ℝ       -- partial derivative of the total potential

def momentum (x : Entry) : ℝ := x.t + x.d
def multiplier (x : Entry) : ℝ := x.z + x.u
def kinetic (x : Entry) : ℝ := (x.t^2 + 2*x.t*x.d - x.g)/2
def quadratic (x : Entry) : ℝ := (x.t^2 + x.g)/2
def cost (x : Entry) : ℝ := quadratic x + momentum x * x.q
def spatialCost (x : Entry) : ℝ := x.g + 2*x.d*x.q - x.q^2

-- Substitutions for the time derivative of pi (y . grad u + u),
-- the divergence of j (y . grad u + u), and the contribution to
-- y . grad L. In particular the centre motion gives -q, once.
def dtCurrent (x : Entry) : ℝ :=
  (x.divJ - x.force) * multiplier x + momentum x * (x.zt - x.q + x.t)

def divPart (x : Entry) : ℝ :=
  x.divJ * multiplier x + 2*(x.g - x.t*x.d) + x.bend

def radialL (x : Entry) : ℝ :=
  momentum x * x.zt - x.bend - x.force*x.z

theorem field_balance (x : Entry) :
    dtCurrent x = divPart x + 3*kinetic x + radialL x - cost x - x.u*x.force := by
  unfold dtCurrent divPart radialL cost kinetic quadratic momentum multiplier
  ring

theorem square_completion (x : Entry) (V : ℝ) :
    quadratic x + V + momentum x * x.q =
    (x.t + x.q)^2/2 + spatialCost x / 2 + V := by
  unfold quadratic momentum spatialCost
  ring

theorem cost_nonneg (x : Entry) (h : 0 ≤ spatialCost x) : 0 ≤ cost x := by
  have hs : cost x = (x.t + x.q)^2/2 + spatialCost x/2 := by
    simpa [cost] using square_completion x 0
  rw [hs]
  linarith only [sq_nonneg (x.t + x.q), h]

-- A quantitative interior margin. The constants can be chosen uniformly
-- over a finite family and a compact set of centre velocities.
theorem field_coercivity (x : Entry) {δ κ C : ℝ}
    (hg : 0 ≤ x.g) (hδ : 0 ≤ δ) (ht : 2*δ ≤ 1) (hk : δ*(1+2*C) ≤ κ)
    (hq : x.q^2 ≤ C*x.g) (hs : κ*x.g ≤ spatialCost x) :
    δ*quadratic x ≤ cost x := by
  have h1 : x.t^2 + x.g ≤ 2*(x.t+x.q)^2 + (1+2*C)*x.g := by
    nlinarith only [hq, sq_nonneg (x.t + 2*x.q)]
  have he : cost x = (x.t + x.q)^2/2 + spatialCost x/2 := by
    simpa [cost] using square_completion x 0
  rw [he]
  unfold quadratic
  linarith only [mul_le_mul_of_nonneg_left h1 hδ,
    mul_le_mul_of_nonneg_right ht (sq_nonneg (x.t+x.q)),
    mul_le_mul_of_nonneg_right hk hg, hs]

variable {I : Type*} [Fintype I]

def lagrangian (x : I → Entry) (V : ℝ) : ℝ := (∑ i, kinetic (x i)) - V
def energy (x : I → Entry) (V : ℝ) : ℝ := (∑ i, quadratic (x i)) + V
def transport (x : I → Entry) : ℝ := ∑ i, momentum (x i) * (x i).q
def euler (x : I → Entry) : ℝ := ∑ i, (x i).u * (x i).force

-- Three spatial dimensions enter through div y = 3.
def divFlux (x : I → Entry) (V : ℝ) : ℝ :=
  (∑ i, divPart (x i)) + 3*lagrangian x V + ∑ i, radialL (x i)

theorem current_identity (x : I → Entry) (V : ℝ) :
    ∑ i, dtCurrent (x i) =
      divFlux x V - (energy x V + transport x) + 4*V - euler x := by
  simp only [field_balance, cost, sum_sub_distrib, sum_add_distrib, ← mul_sum,
    divFlux, lagrangian, energy, transport, euler]
  ring

theorem total_cost (x : I → Entry) (V : ℝ) :
    energy x V + transport x = (∑ i, cost (x i)) + V := by
  simp only [energy, transport, cost, sum_add_distrib]
  ring

theorem quartic_cancellation (c u v : ℝ) :
    4*(c*u^2*v^2/2) - (u*(c*u*v^2) + v*(c*u^2*v)) = 0 := by
  ring

-- The Euler contraction of each homogeneous piece is supplied as its
-- degree times its value. Each such piece is required to be nonnegative.
theorem higher_terms {J : Type*} [Fintype J] (V degree : J → ℝ)
    (hv : ∀ j, 0 ≤ V j) (hd : ∀ j, 4 ≤ degree j) :
    4*(∑ j, V j) - (∑ j, degree j * V j) ≤ 0 := by
  rw [sub_nonpos, mul_sum]
  exact sum_le_sum (fun j _ => mul_le_mul_of_nonneg_right (hd j) (hv j))

theorem current_bound (x : I → Entry) (V : ℝ)
    (hv : 0 ≤ V) (he : 4*V ≤ euler x) (hs : ∀ i, 0 ≤ spatialCost (x i)) :
    (∑ i, dtCurrent (x i)) ≤ divFlux x V := by
  have h : 0 ≤ ∑ i, cost (x i) := sum_nonneg (fun i _ => cost_nonneg _ (hs i))
  rw [current_identity x V, total_cost]
  linarith only [hv, he, h]

theorem coercive_current (x : I → Entry) (V : ℝ) {δ κ C : ℝ}
    (hv : 0 ≤ V) (he : 4*V ≤ euler x)
    (hδ : 0 ≤ δ) (ht : 2*δ ≤ 1) (hk : δ*(1+2*C) ≤ κ)
    (hg : ∀ i, 0 ≤ (x i).g)
    (hq : ∀ i, (x i).q^2 ≤ C*(x i).g)
    (hs : ∀ i, κ*(x i).g ≤ spatialCost (x i)) :
    (∑ i, dtCurrent (x i)) + δ*energy x V ≤ divFlux x V := by
  have hl : δ*(∑ i, quadratic (x i)) ≤ ∑ i, cost (x i) := by
    rw [mul_sum]
    exact sum_le_sum (fun i _ => field_coercivity (x i)
      (hg i) hδ ht hk (hq i) (hs i))
  have hp := mul_le_mul_of_nonneg_right (show δ ≤ 1 by linarith only [ht]) hv
  rw [current_identity x V, total_cost]
  unfold energy
  linarith only [he, hl, hp]

def density (x : I → Entry) : ℝ := ∑ i, momentum (x i) * multiplier (x i)

-- Local product-rule form. w is the cutoff, wt its time derivative,
-- and gradFlux the cutoff gradient dotted into the flux.
theorem localized_identity (x : I → Entry) (V w wt gradFlux : ℝ) :
    w*(∑ i, dtCurrent (x i)) + wt*density x =
      (w*divFlux x V + gradFlux) - w*(energy x V + transport x) +
        w*(4*V - euler x) + wt*density x - gradFlux := by
  rw [current_identity x V]
  ring

end
end Current215

#print axioms Current215.field_balance
#print axioms Current215.square_completion
#print axioms Current215.cost_nonneg
#print axioms Current215.field_coercivity
#print axioms Current215.current_identity
#print axioms Current215.total_cost
#print axioms Current215.quartic_cancellation
#print axioms Current215.higher_terms
#print axioms Current215.current_bound
#print axioms Current215.coercive_current
#print axioms Current215.localized_identity
