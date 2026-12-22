import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Departure

/- Motionless initial data. Variables are scaled by the unit label curvature. -/
theorem unit_record (p m : ℝ) (hp : p=m-1) : m-p=1 := by linarith

theorem rest_constraint (k j m : ℝ) (hm : (2*k+3*j)*m=2*k) :
    2*k*(m-1)+3*j*m=0 := by linarith

theorem response_unique (k j m n : ℝ) (hk : 0<k) (hj : 0≤j)
    (hm : (2*k+3*j)*m=2*k) (hn : (2*k+3*j)*n=2*k) : m=n := by
  exact mul_left_cancel₀ (show 2*k+3*j≠0 by linarith) (hm.trans hn.symm)

theorem damping (k j m : ℝ) (hk : 0<k) (hj : 0<j)
    (hm : (2*k+3*j)*m=2*k) : 0<m ∧ m<1 := by
  constructor
  · by_contra! h
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0≤2*k+3*j by linarith) h]
  · by_contra! h
    nlinarith [mul_le_mul_of_nonneg_left h (show 0≤2*k+3*j by linarith)]

theorem equal_drag (b a g v u q : ℝ) (h : b*a=g) :
    b*(a*q*(v-u))+g*(q*(u-v))=0 := by rw [← h]; ring

theorem source_shift (dp df x q f z : ℝ) :
    (dp-x-q*z)+df+q*(z+f) = dp+df-x+q*f := by ring

theorem column_one (d t m : ℝ) (h : t=d*m) (hd : d ≠ 0) : m=t/d :=
  (eq_div_iff hd).mpr (by rw [h, mul_comm])

theorem column_two (d e t p m : ℝ) (h : t=d*(-d*p+e*m)) (hd : d≠0) (he : e≠0) :
    m=(t+d^2*p)/(d*e) := by rw [h]; field_simp; ring

theorem radial_second (v s c b l f g : ℝ)
    (h : v= -2*c*g-(b-l*s)*f) : v+b*f/3 = -2*c*g+(l*s-2*b/3)*f := by
  rw [h]; ring

theorem angle_invariant (t e a : ℝ) : (a*t)*e-(a*e)*t=0 := by ring

theorem one_mode_rank (a t e : ℝ) :
    (a*(t*e))^2=(a*t^2)*(a*e^2) := by ring

theorem two_mode_area (a b x y u v : ℝ) :
    (a*x^2+b*u^2)*(a*y^2+b*v^2)-(a*x*y+b*u*v)^2 = a*b*(x*v-y*u)^2 := by ring

theorem band_positive (a b x y : ℝ) (ha : 0≤a) : 0≤a*(x+b*y)^2 :=
  mul_nonneg ha (sq_nonneg _)

open Finset

theorem mixture {ι : Type*} (s : Finset ι) (p w : ι → ℝ)
    (hp : ∀ i ∈ s, 0≤p i) (hw : ∀ i ∈ s, w i≤0) :
    ∑ i ∈ s, p i*w i ≤ 0 :=
  sum_nonpos fun i hi => mul_nonpos_of_nonneg_of_nonpos (hp i hi) (hw i hi)

theorem spectral_dual {ι κ : Type*} (s : Finset ι) (t : Finset κ) (p : ι → ℝ)
    (a : ι → κ → ℝ) (h : κ → ℝ) (hp : ∀ i ∈ s, 0≤p i)
    (ha : ∀ i ∈ s, ∑ j ∈ t, h j*a i j ≤ 0) :
    ∑ j ∈ t, h j*(∑ i ∈ s, p i*a i j) ≤ 0 := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  apply sum_nonpos
  intro i hi
  simp_rw [mul_left_comm (h _) (p i)]
  rw [← Finset.mul_sum]
  exact mul_nonpos_of_nonneg_of_nonpos (hp i hi) (ha i hi)

theorem error_box {κ : Type*} (t : Finset κ) (h a b : κ → ℝ) (r : ℝ)
    (he : ∀ j ∈ t, |a j-b j|≤r) :
    (∑ j ∈ t, h j*a j)-(∑ j ∈ t, h j*b j) ≤ (∑ j ∈ t, |h j|)*r := by
  rw [← sum_sub_distrib, Finset.sum_mul]
  apply sum_le_sum
  intro i hi
  rw [← mul_sub]
  exact (le_abs_self _).trans (by rw [abs_mul]; exact mul_le_mul_of_nonneg_left (he i hi) (abs_nonneg _))

theorem excluded (prediction measurement budget : ℝ) (hp : prediction ≤ 0)
    (he : measurement-prediction≤budget) (hm : budget<measurement) : False := by linarith

theorem stable_column {κ : Type*} (t : Finset κ) (h a b : κ → ℝ) (r : ℝ)
    (hn : ∑ j ∈ t, |h j|=1) (he : ∀ j ∈ t, |a j-b j|≤r)
    (hb : ∑ j ∈ t, h j*b j ≤ -r) :
    ∑ j ∈ t, h j*a j ≤ 0 := by
  have e := error_box t h a b r he
  rw [hn,one_mul] at e
  linarith

theorem one_history {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (a : ι → κ → ℝ) (h y : κ → ℝ) (r : ℝ)
    (hn : ∑ j ∈ t, |h j| = 1)
    (hc : ∀ i ∈ s, ∑ j ∈ t, h j*a i j ≤ 0)
    (hy : r < ∑ j ∈ t, h j*y j) :
    ¬ ∃ p : ι → ℝ, (∀ i ∈ s, 0≤p i) ∧
      ∀ j ∈ t, |y j - ∑ i ∈ s, p i*a i j| ≤ r := by
  rintro ⟨p,hp,hfit⟩
  have hpred := spectral_dual s t p a h hp hc
  have he := error_box t h y (fun j => ∑ i ∈ s, p i*a i j) r hfit
  rw [hn,one_mul] at he
  exact excluded _ _ _ hpred he hy

theorem extra_signal (y prediction extra radius : ℝ)
    (hp : prediction≤0) (he : |y-(prediction+extra)|≤radius) :
    y-radius ≤ extra := by
  linarith [(abs_le.mp he).2]

end Departure

#print axioms Departure.unit_record
#print axioms Departure.rest_constraint
#print axioms Departure.response_unique
#print axioms Departure.damping
#print axioms Departure.equal_drag
#print axioms Departure.source_shift
#print axioms Departure.column_one
#print axioms Departure.column_two
#print axioms Departure.radial_second
#print axioms Departure.angle_invariant
#print axioms Departure.one_mode_rank
#print axioms Departure.two_mode_area
#print axioms Departure.band_positive
#print axioms Departure.mixture
#print axioms Departure.spectral_dual
#print axioms Departure.error_box
#print axioms Departure.excluded
#print axioms Departure.stable_column
#print axioms Departure.one_history
#print axioms Departure.extra_signal
