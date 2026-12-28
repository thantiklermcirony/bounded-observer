import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Deadline318
noncomputable section

def filter (u η : ℝ) : ℝ := u^7/(u^2+η^2)^4

theorem static_excess (g C : ℝ) :
    (-4+2*g)-g*C-(-4)=g*(2-C) := by ring

theorem high (u η : ℝ) (h : 0 < η) (hh : η ≤ u) :
    1/(16*u) ≤ filter u η := by
  have hu : 0 < u := by linarith
  have h₁ := pow_le_pow_left₀ (show 0 ≤ u^2+η^2 by positivity)
    (show u^2+η^2 ≤ 2*u^2 by nlinarith) 4
  unfold filter
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

theorem domination (u η ω : ℝ) (hu : 0 < u) (hw : 0 < ω) (hh : ω ≤ η) :
    filter u η / 2 ≤ 1/(ω+u) := by
  have hp : 0 < η := by linarith
  have h₁ := pow_le_pow_left₀ (sq_nonneg u)
      (show u^2 ≤ u^2+η^2 by nlinarith) 3
  have h₂ : u*(ω+u) ≤ 2*(u^2+η^2) := by
    nlinarith [sq_nonneg (u-η)]
  have h₃ := mul_le_mul h₁ h₂ (show 0 ≤ u*(ω+u) by positivity)
    (show 0 ≤ (u^2+η^2)^3 by positivity)
  unfold filter
  field_simp
  linarith

theorem phase (x y : ℝ) (hu : x^2+y^2=1) :
    ((1-x)^2+y^2)^2=4*(1-x)^2 := by
  have hm : (1-x)^2+y^2=2*(1-x) := by linarith
  rw [hm]
  ring

theorem second_difference (x y z e : ℝ) (hz : 0 ≤ z) (h : |x-2*y+z| ≤ e) :
    x/2-e/2 ≤ y := by linarith [(abs_le.mp h).2]

theorem shell_count (j : ℝ) (hj : 1 ≤ j) :
    56*j^3 ≤ (4*j+1)^3-(2*j-1)^3 := by
  nlinarith [sq_nonneg j]

theorem average (a x e : ℝ)
    (h : (2/3)*a - 2*x ≤ 4*16*e) : a/3-32*e ≤ x := by linarith

theorem rate (r p : ℝ) (hp : 0 < p) :
    (1/4:ℝ)*(56*r^3/(2*p)^3)*(2*r/p)=7*r^4/(2*p^4) := by
  field_simp
  ring

theorem band_bound (r p mass x e β : ℝ) (hr : 0 < r) (hp : 0 < p)
    (ha : mass ≤ 32*x)
    (hb : 7*r^4/(2*p^4)*(x/3-32*e) ≤ β) :
    mass ≤ 32*(6*p^4/7*β/r^4+96*e) := by
  have h₀ : x/3-32*e ≤ β/(7*r^4/(2*p^4)) := by
    rw [le_div_iff₀ (by positivity)]
    linarith
  have he : β/(7*r^4/(2*p^4))=2*p^4*β/(7*r^4) := by
    field_simp
  rw [he] at h₀
  have h₁ : 6*p^4/7*β/r^4=3*(2*p^4*β/(7*r^4)) := by ring
  rw [h₁]
  linarith

theorem step_bound {ι : Type*} [Fintype ι] (m c high : ι → ℝ) (z : ℝ)
    (hm : ∀ i, 0 ≤ m i) (h : ∀ i, c i ≤ z/2 + 2*high i) :
    ∑ i, m i*c i ≤ z/2*(∑ i, m i) + 2*∑ i, m i*high i := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  nlinarith [mul_le_mul_of_nonneg_left (h i) (hm i)]

theorem remaining (response z C m c : ℝ) (hc : c ≤ response)
    (hs : response ≤ z/2*C+2*m) (hz : z/2*C ≤ c/2) : c/4 ≤ m := by linarith

theorem ramp_cost (a b c : ℝ) (hc : c ≤ a+b) :
    c/2 ≤ a ∨ c/2 ≤ b := by
  rcases le_total a b with h|h
  · right; linarith
  · left; linarith

theorem weight_limit (M a C D band tail : ℝ)
    (h : M ≤ a*C/2 + D*band/2 + tail) (ε : ℝ)
    (ha : a*C ≤ 2*ε/3) (hb : D*band ≤ 2*ε/3) (ht : tail ≤ ε/3) :
    M ≤ ε := by linarith

end

#print axioms static_excess
#print axioms high
#print axioms domination
#print axioms phase
#print axioms second_difference
#print axioms shell_count
#print axioms average
#print axioms rate
#print axioms band_bound
#print axioms step_bound
#print axioms remaining
#print axioms ramp_cost
#print axioms weight_limit

end Deadline318
