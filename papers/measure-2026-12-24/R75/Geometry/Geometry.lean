import Orientation
import Mathlib.Algebra.BigOperators.Ring.Finset
open Orientation Complex

namespace Geometry

theorem kinetic (n z : ℂ) (hn : n^2=1) (hz : z^2=1) :
    (n+z/2)^2-5/4=n*z := by
  linear_combination hn + hz/4

theorem heightKick (z t p : ℂ) :
    (p+(t-z)/2)-t/2 = p-z/2 := by ring

theorem twoEdges (p q z : ℂ) : (p+z)+(q-z)=p+q := by ring

theorem scaleAtRest (n z P v : ℂ) (hn : n^2=1) (hz : z^2=1) :
    flow z z (P+v*((n+z/2)^2-5/4))=z*P+v*n := by
  unfold flow
  rw [commutingValue, kinetic _ _ hn hz]
  linear_combination n*v*hz

-- Columns label initial configurations and rows label final configurations.
-- Slot i enters vertex i from the preceding vertex.
structure Web (V X : Type) where
  prev : V → V
  z : V → X → ℂ
  flux : V → X → ℂ
  cost : V → X → ℂ
  old : V → X → ℂ
  extra : V → X → ℂ
  hop : V → X → X → ℂ
  v : ℂ
  unitZ : ∀ i x, z i x ^ 2 = 1
  unitFlux : ∀ i x, flux i x ^ 2 = 1
  start : ∀ i x, old i x - old (prev i) x = z i x * cost i x
  primitive : ∀ i x, extra i x - extra (prev i) x = v * flux i x
  extremum : ∀ i x y, hop (prev i) x y ≠ 0 →
    z (prev i) x = - z i x ∧ z (prev i) y = - z i y

variable {V X : Type} [DecidableEq X] (w : Web V X)

noncomputable def price (i : V) (x y : X) : ℂ :=
  (if x=y then w.cost i x + w.v*((w.flux i x+w.z i x/2)^2-5/4) else 0) +
  (w.hop (w.prev i) x y + w.hop i x y)/2

noncomputable def scale (i : V) (x y : X) : ℂ :=
  (if x=y then w.old i x + w.extra i x else 0) +
  flow (w.z i x) (w.z i y) (w.hop i x y/2)

theorem edgeConstraint (i : V) (x y : X) :
    scale w i x y - scale w (w.prev i) x y =
      flow (w.z i x) (w.z i y) (price w i x y) := by
  have hs : flow (w.z (w.prev i) x) (w.z (w.prev i) y) (w.hop (w.prev i) x y/2) =
      -flow (w.z i x) (w.z i y) (w.hop (w.prev i) x y/2) := by
    by_cases h : w.hop (w.prev i) x y = 0
    · simp [flow,h]
    · obtain ⟨ha,hb⟩ := w.extremum i x y h
      unfold flow
      rw [ha,hb,orientationReversal,neg_mul]
  unfold scale price
  rw [hs]
  by_cases h : x=y
  · subst y
    simp only [ite_true,flow,commutingValue]
    have t := scaleAtRest _ _ (w.cost i x) w.v (w.unitFlux i x) (w.unitZ i x)
    unfold flow at t
    rw [commutingValue] at t
    linear_combination w.start i x + w.primitive i x - t
  · simp only [ite_eq_right h,flow]
    ring

theorem budgetRecovery (i : V) (x y : X) :
    flow (w.z i y) (w.z i x) (scale w i x y - scale w (w.prev i) x y) =
      price w i x y := by
  rw [edgeConstraint]
  unfold flow
  rw [← mul_assoc,inverseRule _ _ (w.unitZ i y) (w.unitZ i x),one_mul]

theorem periodicLaw [Fintype V] (x y : X) (ringMap : Function.Bijective w.prev) :
    ∑ i, flow (w.z i x) (w.z i y) (price w i x y) = 0 := by
  simp_rw [← edgeConstraint]
  rw [Finset.sum_sub_distrib]
  have ht := Equiv.sum_comp (Equiv.ofBijective w.prev ringMap) (fun i => scale w i x y)
  exact sub_eq_zero.mpr ht.symm

theorem apexValue (l r : V) (x y : X)
    (noLeft : w.hop l x y=0) (noRight : w.hop r x y=0) :
    scale w r x y - scale w l x y =
    if x=y then (w.old r x-w.old l x)+(w.extra r x-w.extra l x) else 0 := by
  unfold scale flow
  rw [noLeft,noRight]
  split <;> ring

#print axioms kinetic
#print axioms heightKick
#print axioms twoEdges
#print axioms scaleAtRest
#print axioms edgeConstraint
#print axioms budgetRecovery
#print axioms periodicLaw
#print axioms apexValue
end Geometry
