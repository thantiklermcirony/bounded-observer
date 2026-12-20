import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Conditional two-meter calculation. The field reduction and the
   assumptions on support and calibration are specified in Pair.md. -/
namespace TwoMeters
open Real

noncomputable def phasePolynomial (z : ℝ) :=
  89/70+z-2*z^2/3-2*z^3/3+z^4/8+31*z^5/96-5*z^6/32+z^7/48

theorem kernel_identity (z : ℝ) :
    3*(151/315-z^2/3+z^4/9-z^6/36+z^7/144)
      -3/2*(-2*z/3+4*z^3/9-z^5/6+7*z^6/144)
      +1/4*(-2/3+4*z^2/3-5*z^4/6+7*z^5/24) =
      phasePolynomial z := by
  unfold phasePolynomial
  ring

theorem phase_range (x : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1) :
    1.52 ≤ phasePolynomial ((2+x)/5) ∧ phasePolynomial ((2+x)/5) ≤ 1.54 := by
  let y := 1-x
  have hy : 0 ≤ y := sub_nonneg.mpr hx'
  constructor
  · apply sub_nonneg.mp
    have he : phasePolynomial ((2+x)/5) - 1.52 =
        26237/3281250*y^7+23009/234375*x*y^6+58327/156250*x^2*y^5+
        126131/187500*x^3*y^4+160537/250000*x^4*y^3+
        2388949/7500000*x^5*y^2+169979/2500000*x^6*y+8889/4375000*x^7 := by
      unfold phasePolynomial
      dsimp [y]
      ring
    rw [he]
    positivity
  · apply sub_nonneg.mp
    have he : 1.54 - phasePolynomial ((2+x)/5) =
        19694/1640625*y^7+19607/468750*x*y^6+3649/78125*x^2*y^5+
        5119/187500*x^3*y^4+14463/250000*x^4*y^3+
        761051/7500000*x^5*y^2+180021/2500000*x^6*y+78611/4375000*x^7 := by
      unfold phasePolynomial
      dsimp [y]
      ring
    rw [he]
    positivity

theorem sine_limit (d : ℝ) (lo : 1.52 ≤ d) (hi : d ≤ 1.54) :
    0.998 ≤ sin d := by
  let x := (π/2-d)/2
  have hx : |x| ≤ 0.028 := by
    apply abs_le.mpr
    dsimp [x]
    constructor <;> linarith [pi_gt_d2, pi_lt_d4]
  have hp : |x| ≤ 1 := by linarith
  have h := abs_le.mp (Real.sin_bound hp)
  have h' := abs_le.mp hx
  have h3 : |x^3| ≤ (0.028:ℝ)^3 := by
    rw [abs_pow]
    exact pow_le_pow_left₀ (abs_nonneg x) hx 3
  have h5 : |x|^5 ≤ (0.028:ℝ)^5 := pow_le_pow_left₀ (abs_nonneg x) hx 5
  have hb : |sin x| ≤ 0.029 := by
    apply abs_le.mpr
    constructor <;> linarith [abs_le.mp h3]
  have hc : sin x ^ 2 ≤ (0.029:ℝ)^2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) hb 2
  rw [← cos_pi_div_two_sub, show π/2 - d = 2*x by dsimp [x]; ring, cos_two_mul_eq_one_sub]
  linarith


theorem score_bound (d v : ℝ) (lo : 1.52 ≤ d) (hi : d ≤ 1.54)
    (hv : v ≤ 0.007) : 2.78 < 2*√2*exp (-2*v)*sin d := by
  have h : 1.414 ≤ √2 := by
    nlinarith [Real.sqrt_nonneg 2, Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]
  have he : 0.986 ≤ exp (-2*v) := by linarith [Real.add_one_le_exp (-2*v)]
  have hp := mul_le_mul (show 2*1.414 ≤ 2*√2 by linarith) he
    (by norm_num) (by positivity)
  linarith [mul_le_mul hp (sine_limit d lo hi) (by norm_num) (by positivity)]

theorem classical_bound (a b p q : ℝ) (ha : a^2 = 1) (hb : b^2 = 1)
    (hp : p^2 = 1) (hq : q^2 = 1) : |a*(p+q)+b*(p-q)| ≤ 2 := by
  have he : (a*(p+q)+b*(p-q))^2 = 4 := by
    linear_combination (p+q)^2*ha + (p-q)^2*hb + (2+2*a*b)*hp + (2-2*a*b)*hq
  nlinarith [sq_abs (a*(p+q)+b*(p-q))]

theorem imperfect_record (s r e : ℝ) (hs : 2.78 ≤ s) (hr : 0.8 ≤ r)
    (he : e ≤ 0.02) : 2 < r*s-8*e := by
  nlinarith

theorem lattice_constant : (160:ℝ)*π/3 < 168 := by
  linarith [pi_lt_d4]

theorem calibration (g m t q h r : ℝ) (hg : 32*π*g*m = 1)
    (hq : q^2*t = 8*π*h*m*r^5) : 4*g*q^2*t = h*r^5 := by
  linear_combination 4*g*hq + h*r^5*hg

/-- A product state obeys this bound in the YZ plane.
    Taking mixtures preserves the bound. -/
theorem product_bound (a b p q : ℝ) (ha : a^2+b^2 ≤ 1)
    (hb : p^2+q^2 ≤ 1) : |a*q+b*p| ≤ 1 := by
  have h := mul_le_mul ha hb (by positivity) (by norm_num)
  nlinarith [sq_abs (a*q+b*p), sq_nonneg (a*p-b*q)]

/-- Error from the two branch leaks in a common isometry. -/
theorem leakage (c d x y t : ℝ) (hx : x ≤ t) (hy : y ≤ t)
    (h : |c-d| ≤ x+y) : d-2*t ≤ c := by
  linarith [(abs_le.mp h).1]

theorem calibration_test (a b d e : ℝ)
    (ha : 0.98 ≤ d) (hb : 0.98 ≤ e)
    (hA : d-2*0.05 ≤ a) (hB : e-2*0.05 ≤ b) : 2.48 < √2*(a+b) := by
  have h : 1.414 ≤ √2 := by
    nlinarith [Real.sqrt_nonneg 2, Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]
  nlinarith

/-- Two equiprobable decompositions of the same qubit state give
    the same output mean for each directional control. -/
theorem mixture_floor (c other d : ℝ) (h : c+other = 2*d)
    (ho : other ≤ 1) : 2*d-1 ≤ c := by
  linarith

theorem joint_floor (a b d e : ℝ)
    (ha : 0.98 ≤ d) (hb : 0.98 ≤ e)
    (hA : 2*d-1 ≤ a) (hB : 2*e-1 ≤ b) : 2.715 < √2*(a+b) := by
  have h : 1.4142 ≤ √2 := by
    nlinarith [Real.sqrt_nonneg 2, Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]
  nlinarith

/-- The two expectations are of anticommuting binary observables.
    Positivity of the variance of their weighted sum gives h. -/
theorem record_limit (c r : ℝ) (hc : 0.96 ≤ c)
    (h : (c^2+r^2)^2 ≤ c^2+r^2) : (1+r)/2 ≤ 0.64 := by
  have h1 : c^2+r^2 ≤ 1 := by nlinarith [sq_nonneg (c^2+r^2-1)]
  nlinarith [sq_nonneg (r-0.28)]

end TwoMeters
