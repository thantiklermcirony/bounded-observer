import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CausalArray

theorem chord {l x : ℝ} (lo : l ≤ x) (hi : x ≤ 1) :
    x^2 ≤ (1+l)*x-l := by nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]

theorem critical {l m v : ℝ} (a : v ≤ (1+l)*m-l) (b : m = 0)
    (c : 2*v-1 = 0) : l ≤ -1/2 := by rw [b,mul_zero] at a; linarith

theorem short_ratio {B t : ℝ} (hB : 1 ≤ B)
    (h : B*t ≤ 1/100) :
    (1.01:ℝ)*t^2/2 + 4*B*t^2*1.01^2/(1-4.04*B*t) ≤ 10*B*t^2 := by
  have hn : 0 ≤ B*t^2 := mul_nonneg (by linarith) (sq_nonneg _)
  have hx : 4*B*t^2*1.01^2/(1-4.04*B*t) ≤ 5*B*t^2 := by
    rw [div_le_iff₀ (by linarith : 0 < 1-4.04*B*t)]
    nlinarith [mul_le_mul_of_nonneg_right h hn]
  nlinarith [mul_le_mul_of_nonneg_right hB (sq_nonneg t)]

theorem clock_area (m g R h e l : ℝ) (hm : m ≠ 0) (hl : l ≠ 0) (hh : h ≠ 0) :
    1/(m*l)*(g*m*R*e^4/(h*l))=g*R*e^4/(h*l^2) := by field_simp

theorem local_product (m g R h e l B : ℝ) (hm : m ≠ 0) :
    1/(m*l)*B*(g*m*R*e^4/(h*l))^2=B*m*g^2*R^2*e^8/(h^2*l^3) := by
  by_cases hh : h = 0
  · simp [hh]
  by_cases hl : l = 0
  · simp [hl]
  field_simp

theorem phase_count (t N : ℝ) (h : N*t=2*Real.pi/3) :
    1+2*Real.cos (N*t)=0 := by
  rw [h, show 2*Real.pi/3=Real.pi-Real.pi/3 by ring,Real.cos_pi_sub,Real.cos_pi_div_three]
  norm_num

end CausalArray
#print axioms CausalArray.chord
#print axioms CausalArray.critical
#print axioms CausalArray.short_ratio
#print axioms CausalArray.clock_area
#print axioms CausalArray.local_product
#print axioms CausalArray.phase_count
