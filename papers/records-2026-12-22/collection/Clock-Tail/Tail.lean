import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ClockTail

theorem pressure (K D U W : ℝ) :
    (4*D+6*U+3*W)/2 - (K+D+U+W) = D+2*U+W/2-K := by ring

theorem scaling (K D U W : ℝ) (hK : 0 ≤ K) (hD : 0 ≤ D) (hW : 0 ≤ W) :
    4*D+6*U+3*W ≤ 6*(K+D+U+W) := by linarith

theorem weight (p : ℝ) (hp : 0 ≤ p) :
    (1-2*((1+p)/(4+p))=(2-p)/(4+p)) ∧
    (4*((1+p)/(4+p))-1=3*p/(4+p)) := by
  have h : 0 < 4+p := by linarith
  constructor <;> field_simp <;> ring

theorem balanced (p : ℝ) (hp : 0 ≤ p) :
    (2-p)/(4+p) = 0 ↔ p = 2 := by
  have h : 0 < 4+p := by linarith
  rw [div_eq_iff h.ne']
  constructor <;> intro e <;> linarith

theorem midtime (l s t : ℝ) :
    4*l*((s+t)/2) - (1-2*l)*(s+t) = (4*l-1)*(s+t) := by ring

theorem light (E I s : ℝ) (he : 0 ≤ E) (hh : E ≤ 0.00758)
    (hi : 0.0696 ≤ I) (ht : s ≤ 7.5) :
    0.00138 ≤ I-(s+1.5)*E := by
  nlinarith [mul_le_mul_of_nonneg_right ht he]

theorem heavy (E I s : ℝ) (he : 0.00263 ≤ E) (hi : I ≤ 0.0195)
    (ht : 6.5 ≤ s) : I-(s+1.5)*E ≤ -0.00154 := by
  have h : 0 ≤ E := by linarith
  nlinarith [mul_le_mul_of_nonneg_right ht h]

theorem slope (E I s d : ℝ) :
    (I-(s+d+1.5)*E)-(I-(s+1.5)*E) = -d*E := by ring

theorem first_zero (E I : ℝ) (he : 0.00648 ≤ E) (hh : E ≤ 0.00758)
    (hi : 0.0696 ≤ I) (hu : I ≤ 0.0792) :
    7.6 < I/E-1.5 ∧ I/E-1.5 < 10.8 := by
  have h : 0 < E := by linarith
  constructor
  · rw [lt_sub_iff_add_lt, lt_div_iff₀ h]
    linarith
  · rw [sub_lt_iff_lt_add, div_lt_iff₀ h]
    linarith

theorem second_zero (E I : ℝ) (he : 0.00263 ≤ E) (hh : E ≤ 0.00282)
    (hi : 0.0175 ≤ I) (hu : I ≤ 0.0195) :
    4.7 < I/E-1.5 ∧ I/E-1.5 < 6 := by
  have h : 0 < E := by linarith
  constructor
  · rw [lt_sub_iff_add_lt, lt_div_iff₀ h]
    linarith
  · rw [sub_lt_iff_lt_add, div_lt_iff₀ h]
    linarith

theorem memory (w : ℝ) (h : 0 < w) (hp : w < 22/7) :
    0.00001 < 0.001*0.9^2/(8*w) := by
  rw [lt_div_iff₀ (by linarith : 0 < 8*w)]
  linarith

theorem residual (y j : ℝ) (h : |y-j| ≤ 0.0003) :
    (0.00138 ≤ j → 0.001 < y) ∧ (j ≤ -0.00154 → y < -0.001) := by
  rcases abs_le.mp h with ⟨a,b⟩
  constructor <;> intro x <;> linarith

#print axioms pressure
#print axioms scaling
#print axioms weight
#print axioms balanced
#print axioms midtime
#print axioms light
#print axioms heavy
#print axioms slope
#print axioms first_zero
#print axioms second_zero
#print axioms memory
#print axioms residual
end ClockTail

namespace ClockTail

theorem strain (x : ℝ) :
    6*x + 2*(2*x+1/3) = 0 ↔ x = -1/15 := by
  constructor <;> intro h <;> linarith

theorem constraint_eq (f h k : ℝ) (hu : h^2 = f^2-k) :
    6*k+6*h^2 = 6*f^2 := by linarith

theorem curved_conformal (f k z a : ℝ) (ha : a ≠ 0) :
    (f^2*(1-z)-k-f^2*z/a^4)+k = f^2*(1-z-z/a^4) := by
  field_simp
  ring

theorem corrected_sign (t e i eta : ℝ) :
    i-(t+1.5)*e+eta*e/6=i-(t+1.5-eta/6)*e := by ring

theorem exact_light (e i s : ℝ) (he : 0 ≤ e) (hu : e ≤ 0.00756551)
    (hi : 0.06970319 ≤ i) (hs : s ≤ 7.5) :
    0.00161360 ≤ i-(s+1.5)*e := by
  nlinarith [mul_le_mul_of_nonneg_right hs he]

theorem exact_heavy (e i s : ℝ) (he : 0.00263472 ≤ e)
    (hi : i ≤ 0.01942473) (hs : 6.5 ≤ s) :
    i-(s+1.5)*e ≤ -0.00165303 := by
  have h : 0 ≤ e := by linarith
  nlinarith [mul_le_mul_of_nonneg_right hs h]

#print axioms strain
#print axioms constraint_eq
#print axioms curved_conformal
#print axioms corrected_sign
#print axioms exact_light
#print axioms exact_heavy
end ClockTail
