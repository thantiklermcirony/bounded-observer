import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/- A scalar curvature mode has recurrence u' = (2-4a) u - v.
   This file does the real algebra after the polarization reduction.
   Boundedness of the mode selects 0 < a < 1. -/
namespace Signature

def energy (a u v : ℝ) := (u-v)^2 + 4*a*u*v

theorem invariant (a u v : ℝ) :
    energy a ((2-4*a)*u-v) u = energy a u v := by
  unfold energy
  ring

theorem decompose (a u v : ℝ) :
    energy a u v = (1-a)*(u-v)^2 + a*(u+v)^2 := by
  unfold energy
  ring

theorem coercive {a m : ℝ} (h : m ≤ a) (k : m ≤ 1-a) (u v : ℝ) :
    2*m*(u^2+v^2) ≤ energy a u v := by
  rw [decompose]
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (u+v)),
    mul_nonneg (sub_nonneg.mpr k) (sq_nonneg (u-v))]

def Evolves (a : ℝ) (u : ℕ → ℝ) : Prop :=
  ∀ n, u (n+2) = (2-4*a)*u (n+1) - u n

theorem conserved {a : ℝ} {u : ℕ → ℝ} (h : Evolves a u) (n : ℕ) :
    energy a (u (n+1)) (u n) = energy a (u 1) (u 0) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [h n, invariant]; exact ih

theorem growth {a : ℝ} (ha : a ≤ 0) {u : ℕ → ℝ} (hu : Evolves a u)
    (h0 : u 0 = 0) (h1 : u 1 = 1) (n : ℕ) :
    (n : ℝ) ≤ u n ∧ u n + 1 ≤ u (n+1) := by
  induction n with
  | zero => norm_num [h0,h1]
  | succ n ih =>
    have hx : 0 ≤ (n : ℝ) := by positivity
    have hpos : 0 ≤ u (n+1) := by linarith [ih.1,ih.2]
    constructor
    · rw [Nat.cast_succ]
      linarith [ih.1, ih.2]
    · rw [hu n]
      nlinarith [ih.2,mul_nonpos_of_nonpos_of_nonneg ha hpos]

theorem alternate {a : ℝ} {u : ℕ → ℝ} (hu : Evolves a u) :
    Evolves (1-a) (fun n => -(-1:ℝ)^n * u n) := by
  intro n
  dsimp
  rw [hu n, pow_succ, pow_succ]
  ring

theorem upper_growth {a : ℝ} (ha : 1 ≤ a) {u : ℕ → ℝ} (hu : Evolves a u)
    (h0 : u 0 = 0) (h1 : u 1 = 1) (n : ℕ) :
    (n : ℝ) ≤ -(-1:ℝ)^n * u n := by
  exact (growth (sub_nonpos.mpr ha) (alternate hu)
    (by simp [h0]) (by simp [h1]) n).1

theorem opposite_sign {t p r : ℝ} (h : 0 < -(t/p)*r^2) :
    t*p < 0 := by
  have hneg : t/p < 0 := by
    by_contra! bad
    exact (not_lt.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr bad)
      (sq_nonneg r))) h
  have hp : p ≠ 0 := by intro hp; simp [hp] at hneg
  have prod := mul_neg_of_neg_of_pos hneg (sq_pos_of_ne_zero hp)
  rwa [sq,← mul_assoc,div_mul_cancel₀ _ hp] at prod

theorem angular_floor {x y z : ℝ} (h : x^2+y^2+z^2=1) :
    1 ≤ 3*(x^4+y^4+z^4) := by
  have s := congrArg (fun v : ℝ => v^2) h
  nlinarith [sq_nonneg (x^2-y^2),sq_nonneg (x^2-z^2),sq_nonneg (y^2-z^2)]

theorem angular_ceiling {x y z : ℝ} (h : x^2+y^2+z^2=1) :
    x^4+y^4+z^4 ≤ 1 := by
  have s := congrArg (fun v : ℝ => v^2) h
  nlinarith [sq_nonneg (x*y),sq_nonneg (x*z),sq_nonneg (y*z)]

/- Three forward orders. Here u is the squared sine of half the spatial
   phase sum, r the squared spatial frequency sum with the speed weights,
   and e the normalized coefficient of the short shift. -/
def margin (e u r : ℝ) : ℝ := 1 - 4*e*u - (1-4*e)*r

theorem discriminant (e u r : ℝ) :
    1 + 8*e*r*(1-2*u) + 16*e^2*r^2 - (1-2*r*(1-2*e))^2 =
        4*r*margin e u r := by
  unfold margin
  ring

theorem positive_margin {e u r : ℝ} (he : -(1/16:ℝ) ≤ e) (ke : e ≤ 1/16)
    (hu : 0 ≤ u) (ku : u ≤ 1) (hr : r ≤ 3/4) :
    1/16 ≤ margin e u r := by
  have t : 0 ≤ 1-4*e := by linarith
  have b := mul_nonneg t (sub_nonneg.mpr hr)
  unfold margin
  rcases le_total e 0 with h|h
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg h hu]
  · nlinarith [mul_nonneg h (sub_nonneg.mpr ku)]

theorem one_phase {e f r v : ℝ} (hr : 0 < r) (hv : 0 < v)
    (h : r*(1-4*e*v) = r*(1-4*f*v)) : e = f := by
  have hx := mul_left_cancel₀ (ne_of_gt hr) h
  apply mul_right_cancel₀ (ne_of_gt hv)
  linarith

noncomputable def axial (e n : ℝ) : ℝ := 3/4 + 12*e*(n-1/2)^2

theorem opposite_directions (e : ℝ) :
    axial e (-1) - axial e 1 = 24*e := by
  unfold axial
  ring

theorem opposite_example :
    axial (-(1/24)) 1 = 5/8 ∧ axial (-(1/24)) (-1) = -(3/8) := by
  norm_num [axial]

theorem double_zero_block (a b c : ℝ) :
    c*b + b*(-c) = 0 ∧ c*(-a) + a*(-c) = -(2*a*c) ∧
      b*(-a) + a*b = 0 := by
  constructor
  · ring
  constructor <;> ring

end Signature
