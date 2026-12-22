import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Response

theorem nonlinear (g u h b v p c : ℝ) :
    (h-g)*v*p + u*((h-g)*c-b*(h^2-g^2)*p)
    = (h-g)*(p*(v-b*(h+g)*u)+u*c) := by ring

theorem expansion (g u h b v p c : ℝ) :
    (h-g)*(p*(v-b*(h+g)*u)+u*c)
    = (h-g)*(p*(v-2*b*g*u)+u*c)-b*(h-g)^2*p*u := by ring

theorem outside (a b c d : ℝ) (ha : a ≤ 151/100) (hb : b ≤ 101/100)
    (hc : c ≤ 1/4) (hd : d ≤ b+c) : d < 3-a := by linarith

theorem gain (m x e : ℝ) (hx : x ≠ 0) (h : |m-x| ≤ |x| * e) :
    |m/x-1| ≤ e := by
  rw [show m/x-1=(m-x)/x by field_simp, abs_div]
  rw [div_le_iff₀ (abs_pos.mpr hx)]
  linarith

theorem clock_floor (a b d C r : ℝ) (hc : 0 < C) (hr : 0 < r)
    (h : 1 ≤ C*d) (g : r*(a+b)=d^2) :
    1/(2*r*C^2) ≤ max a b := by
  have h₁ : 1 ≤ (C*d)^2 := by nlinarith
  have h₂ : a+b ≤ 2*max a b := by linarith [le_max_left a b,le_max_right a b]
  rw [show (C*d)^2 = C^2*(r*(a+b)) by rw [g];ring] at h₁
  rw [div_le_iff₀ (by positivity : 0 < 2*r*C^2)]
  nlinarith [mul_le_mul_of_nonneg_left h₂ (show 0 ≤ r*C^2 by positivity)]

theorem moment (n d h e : ℝ)
    (h₀ : e ≤ 2*(n*h+n^2*d^2/2)+(n*d)^2) :
    e ≤ 2*(n*h+n^2*d^2) := by linarith

theorem clock_clearance (T H v : ℝ) (hh : 0 < H)
    (hx : T*H ≤ v) : T ≤ v/H := by
  exact (le_div_iff₀ hh).mpr hx

#print axioms nonlinear
#print axioms expansion
#print axioms outside
#print axioms gain
#print axioms clock_floor
#print axioms moment
#print axioms clock_clearance

end Response
