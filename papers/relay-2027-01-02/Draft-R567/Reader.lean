import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Group
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Reader

section Loop
variable {G : Type*} [Group G]

def around (a b : G) : G := a * b * a⁻¹ * b⁻¹

def row (a x : G) : ℕ → G
  | 0 => 1
  | n+1 => (a^n * x * (a^n)⁻¹) * row a x n

def rect (a b x : G) (r : ℕ) : ℕ → G
  | 0 => 1
  | n+1 => rect a b x r n * (b^n * row a x r * (b^n)⁻¹)

theorem up (a b : G) (r : ℕ) :
    row a (around a b) r = around (a^r) b := by
  induction r with
  | zero => simp [row, around]
  | succ r ih =>
    rw [row, ih, pow_succ]
    unfold around
    group

theorem rectangle (a b : G) (r s : ℕ) :
    rect a b (around a b) r s = around (a^r) (b^s) := by
  induction s with
  | zero => simp [rect, around]
  | succ s ih =>
    rw [rect, ih, up, pow_succ]
    unfold around
    group

theorem triangle (a b c : G) :
    around (a*b⁻¹) (c*b⁻¹) = a*b⁻¹*c*a⁻¹*b*c⁻¹ := by
  unfold around
  group
end Loop

open Finset
variable {ι : Type*} [Fintype ι]
def collision (w : ι → ℝ) : ℝ := ∑ i, (w i)^4

theorem crossing [DecidableEq ι] (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1) :
    (∑ i, ∑ j ∈ univ.erase i, (w i)^2 * (w j)^2) = 1 - collision w := by
  classical
  have one (i : ι) : (∑ j ∈ univ.erase i, (w i)^2 * (w j)^2)
      = (w i)^2 - (w i)^4 := by
    rw [sum_erase_eq_sub (mem_univ i), ← mul_sum, unit]
    ring
  simp_rw [one, sum_sub_distrib, unit]
  rfl

theorem diffuse (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1)
    (m : ℝ) (bound : ∀ i, (w i)^2 ≤ m) : collision w ≤ m := by
  calc
    collision w ≤ ∑ i, m * (w i)^2 := by
      apply sum_le_sum
      intro i _
      rw [show (w i)^4 = (w i)^2 * (w i)^2 by ring]
      exact mul_le_mul_of_nonneg_right (bound i) (sq_nonneg _)
    _ = m := by rw [← mul_sum, unit, mul_one]

theorem lower (w : ι → ℝ) (i : ι) : (w i)^4 ≤ collision w := by
  exact single_le_sum (f := fun j => w j ^ 4)
    (fun j _ => by positivity) (mem_univ i)

theorem obstruction (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1) :
    0 < collision w := by
  by_contra! h
  have kill (i : ι) : (w i)^2 = 0 := by
    have e : (w i)^4 ≤ 0 := le_trans (lower w i) h
    have ez : ((w i)^2)^2 = 0 := by nlinarith [sq_nonneg ((w i)^2)]
    exact (sq_eq_zero_iff.mp ez)
  simp [kill] at unit

theorem uniform_bound (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1)
    (c : ℝ) (flat : ∀ i, (w i)^2 = c) : collision w = c := by
  have terms (i : ι) : w i ^ 4 = c * w i ^ 2 := by
    rw [show w i ^ 4 = w i ^ 2 * w i ^ 2 by ring, flat]
  unfold collision
  simp_rw [terms]
  rw [← mul_sum, unit, mul_one]

theorem four_point (w : ι → ℝ) (x y z : ℝ) :
    2 * (x*y + (2-collision w)*z^2 - (2*z^2 + (1-collision w)*x*y))
    = 2 * collision w * (x*y-z^2) := by ring


theorem fourth (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1) (v : ℝ) :
    2 * v^2 * collision w + 3 * v^2 *
      ((∑ i, (w i)^2)^2 - collision w) = (3 - collision w)*v^2 := by
  rw [unit]
  ring

theorem rectangle_signal (u v : ℝ) :
    1 - (u^2 + v^2 - u^2*v^2) = (1-u^2)*(1-v^2) := by ring

theorem no_full_fourth (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1)
    (v : ℝ) (positive : 0 < v) :
    (3-collision w)*v^2 < 3*v^2 := by
  apply mul_lt_mul_of_pos_right
  · linarith [obstruction w unit]
  · positivity

theorem equal_minimizes (w : ι → ℝ) (unit : ∑ i, (w i)^2 = 1)
    (c : ℝ) (balance : (∑ _ : ι, c) = 1) :
    c ≤ collision w := by
  have h : 0 ≤ ∑ i, ((w i)^2 - c)^2 := sum_nonneg (fun i _ => sq_nonneg _)
  have term (i : ι) : ((w i)^2 - c)^2 = (w i)^4 - 2*c*(w i)^2 + c*c := by ring
  simp_rw [term] at h
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, unit, balance] at h
  unfold collision
  linarith

/-- Leading exponents only. The logarithmic safety margins are separate. -/
theorem penalty_floor (p l e : ℝ) (err : e = 11/8 - p/4)
    (stability : e+l ≤ 0) (volume : 8*e-6-8*l+3*p ≤ 0) :
    16 ≤ p ∧ (p = 16 → l = 21/8) := by
  constructor
  · linarith
  · intro h
    linarith

theorem sixth_bound (w : ι → ℝ) (r : ℝ) (hr : 0 ≤ r)
    (hr2 : r^2 = collision w) :
    (∑ i, (w i)^6) ≤ r^3 := by
  have each (i : ι) : (w i)^2 ≤ r := by
    nlinarith [lower w i]
  calc
    (∑ i, (w i)^6) ≤ ∑ i, r * (w i)^4 := by
      apply sum_le_sum
      intro i _
      rw [show (w i)^6 = (w i)^2 * (w i)^4 by ring]
      exact mul_le_mul_of_nonneg_right (each i) (by positivity)
    _ = r^3 := by
      rw [← mul_sum]
      change r * collision w = _
      rw [← hr2]
      ring

/-- A normalized witness for the near-free inputs. Analytic premises are external. -/
theorem joint_floor (x : ℝ) (hx : 0 ≤ x)
    (witness : 99/50 - 13/27 ≤ 32/5*x + 4*x^2) :
    1/5 < x := by
  by_contra! h
  nlinarith [mul_nonneg hx (sub_nonneg.mpr h)]

/-- Tail loss of clipping at one for a nonnegative argument. -/
theorem clip_tail (z : ℝ) (hz : 1 ≤ z) :
    z^2 - z ≤ 4*z^4/27 := by
  have pos : 0 ≤ z * (2*z-3)^2 * (z+3) :=
    mul_nonneg (mul_nonneg (by linarith) (sq_nonneg _)) (by linarith)
  linarith

theorem clip_core (t d : ℝ) (hd : 0 < d) :
    t - t^2/d ≤ d/4 := by
  rw [sub_le_iff_le_add, ← sub_le_iff_le_add', le_div_iff₀ hd]
  nlinarith [sq_nonneg (2*t-d)]

theorem covered_floor (p l e : ℝ) (err : e = 11/8 - p/4)
    (average : e-1/2+l ≤ 0) (volume : 8*e-7-8*l+3*p ≤ 0) :
    11 ≤ p ∧ (p = 11 → l = 15/8) := by
  constructor
  · linarith
  · intro h
    linarith

section Echo
variable {G : Type*} [Group G]
theorem one_swap (a t d : G) (h : a*d = d*a) (ht : t*t = 1) :
    around (a*t) d = a*(t*(d*t*d⁻¹))*a⁻¹ := by
  have hc : a⁻¹*d⁻¹=d⁻¹*a⁻¹ := by
    rw [← mul_inv_rev, ← mul_inv_rev, h]
  have ti : t⁻¹ = t := inv_eq_of_mul_eq_one_left ht
  unfold around
  rw [mul_inv_rev, ti]
  simp only [mul_assoc, hc]

theorem two_trips (u v : G) (hu : u*u = 1) (hv : v*v = 1) :
    (u*v)^2 = 1 ↔ u*v = v*u := by
  have ui : u⁻¹ = u := inv_eq_of_mul_eq_one_left hu
  have vi : v⁻¹ = v := inv_eq_of_mul_eq_one_left hv
  rw [pow_two, mul_eq_one_iff_eq_inv, mul_inv_rev, ui, vi]

theorem three_trips (u v : G) (hu : u*u = 1) (hv : v*v = 1)
    (braid : u*v*u = v*u*v) : (u*v)^3 = 1 := by
  have r : (u*v)^3 = (u*v*u)*(v*u*v) := by simp [pow_succ, mul_assoc]
  rw [r, braid]
  calc
    v*u*v*(v*u*v) = v*(u*(v*v)*u)*v := by group
    _ = 1 := by rw [hv, mul_one, hu, mul_one, hv]
end Echo

end Reader

#print axioms Reader.up
#print axioms Reader.rectangle
#print axioms Reader.triangle
#print axioms Reader.crossing
#print axioms Reader.diffuse
#print axioms Reader.lower
#print axioms Reader.obstruction
#print axioms Reader.uniform_bound
#print axioms Reader.four_point
#print axioms Reader.fourth
#print axioms Reader.rectangle_signal
#print axioms Reader.no_full_fourth
#print axioms Reader.equal_minimizes
#print axioms Reader.penalty_floor
#print axioms Reader.sixth_bound
#print axioms Reader.joint_floor
#print axioms Reader.clip_tail
#print axioms Reader.clip_core
#print axioms Reader.covered_floor
#print axioms Reader.one_swap
#print axioms Reader.two_trips
#print axioms Reader.three_trips
