import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/- Stress from a universal conformal metric and a moving compressible body.
   The field and energy reductions are written in MetricBody and TwoShell. -/
namespace MetricBody

theorem bag_trace (b z : ℝ) : -(b+3*b*z) + 3*(b*z-b) = -4*b := by ring

theorem conformal_weight (p j n : ℝ) (hp : p ≠ 0) (hj : j ≠ 0) :
    p^4*j*(n/(p*j))^4 = n^4/j^3 := by field_simp

theorem determinant_cancel (a d e v : ℝ) :
    a*(1+d+e)+3*a*(1-d/3-e/3+2*d^2/9-2*v/3)
    = 4*a+2*a*d^2/3-2*a*v := by ring

theorem angular_identity (a b d t : ℝ) (ha : 0 < a) :
    a*d^2+2*b*d*t + b^2/a*t^2 = (a*d+b*t)^2/a := by
  have h : a ≠ 0 := ne_of_gt ha
  field_simp
  ring

theorem radial_ground (r h hp v vp c : ℝ) (hh : h ≠ 0) :
    r^2*vp^2 + c*v^2 =
    r^2*(vp-hp/h*v)^2 + 2*r^2*(hp/h)*v*vp + (c-r^2*(hp/h)^2)*v^2 := by
  field_simp
  ring

theorem spring_square (d k y m : ℝ) :
    d^2/6 - 2*k*d*y + m*y^2 = (d-6*k*y)^2/6 + (m-6*k^2)*y^2 := by ring

theorem spring_margin (k m d y : ℝ) (hk : k^2 ≤ 1/4) (hm : 38 ≤ m) :
    36*y^2 ≤ d^2/6 - 2*k*d*y + m*y^2 := by
  rw [spring_square]
  nlinarith [mul_nonneg (show 0 ≤ m-6*k^2-36 by linarith) (sq_nonneg y),
    sq_nonneg (d-6*k*y)]

theorem surface_control (g x y f d : ℝ) (hg : 0 ≤ g) (ht : g ≤ 1/100)
    (hx : x^2 ≤ d^2/3) (hy : y^2 ≤ f^2) :
    99/100*f^2 + d^2/4 ≤ f^2 + d^2/3 + 2*g*x*y := by
  have b : 0 ≤ g*(x+y)^2 := mul_nonneg hg (sq_nonneg _)
  nlinarith [mul_le_mul_of_nonneg_left hx hg,mul_le_mul_of_nonneg_left hy hg,
    mul_le_mul_of_nonneg_right ht (sq_nonneg d),mul_le_mul_of_nonneg_right ht (sq_nonneg f)]

theorem sound_cone (d k y m p : ℝ) (hp : p = -d/2+k*y)
    (hm : 2*k^2 ≤ m) :
    2*p^2 ≤ d^2/2 - 2*k*d*y + m*y^2 := by
  rw [hp]
  nlinarith [mul_le_mul_of_nonneg_right hm (sq_nonneg y)]

theorem flat_pressure (d p k y : ℝ) (h : k*y = p+d/2) :
    -d/2+k*y = p := by linarith

theorem oscillator_mode (d k m w y : ℝ) (h : m*y = w*y + k*d) :
    -m*y+k*d= -w*y := by linarith

theorem trace_response (d p k y : ℝ) (h : k*y = p+d/2) :
    -3*(d/6-k*y) = d+3*p := by linarith

theorem cone_source (p d : ℝ) : (3*p+d)-(p+d)=2*p := by ring

theorem sign_obstruction (g z k e : ℝ) (hg : g > 0)
    (hp : g*k = z) (hm : g*k = -z) (he : e = k^2) :
    z = 0 ∧ e = 0 := by
  have hz : z = 0 := by linarith
  have hk : k = 0 := (mul_eq_zero.mp (hp.trans hz)).resolve_left (ne_of_gt hg)
  exact ⟨hz,by rw [he,hk]; norm_num⟩

theorem radial_norm (r x d : ℝ) (hr' : r ≤ 1)
    (hx : 3*x^2 ≤ r*d^2) : x^2 ≤ d^2/3 := by
  nlinarith [mul_le_mul_of_nonneg_right hr' (sq_nonneg d)]

theorem residual_to_readout (tau e w : ℝ)
    (ht : tau=5/4) (he : e ≤ (2+tau)/10000)
    (hw : w ≤ tau*e) : w < 1/1000 := by
  rw [ht] at he hw
  linarith

theorem accumulated_phase (s p a : ℝ)
    (hp : 81/100 < p) (ha : a < 1/1000)
    (hs : p-a ≤ s) : 4/5 < s := by linarith

theorem radiation_noise (v n b : ℝ)
    (hn : n^2 ≤ 1347/1000) (hb : b^2 ≤ 389/9900)
    (hv : 2*v ≤ (5/4)^2*n*b) : v < 18/100 := by
  have h := mul_le_mul_of_nonneg_right hn (sq_nonneg b)
  have t : (n*b)^2 ≤ (1347/1000)*(389/9900) := by nlinarith
  nlinarith

theorem binary_score (s d : ℝ) (hs : 90/100 < s)
    (hd : 5/6 < d) : 75/100 < s*d := by nlinarith

theorem error_margins (s b : ℝ) (hs : 75/100 < s)
    (hb : b ≤ 3/100) : b + 345/1000 ≤ 3/8 ∧ 3/8 + 345/1000 < s-b := by
  constructor <;> linarith

theorem count_gate (k : ℕ) :
    (3:ℤ)*256 ≤ 8*(2*(k:ℤ)-256) ↔ 176 ≤ k := by omega

theorem fixed_profile (a b c : ℝ) (hc : c < 1)
    (h : |a-b| ≤ c*|a-b|) : a = b := by
  by_contra hn
  have hp := abs_pos.mpr (sub_ne_zero.mpr hn)
  nlinarith

theorem trace_independence (b x p q : ℝ)
    (hp : p = b+x/3) (hq : q = x-3*p) : q = -3*b := by linarith

theorem hydrostatic (w h r : ℝ) (h1 : w = 1 + 4*h)
    (hr : r = 1 + 3*h) : r+h=w := by linarith

end MetricBody
