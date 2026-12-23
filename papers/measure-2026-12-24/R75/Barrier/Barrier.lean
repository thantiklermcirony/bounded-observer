import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Basic.Complex.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace MetricBarrier
open Complex Finset

section
variable {V : Type*} [AddCommGroup V] [Module ℂ V]
variable (A B : V →ₗ[ℂ] V)

noncomputable def bracket : V →ₗ[ℂ] V := A.comp B - B.comp A

theorem commonEigen (v : V) (a b : ℂ) (ha : A v = a • v) (hb : B v = b • v) :
    bracket A B v = 0 := by
  simp only [bracket, LinearMap.sub_apply, LinearMap.comp_apply, hb,ha,map_smul,smul_smul]
  rw [mul_comm, sub_self]

theorem propagate (v : V) (a : ℂ) (ha : A v = a • v) (hb : B v = 0) :
    bracket A B v = 0 := by
  apply commonEigen A B v a 0 ha
  simpa using hb

theorem noEigen (v : V) (a b : ℂ) (ha : A v = a • v) (hb : B v = b • v)
    (h : bracket A (bracket A B) = B) : B v = 0 := by
  have hc := propagate A (bracket A B) v a ha (commonEigen A B v a b ha hb)
  rwa [h] at hc

theorem splitFrequency (w : ℂ) (h : bracket A (bracket A B) = w^2 • B) :
    bracket A ((w • B) + bracket A B) = w • ((w • B) + bracket A B) := by
  ext v
  have h1 : bracket A (bracket A B) v = w^2 • B v := by rw [h]; rfl
  have h2 : bracket A (w • B + bracket A B) v =
      w • bracket A B v + bracket A (bracket A B) v := by
    simp only [bracket, LinearMap.sub_apply, LinearMap.comp_apply, LinearMap.add_apply,
      LinearMap.smul_apply,map_add,map_smul,smul_sub]
    abel
  rw [h2,h1]
  simp only [LinearMap.smul_apply, LinearMap.add_apply,smul_add,smul_smul,pow_two,add_comm]

end

noncomputable def oriented (u v z : ℂ) := ((u+v)-I*(u-v))*z/2

theorem rising (p : ℂ) : oriented 1 (-1) p = -I*p := by
  unfold oriented
  ring

theorem falling (p : ℂ) : oriented (-1) 1 p = I*p := by
  unfold oriented
  ring

theorem idle (p z : ℂ) : oriented z z p = z*p := by
  unfold oriented
  ring

theorem bothSides (u v p : ℂ) : oriented (-u) (-v) p = -oriented u v p := by
  unfold oriented
  ring

theorem retainedHop (p : ℂ) : oriented 1 (-1) (oriented (-1) 1 p) = p := by
  rw [rising,falling,← mul_assoc,neg_mul,Complex.I_mul_I]
  simp

theorem matchedSign (u v p : ℂ) (h : u+v=0) : (u+v)*p/2 = 0 := by
  rw [h,zero_mul,zero_div]

theorem balancedPairs (n m : ℝ) (hn : n=2*m) :
    m*(n-m)=m^2 := by rw [hn]; ring

theorem edgeWeight (j m : ℝ) (hm : m ≠ 0) :
    j*(2*m-j)/m^2 = 1-((j-m)/m)^2 := by
  field_simp
  ring

theorem filterAverage (t x : ℝ) :
    ((t+x)^2+(t-x)^2)/2 = t^2+x^2 := by ring

theorem varianceCenter (x m g : ℝ) :
    (x-g)^2 = (x-m)^2+2*(x-m)*(m-g)+(m-g)^2 := by ring

theorem twoBands (a b e f h : ℝ) (ha : a ≤ e+h*f) (hb : b ≤ e+h*f)
    (he : e ≤ f) : a+b ≤ 2*(1+h)*f := by
  linarith

theorem floorFromBudget {ι : Type} (s : Finset ι) (energy cost : ι → ℝ)
    (δ u : ℝ) (hδ : 0 ≤ δ) (hu : 0 < u)
    (h1 : 1 ≤ ∑ j ∈ s, energy j)
    (h2 : ∀ j ∈ s, energy j ≤ cost j * δ^2)
    (h3 : (∑ j ∈ s, cost j) * u^2 < 1) : u < δ := by
  have h := h1.trans (Finset.sum_le_sum h2)
  rw [← Finset.sum_mul] at h
  have hpos : 0 < ∑ j ∈ s, cost j := by
    by_contra! hn
    linarith [mul_nonpos_of_nonpos_of_nonneg hn (sq_nonneg δ)]
  by_contra! hc
  have hs : δ^2 ≤ u^2 := by nlinarith
  linarith [mul_le_mul_of_nonneg_left hs hpos.le]

theorem edgeFloor (x y : ℝ) (h : 19/1000 < x) (hu : x ≤ 36*y) :
    1/2000 < y := by linarith

theorem rankCost (m g s c err : ℝ) (hm : 0 < m) (hs : 0 < s) (hc : 0 < c)
    (h : 2*m^2*g*s*c ≤ 2*m*s*c*err) : m*g ≤ err := by
  apply le_of_mul_le_mul_left _ (show 0 < 2*m*s*c by positivity)
  linarith

theorem unitRise (m g T : ℝ) (h : g*T=Real.pi/2) :
    T*(m*g) = m*Real.pi/2 := by
  linear_combination m*h

end MetricBarrier

#print axioms MetricBarrier.commonEigen
#print axioms MetricBarrier.propagate
#print axioms MetricBarrier.noEigen
#print axioms MetricBarrier.splitFrequency
#print axioms MetricBarrier.rising
#print axioms MetricBarrier.falling
#print axioms MetricBarrier.idle
#print axioms MetricBarrier.bothSides
#print axioms MetricBarrier.retainedHop
#print axioms MetricBarrier.matchedSign
#print axioms MetricBarrier.balancedPairs
#print axioms MetricBarrier.edgeWeight
#print axioms MetricBarrier.filterAverage
#print axioms MetricBarrier.varianceCenter
#print axioms MetricBarrier.twoBands
#print axioms MetricBarrier.floorFromBudget
#print axioms MetricBarrier.edgeFloor
#print axioms MetricBarrier.rankCost
#print axioms MetricBarrier.unitRise
