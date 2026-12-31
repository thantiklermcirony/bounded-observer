import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! R469. Scalar consequences and algebra used in the written proof.
Fourier analysis, compactness and the topological degree are outside this file. -/
noncomputable section
namespace Landing469
open Real

def price : ℝ := 3 / (2 * π)

theorem critical_reciprocal : price * (2 * π / 3) = 1 := by
  have hp := pi_pos
  unfold price
  field_simp

theorem bubble_normalization :
    (12 * π ^ 2) / (2 * π)^3 = price := by
  have hp := pi_pos
  unfold price
  field_simp
  ring

theorem first_variation (tr : ℝ) :
    -192 * (π ^ 2 / 24) * tr / (2 * π)^3 = -tr / π := by
  have hp := pi_pos
  field_simp
  ring

theorem stereographic_unit (s : ℝ) :
    (s - 1)^2 + 4 * s = (1+s)^2 := by ring

theorem first_spectral_gap (d : ℝ) :
    (1 - d^2) / 6 + d^2 / 24 = 1/6 - d^2/8 := by ring

theorem projection_weight (x y d L : ℝ) (h : x + y = 1 - d^2)
    (g : L = x / 2 + y / 6) :
    y = 3/2 * (1 - d^2) - 3 * L := by linarith

theorem spatial_lower (d L : ℝ)
    (hd : d^2 ≤ (23/1000 : ℝ)^2) (hl : L^2 ≤ (53/100 : ℝ)^2) :
    65/100 < 3/2 * (1-d^2) - 3*L^2 := by linarith

theorem moment_lower (x y d m : ℝ)
    (hx : 806/1000 ≤ x) (hy : y ≤ 2237/1000) (hn : 0 ≤ d)
    (hd : d ≤ 23/1000) (h : 2*x-y*d ≤ 3*m) :
    52/100 < m := by
  nlinarith [mul_le_mul_of_nonneg_right hy hn]

theorem endpoint_exclusion (s d m p : ℝ)
    (hs : 0 < s) (hm : 52/100 ≤ m) (hp : 446/1000 ≤ p)
    (bound : 3*d^2/4 + p * s^2 * m^2 ≤ 99/1000 * s^2) :
    False := by
  have m2 : (52/100 : ℝ)^2 ≤ m^2 := by nlinarith
  have hpm : 120/1000 ≤ p*m^2 := by
    nlinarith [mul_le_mul_of_nonneg_right hp (sq_nonneg m)]
  nlinarith [mul_le_mul_of_nonneg_right hpm (sq_nonneg s), sq_nonneg d, sq_pos_of_pos hs]

theorem mean_nonvanishing (q a v : ℝ) (hq : 0 ≤ q) (h : q < 1)
    (var : v ≤ q^2) (length : a^2 + v = 1) : 0 < a^2 := by nlinarith

theorem low_tail (a b q : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : a + b < 1) (hq : q ≤ (a+b)^2) : q < 1 := by nlinarith

theorem full_average_margin (m b : ℝ) (hm : 99987/100000 ≤ m)
    (hb : 1/80 ≤ b) : 1/82 < m*b-(1-m) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hb)]

theorem finite_error (tail err : ℝ)
    (ht : tail ≤ 545/100000) (he : err ≤ 5/1000) :
    tail + err < 1/82 := by linarith

theorem sign_choice (x y z : ℝ) (hx : 0 < x) (hy : z ≤ y) (hz : 0 ≤ z) :
    0 < x+y-z ∧ 0 < x+y+z := by constructor <;> linarith

theorem hiding_at_equality (E c l a r : ℝ) (h : r < l*a) :
    E + c - l*a + r < E + c := by linarith

theorem separation_cost (E L : ℝ) (h : 4 ≤ E * (2*L))
    (hL : price * L = 1) (pos : 0 < L) : 2*price ≤ E := by
  apply le_of_mul_le_mul_right _ pos
  linarith

theorem angular_identity (A K L J x : ℝ) :
    (A + K*x)^2 + K^2*(1-x^2) + L^2 + J^2 + 2*L*J*x =
      A^2 + K^2 + L^2 + J^2 + 2*(A*K+L*J)*x := by ring

theorem pair_saving (ell : ℝ) (h : ell ≤ 13/4) :
    (60806/30603 : ℝ) + (640000/299940003)*ell < 1994/1000 := by linarith

theorem disjoint_block (m t : ℝ) (h : 0 ≤ m) (a : ℝ) (ht : 0 ≤ t)
    (ha : t/2 ≤ a) : m^3 * t^2 / 8 ≤ m^3*a^2/2 := by
  have e : t^2/4 ≤ a^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left e (pow_nonneg h 3)]

/- Polynomial check of the two-scale calculation. D = 1-t² is cleared.
   Each triple stores the coefficients of 1, s and s² before integration. -/
abbrev Vec := ℝ × ℝ × ℝ × ℝ
abbrev Block := Vec × Vec × Vec

def inner3 (x y : Vec) : ℝ :=
  3*(x.1*y.1 + x.2.1*y.2.1 + x.2.2.1*y.2.2.1 + x.2.2.2*y.2.2.2)
  - (x.1*y.2.1 + x.2.1*y.1 + x.2.2.1*y.2.2.2 + x.2.2.2*y.2.2.1)

def block (a d l j u : ℝ) : Block :=
  ((d,3*d,0,0), (d*a,3*a*d,l,j), (u,a^2*d,a*l,a*j))

def slow (t : ℝ) : Block :=
  block t (4*t) (4*t^2) (-2*t*(1-t^2)+4*t) (-2*t^2*(1-t^2)+4*t^2)

def fast (t : ℝ) : Block :=
  block 1 (-4*t) (-2*(1-t^2)-4*t^2) (-4*t) (-2*(1-t^2)-4*t^2)

def integrated (p q : Block) (r : ℝ) : ℝ :=
  r^3*(inner3 p.1 q.2.1 + inner3 p.2.1 q.1) +
  r^2*(inner3 p.1 q.2.2 + inner3 p.2.1 q.2.1 + inner3 p.2.2 q.1) +
  2*r*(inner3 p.2.1 q.2.2 + inner3 p.2.2 q.2.1) +
  6*inner3 p.2.2 q.2.2

theorem log_coefficients (t : ℝ) :
    inner3 (slow t).1 (slow t).1 = 384*t^2 ∧
    inner3 (fast t).1 (fast t).1 = 384*t^2 ∧
    inner3 (slow t).1 (fast t).1 = -384*t^2 := by
  unfold inner3 slow fast block
  constructor
  · ring
  constructor <;> ring

set_option maxHeartbeats 2000000 in
theorem double_map_polynomial (t : ℝ) :
    integrated (slow t) (slow t) (2*t) * (1+t)^4 +
    integrated (fast t) (fast t) 2 * t^4*(1+t)^4 +
    2 * integrated (fast t) (slow t) (1+t) * (2*t)^4 =
    6 * (1-t^2)^2 * (6*(1+t)^2-4*t) * (2*t)^4 * (1+t)^2 := by
  unfold integrated inner3 slow fast block
  ring

/- R469 finite decision rule. Inputs are the estimates proved in Device.md. -/
theorem device_envelope (B low rem : ℝ) (hB : B ≤ 8/10) (hl : 741/1000 ≤ low)
    (hr : rem + low ≤ B) : rem ≤ 59/1000 := by linarith

theorem device_path (d : ℝ) (h : d^2 ≤ (257/100 : ℝ)*(59/1000)) :
    3*(7/50) + 12/100 + d < (93/100 : ℝ) := by nlinarith

theorem device_margin (b m : ℝ) (hb : 0 ≤ b) (hm : 947/1000 ≤ m)
    (h : 1 - (93/100 : ℝ)^2 ≤ b^2) : 29/100 < m*b-(1-m) := by
  have h1 : 367/1000 ≤ b := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr h1)]

theorem device_tail (d w r : ℝ) (hd : d ≤ 59/1000) (hw : w ≤ 114/10)
    (hn : 0 ≤ w) (hr : r^2 ≤ d*w) : 15/100 + r < 971/1000 := by
  nlinarith [mul_le_mul_of_nonneg_right hd hn]

theorem weighted_array_error (e : ℝ) (he : 0 ≤ e) (h : e ≤ 1/50000) :
    (793/1000 : ℝ) + 8*e + 111^3*e^2 < 794/1000 := by
  nlinarith [mul_le_mul_of_nonneg_left h he]

end Landing469

#print axioms Landing469.critical_reciprocal
#print axioms Landing469.bubble_normalization
#print axioms Landing469.first_variation
#print axioms Landing469.stereographic_unit
#print axioms Landing469.first_spectral_gap
#print axioms Landing469.projection_weight
#print axioms Landing469.spatial_lower
#print axioms Landing469.moment_lower
#print axioms Landing469.endpoint_exclusion
#print axioms Landing469.mean_nonvanishing
#print axioms Landing469.low_tail
#print axioms Landing469.full_average_margin
#print axioms Landing469.finite_error
#print axioms Landing469.sign_choice
#print axioms Landing469.hiding_at_equality
#print axioms Landing469.separation_cost
#print axioms Landing469.angular_identity
#print axioms Landing469.pair_saving
#print axioms Landing469.disjoint_block
#print axioms Landing469.log_coefficients
#print axioms Landing469.double_map_polynomial
#print axioms Landing469.device_envelope
#print axioms Landing469.device_path
#print axioms Landing469.device_margin
#print axioms Landing469.device_tail
#print axioms Landing469.weighted_array_error
