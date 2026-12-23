import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-!
R61. Algebra after the spherical projection and after the Cauchy estimates.
The Einstein development, differentiation, angular averaging and uniform
error bounds are given in Drive and Ball. Their consequences are checked here.
-/

namespace DriveBall

theorem odd0 (l a : ℝ) :
    ((l+a)^2 - (l-a)^2)/2 = 2*a*l := by ring

theorem odd2 (l a t q : ℝ) (h : t^2 = l^2 + q) :
    ((l+a)^4 - (l-a)^4)/2 = 4*a*l*(t^2-q+a^2) := by
  rw [h]
  ring

theorem even2 (l a : ℝ) :
    ((l+a)^4 + (l-a)^4)/2 = l^4+6*a^2*l^2+a^4 := by ring

theorem fourth_order (l t q : ℝ) (hl : 0 < l) (ht : 0 < t)
    (h : t^2 = l^2 + q) :
    6*l+3*q/l-6*t = 3*q^2/(l*(t+l)^2) := by
  have hq : q = (t-l)*(t+l) := by nlinarith
  rw [hq]
  field_simp
  ring

theorem cone_bound (l t q : ℝ) (ht : 11/4 ≤ t) (hl : 0 ≤ l)
    (hq : q ≤ 1/25) (h : t^2 = l^2+q) :
    27/10 < l ∧ 2*t^2 + q < 3*l^2 := by
  have hsq : (11/4:ℝ)^2 ≤ t^2 := by nlinarith
  constructor <;> nlinarith

theorem uniform_error (e r l : ℝ) (hl : 27/10 ≤ l) (hr : r^2 ≤ 1/25)
    (h : |e| * (18*l^3) ≤ 12*r^4) : |e| < 1/10000 := by
  have h₁ : r^4 ≤ (1/25:ℝ)^2 := by nlinarith [sq_nonneg (r^2-1/25)]
  have h₂ : (27/10:ℝ)^3 ≤ l^3 := by
    have : (27/10:ℝ)^2 ≤ l^2 := by nlinarith
    nlinarith
  by_contra! hbad
  nlinarith

theorem aperture (t b x : ℝ) (ht : 11/4 ≤ t) (hb : 3/8 ≤ b)
    (he : |x + t*b/3| < 1/10000) : x < -343/1000 := by
  have h := (abs_lt.mp he).2
  nlinarith

theorem contrast (x y p q : ℝ) (hx : x < -343/1000)
    (hy : |y| < 1/10000) (hp : |p-x^2| < 1/10000000)
    (hq : |q-y^2| < 1/10000000) : 11/100 < p ∧ q < 1/1000000 := by
  have h₁ := (abs_lt.mp hp).1
  have h₂ := (abs_lt.mp hq).2
  obtain ⟨hl, hr⟩ := abs_lt.mp hy
  constructor <;> nlinarith

theorem threshold (p q x y e : ℝ) (he : 0 < e) (hp : 11/100 * e^4 < p)
    (hq : q < 1/1000000 * e^4) (hx : |x-p| < 5/100 * e^4)
    (hy : |y-q| < 5/100 * e^4) :
    y < 55/1000 * e^4 ∧ 55/1000 * e^4 < x := by
  have ht : 0 < e^4 := by positivity
  constructor <;> linarith [(abs_lt.mp hx).1, (abs_lt.mp hy).2]

theorem charge (a d e r : ℝ) (h : |(a+e)-d| ≤ r) :
    |(a-d)-(-e)| ≤ r := by
  rw [show a-d- -e=a+e-d by ring]
  exact h

theorem recovery (x b : ℝ) (hb : 0 < b) : (x*b)^2 / b^2 = x^2 := by
  rw [mul_pow]
  exact mul_div_cancel_right₀ _ (ne_of_gt (pow_pos hb _))

theorem vanishing (x b : ℝ) (hb : 0 < b) : (x*b)^2 = 0 ↔ x = 0 := by
  constructor
  · intro h
    have hx : x*b = 0 := by nlinarith
    exact (mul_eq_zero.mp hx).resolve_right (ne_of_gt hb)
  · intro h
    simp [h]

end DriveBall
#print axioms DriveBall.odd0
#print axioms DriveBall.odd2
#print axioms DriveBall.even2
#print axioms DriveBall.fourth_order
#print axioms DriveBall.cone_bound
#print axioms DriveBall.uniform_error
#print axioms DriveBall.aperture
#print axioms DriveBall.contrast
#print axioms DriveBall.threshold
#print axioms DriveBall.charge
#print axioms DriveBall.recovery
#print axioms DriveBall.vanishing
