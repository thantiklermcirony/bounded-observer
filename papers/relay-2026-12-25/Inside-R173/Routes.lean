import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Set Filter
noncomputable section

namespace Routes
set_option maxHeartbeats 1000000

abbrev Cov (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] := V →L[ℝ] ℝ
abbrev Form (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] := V →ₗ[ℝ] Cov V

variable {V R : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
  [AddCommGroup R] [Module ℝ R]

-- One frequency. A route is a formal list of legs with durations as coefficients.
structure Bench (V R : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V]
    [AddCommGroup R] [Module ℝ R] where
  travel : R →ₗ[ℝ] V
  slope : R →ₗ[ℝ] Cov V
  assemble : V →ₗ[ℝ] R
  right : ∀ v, travel (assemble v) = v
  ready : R → Prop
  access : ∀ x, travel x = 0 → ∃ z, travel z = 0 ∧ ready z ∧ ready (x+z)

variable (D : Bench V R)

def calibrate : Form V := D.slope.comp D.assemble

def nullTest : Prop := ∀ r, D.ready r → D.travel r = 0 → D.slope r = 0

theorem extend (h : nullTest D) (x : R) (hx : D.travel x = 0) :
    D.slope x = 0 := by
  obtain ⟨z, hz, r, s⟩ := D.access x hx
  have e := h (x+z) s (by rw [map_add,hx,hz,zero_add])
  rwa [map_add,h z r hz, add_zero] at e

theorem recover (h : nullTest D) (x : R) :
    calibrate D (D.travel x) = D.slope x := by
  have e := extend D h (D.assemble (D.travel x)-x) (by rw [map_sub, D.right, sub_self])
  rw [map_sub] at e
  exact sub_eq_zero.mp e

theorem reverse (A : Form V) (h : ∀ x, A (D.travel x) = D.slope x) :
    nullTest D := by
  intro x _ hx
  rw [← h, hx, map_zero]

theorem stable (b : ℝ)
    (h : ∀ r, D.ready r → D.travel r = 0 → ‖D.slope r‖ ≤ b) (x : R) :
    ‖calibrate D (D.travel x) - D.slope x‖ ≤ 2*b := by
  let y := D.assemble (D.travel x) - x
  have hy : D.travel y = 0 := by rw [show y = _ from rfl, map_sub,D.right,sub_self]
  obtain ⟨z,hz,r,s⟩ := D.access y hy
  have a := h (y+z) s (by rw [map_add,hy,hz,zero_add])
  have c := (norm_sub_le (D.slope (y+z)) (D.slope z)).trans
    (add_le_add a (h z r hz))
  rw [map_add,add_sub_cancel_right,← two_mul] at c
  unfold y at c
  rw [map_sub] at c
  exact c

-- A tangent relation in the fixed-frequency surface.
def tangent (v : V) (H : Cov V →ₗ[ℝ] V) : Prop :=
  ∀ q, q v = 0 → ∃ z, D.travel z = H q ∧ D.slope z = q

def probe : Prop :=
  ∀ q r : Cov V, ∃ v : V, ∃ H : Cov V →ₗ[ℝ] V,
    q v = 0 ∧ r v = 0 ∧ tangent D v H ∧ q (H r) = r (H q) ∧ Function.Injective (calibrate D)

theorem along (h : nullTest D) (v : V) (H : Cov V →ₗ[ℝ] V)
    (m : tangent D v H) (q : Cov V) (z : q v = 0) :
    calibrate D (H q) = q := by
  obtain ⟨x,e,f⟩ := m q z
  rw [← e, recover D h, f]

theorem symmetric (h : nullTest D) (a : probe D) (y z : V) :
    calibrate D y z = calibrate D z y := by
  obtain ⟨v,H,p,q,m,c,inj⟩ := a (calibrate D y) (calibrate D z)
  have y0 := inj (along D h v H m _ p)
  have z0 := inj (along D h v H m _ q)
  rwa [y0,z0] at c

end Routes
#print axioms Routes.extend
#print axioms Routes.recover
#print axioms Routes.reverse
#print axioms Routes.stable
#print axioms Routes.along
#print axioms Routes.symmetric
