import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Flow

/- A slice with momentum. Here h is conformal, j is the weight sum. -/
theorem compensation (a b c u v w : ℝ) (hc : c≠0) :
    a*(u+w)+b*(v+w)+c*(w-(a*u+b*v)/c)=(a+b+c)*w := by
  field_simp; ring

theorem common_loading (a b c zp zc zn z : ℝ)
    (h : a*zp+b*zc+c*zn=(a+b+c)*z) :
    a*(zp-z)+b*(zc-z)+c*(zn-z)=0 := by linarith

theorem constraint (k j h z v p : ℝ)
    (hp : (2*k+3*j)*p= -3*j*(z+h*v)) :
    2*k*p+3*j*(p+z)+3*h*j*v=0 := by linarith

theorem potential_unique (k j a p q : ℝ) (hk : 0<k) (hj : 0<j)
    (hp : (2*k+3*j)*p=a) (hq : (2*k+3*j)*q=a) : p=q :=
  mul_left_cancel₀ (show 2*k+3*j≠0 by linarith) (hp.trans hq.symm)

theorem weighted_cost (a b c u v w m : ℝ)
    (hm : a*u+b*v+c*w=(a+b+c)*m) :
    a*(u-m)^2+b*(v-m)^2+c*(w-m)^2=
    a*u^2+b*v^2+c*w^2-(a+b+c)*m^2 := by
  linear_combination -2*m*hm

theorem pair_cost (a b c u v w : ℝ) :
    (a+b+c)*(a*u^2+b*v^2+c*w^2)-(a*u+b*v+c*w)^2 =
    a*b*(u-v)^2+a*c*(u-w)^2+b*c*(v-w)^2 := by ring

theorem counterflow_positive (a b c u v w : ℝ)
    (ha : 0<a) (hb : 0≤b) (hc : 0≤c) (hu : u≠0) :
    0<a*u^2+b*v^2+c*w^2 := by
  have h := mul_pos ha (sq_pos_of_ne_zero hu)
  linarith [mul_nonneg hb (sq_nonneg v),mul_nonneg hc (sq_nonneg w)]

/- Positive measures of changes. -/
theorem invisible_split (a b d u v : ℝ) (hb : b≠0) :
    a*(u+d)+b*(v-a*d/b)=a*u+b*v := by
  field_simp; ring

theorem signed_power (u v z t : ℝ) :
    (u*z+v*t)^2=u^2*z^2+2*u*v*z*t+v^2*t^2 := by ring

theorem signed_cross (u v x y z t : ℝ) :
    (u*z+v*t)*(x*z+y*t) = u*x*z^2+(u*y+v*x)*z*t+v*y*t^2 := by ring

theorem changed_power (r d : ℝ) :
    (r+d)^2-r^2=2*r*d+d^2 := by ring

open Finset

theorem signed_bound {ι : Type*} (s : Finset ι) (p f : ι → ℝ) (A : ℝ)
    (he : ∀ i ∈ s, |f i| ≤ A) :
    ∑ i ∈ s, p i*f i ≤ (∑ i ∈ s, |p i|)*A := by
  rw [Finset.sum_mul]
  apply sum_le_sum
  intro i hi
  exact (le_abs_self _).trans (by rw [abs_mul]; exact mul_le_mul_of_nonneg_left (he i hi) (abs_nonneg _))

theorem cost_squared {ι : Type*} (s : Finset ι) (p : ι → ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, |p i*p j|) = (∑ i ∈ s, |p i|)^2 := by
  simp_rw [abs_mul]
  rw [pow_two, Finset.sum_mul]
  simp_rw [Finset.mul_sum]

theorem double_bound {ι : Type*} (s : Finset ι) (p : ι → ℝ) (f : ι → ι → ℝ)
    (D : ℝ) (hf : ∀ i ∈ s, ∀ j ∈ s, |f i j|≤D) :
    (∑ i ∈ s, ∑ j ∈ s, p i*p j*f i j) ≤ (∑ i ∈ s, |p i|)^2 * D := by
  rw [← cost_squared, Finset.sum_mul]
  exact sum_le_sum fun i hi => signed_bound s (fun j => p i*p j) (f i) D (hf i hi)

theorem filtered_score {ι : Type*} (s : Finset ι) (p a : ι → ℝ) (d : ι → ι → ℝ)
    (A D L J J₀ : ℝ) (ha : ∀ i ∈ s, |a i|≤A) (hd : ∀ i ∈ s, ∀ j ∈ s, |d i j|≤D)
    (hl : L = ∑ i ∈ s, |p i|)
    (hj : J = J₀ + 2*(∑ i ∈ s, p i*a i) + ∑ i ∈ s, ∑ j ∈ s, p i*p j*d i j) :
    J ≤ J₀ + 2*A*L + D*L^2 := by
  rw [hl,hj]
  linarith only [signed_bound s p a A ha,double_bound s p d D hd]

theorem necessary_cost (A D L L₀ target : ℝ)
    (ha : 0≤A) (hd : 0≤D) (hl : 0≤L) (ht : target≤2*A*L+D*L^2)
    (hb : 2*A*L₀+D*L₀^2<target) : L₀<L := by
  by_contra! h
  have hk : L^2≤L₀^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_left h ha, mul_le_mul_of_nonneg_left hk hd]

theorem knot_bound (g actual A e : ℝ) (hk : |g|≤A) (he : |actual-g|≤e) :
    |actual|≤A+e := by
  rw [abs_le]
  exact ⟨by linarith [(abs_le.mp hk).1,(abs_le.mp he).1],
         by linarith [(abs_le.mp hk).2,(abs_le.mp he).2]⟩

/- Squared three-scale statistic. -/
theorem tilt_free (a b c x y z : ℝ) (ha : a≠0) (hc : c≠0) (hx : x≠0)
    (hz : z≠0) (h : b^2=a*c) :
    (b*y)^2/(a*x*(c*z)) = y^2/(x*z) := by
  rw [mul_pow,h]
  field_simp

theorem three_scale (a b c : ℝ) (h : b^2=a*c) : (b*b)^2=a^2*c^2 := by
  rw [mul_pow,h]; ring

theorem shape_bound (x y z l u : ℝ) (hl : 0<l) (hx : l≤x) (hy : l≤y)
    (hz : l≤z) (hx' : x≤u) (hy' : y≤u) (hz' : z≤u) :
    l^2/u^2≤y^2/(x*z) ∧ y^2/(x*z)≤u^2/l^2 := by
  have hh := mul_pos (hl.trans_le hx) (hl.trans_le hz)
  have hu := hl.trans_le (hy.trans hy')
  have he : l^2 ≤ x*z := by
    rw [sq]
    exact mul_le_mul hx hz hl.le (hl.trans_le hx).le
  have hf : x*z ≤ u^2 := by
    rw [sq]
    exact mul_le_mul hx' hz' (hl.trans_le hz).le hu.le
  constructor
  · rw [div_le_div_iff₀ (sq_pos_of_pos hu) hh]
    exact mul_le_mul (by nlinarith : l^2≤y^2) hf hh.le (sq_nonneg y)
  · rw [div_le_div_iff₀ hh (sq_pos_of_pos hl)]
    exact mul_le_mul (by nlinarith : y^2≤u^2) he (sq_nonneg l) (sq_nonneg u)

theorem separated (a b l u x : ℝ) (hl : 0<l) (hu : 0<u)
    (ha : x≤a*u/l) (hb : b*l/u≤x) (gap : a*u^2 < b*l^2) : False := by
  have hh := (div_le_div_iff₀ hu hl).mp (hb.trans ha)
  nlinarith

end Flow

#print axioms Flow.compensation
#print axioms Flow.common_loading
#print axioms Flow.constraint
#print axioms Flow.potential_unique
#print axioms Flow.weighted_cost
#print axioms Flow.pair_cost
#print axioms Flow.counterflow_positive
#print axioms Flow.invisible_split
#print axioms Flow.signed_power
#print axioms Flow.signed_cross
#print axioms Flow.changed_power
#print axioms Flow.signed_bound
#print axioms Flow.cost_squared
#print axioms Flow.double_bound
#print axioms Flow.filtered_score
#print axioms Flow.necessary_cost
#print axioms Flow.knot_bound
#print axioms Flow.tilt_free
#print axioms Flow.three_scale
#print axioms Flow.shape_bound
#print axioms Flow.separated
