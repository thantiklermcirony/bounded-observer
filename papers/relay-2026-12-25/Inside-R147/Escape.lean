import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Escape
open MeasureTheory Filter

theorem pair (p c : ℝ) :
    p*(1+(2+c)/4) - p*((2+c)/4) = p ∧
    (2/3)*(p*(1+(2+c)/4)+p*((2+c)/4)) = (4/3)*p + (p/6)*2*c := by
  constructor <;> ring

theorem resolvent (g s r : ℝ) (h : r^2 = 4-s^2) :
    (s-g^2*s/2)^2+(g^2*r/2)^2 = (1-g^2)*s^2+g^4 := by
  linear_combination g^4/4 * h

theorem noExterior (s m g : ℝ) (hs : 2 ≤ |s|) (hm : |m| ≤ 1) (hg : g^2 ≤ 1) :
    s ≠ g^2*m := by
  intro e
  rw [e, abs_mul, abs_of_nonneg (sq_nonneg g)] at hs
  nlinarith [mul_le_mul_of_nonneg_left hm (sq_nonneg g)]

/-- The square-root numerator, after division by two, lies in [0,1]. -/
theorem pointwise (a u r : ℝ) (ha : 0 < a) (ha' : a ≤ 1) (hr : r ≤ 1) :
    a*(r/(1+a*u^2)) ≤ 1/(1+u^2) := by
  have h := mul_le_mul_of_nonneg_left hr (show 0 ≤ a*(1+u^2) by positivity)
  field_simp
  nlinarith

/-- Uniform L1 estimate for normalized distributions under a one-sided cap. -/
theorem cap {α : Type*} [MeasurableSpace α] {μ : Measure α}
    (f h : α → ℝ) (a : ℝ) (ha : 0 < a)
    (fi : Integrable f μ) (hi : Integrable h μ)
    (fn : ∫ x, f x ∂μ = 1) (hn : ∫ x, h x ∂μ = 1)
    (dom : ∀ x, a * f x ≤ h x) (pos : ∀ x, 0 ≤ h x) (ua : a ≤ 1) :
    a * (∫ x, |f x - h x| ∂μ) ≤ 2*(1-a) := by
  have step : ∀ x, a * |f x - h x| ≤ (h x - a * f x) + (1-a)*h x := by
    intro x
    rw [← abs_of_pos ha, ← abs_mul, abs_le]
    rw [abs_of_pos ha]
    constructor <;> nlinarith [dom x, mul_nonneg (sub_nonneg.mpr ua) (pos x)]
  have mono := integral_mono ((fi.sub hi).abs.const_mul a)
    ((hi.sub (fi.const_mul a)).add (hi.const_mul (1-a))) step
  change (∫ x, a * |f x - h x| ∂μ) ≤
    ∫ x, (h x - a*f x) + (1-a)*h x ∂μ at mono
  rw [integral_const_mul, integral_add (show Integrable (fun x => h x - a*f x) μ from hi.sub (fi.const_mul a)) (hi.const_mul (1-a)),
    integral_sub hi (fi.const_mul a), integral_const_mul, integral_const_mul, fn, hn] at mono
  linarith

/-- Loss bound after rescaling. Here u=q^3 and e bounds the approximation error. -/
theorem loss (m u e : ℝ) (hu : 0 ≤ u) (approx : |m| ≤ 1 - u/2 + e)
    (small : e ≤ u/4) : u/4 ≤ 1 - m^2 := by
  have h : |m| ≤ 1 - u/4 := by linarith
  have b := mul_le_mul_of_nonneg_left (show |m| ≤ 1 by linarith) (abs_nonneg m)
  rw [← sq, sq_abs, mul_one] at b
  linarith

theorem highCost (η v miss upper : ℝ)
    (hv : 0 < v) (low : miss ≤ 1/2) (ampl : v/4*(1-miss) ≤ upper)
    (covered : upper ≤ η) : v/16 < η := by nlinarith

/-- A probability cannot evade loss by mixing many different frequencies. -/
theorem aperture {α : Type*} [MeasurableSpace α] {μ : Measure α}
    [IsProbabilityMeasure μ] (m low : α → ℝ) (r : ℝ)
    (mi : Integrable (fun x => m x ^ 2) μ) (li : Integrable low μ)
    (lossAt : ∀ x, m x ^ 2 ≤ 1 - r*(1-low x)) :
    r*(1 - ∫ x, low x ∂μ) ≤ 1 - ∫ x, m x ^ 2 ∂μ := by
  have c : Integrable (fun _ : α => (1:ℝ)) μ := integrable_const 1
  have ci : Integrable (fun x => 1 - low x) μ := c.sub li
  have upper : Integrable (fun x => 1 - r*(1-low x)) μ := c.sub (ci.const_mul r)
  have a := integral_mono mi upper lossAt
  rw [integral_sub c (ci.const_mul r), integral_const_mul, integral_sub c li,
    integral_const] at a
  simp only [probReal_univ, one_smul] at a
  linarith

variable {C P : Type*} [AddCommGroup C] [AddCommGroup P]
variable (B : C → P → ℝ)
    (cluster : ∀ a b p q, B (a+b) (p+q) ≤ B a p + B b q)
include cluster in
theorem compare (a b : C) (p : P) :
    B a p ≤ B b p + B (a-b) 0 := by
  simpa using cluster b (a-b) p 0

include cluster in
theorem shared (a b : C) (p : P)
    (t : B (a-b) 0 = 0) (u : B (b-a) 0 = 0) : B a p = B b p := by
  have h := compare B cluster a b p
  have k := compare B cluster b a p
  rw [t,add_zero] at h
  rw [u,add_zero] at k
  exact le_antisymm h k

include cluster in
theorem line (a b : C) (p : P) (E F δ : ℝ)
    (above : B b p ≤ F) (approx : E ≤ B a p + δ) :
    E - F ≤ δ + B (a-b) 0 := by
  linarith [compare B cluster a b p]

theorem work (c δ net err bound : ℝ) (hc : 0 < c)
    (recover : c*δ - err ≤ net) (noWork : net ≤ bound) :
    δ ≤ (bound+err)/c := by
  rw [le_div_iff₀ hc]
  nlinarith

end Escape
#print axioms Escape.pair
#print axioms Escape.resolvent
#print axioms Escape.noExterior
#print axioms Escape.pointwise
#print axioms Escape.cap
#print axioms Escape.loss
#print axioms Escape.highCost
#print axioms Escape.aperture
#print axioms Escape.compare
#print axioms Escape.shared
#print axioms Escape.line
#print axioms Escape.work
