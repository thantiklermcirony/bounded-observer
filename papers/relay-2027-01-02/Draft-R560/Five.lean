import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Five
open Finset
abbrev I := Fin 5

theorem leverage (p : I → ℝ) (s : ∑ j, p j = 0) (i : I) :
    5 * (p i)^2 ≤ 4 * ∑ j, (p j)^2 := by
  have a : 0 ≤ ∑ j, ((4*p j+p i)^2 - if i=j then 25*(p i)^2 else 0) := by
    apply sum_nonneg
    intro j _
    split
    · next e => rw [← e]; nlinarith
    · simp [sq_nonneg]
  have id : ∀ j, (4*p j+p i)^2 = 16*(p j)^2 + (8*p i)*p j + (p i)^2 := by
    intro j; ring
  simp_rw [sum_sub_distrib, id, sum_add_distrib, ← mul_sum, s] at a
  simp at a
  linarith

structure Cloud where
  x : I → ℝ
  y : I → ℝ
  r : ℝ
  h : ℝ
  rad : 0 ≤ r
  anis : 0 ≤ h
  unit : ∀ i, x i ^ 2 + y i ^ 2 = 1
  sx : ∑ j, x j = 5*r
  sy : ∑ j, y j = 0
  upper : ∀ a b : ℝ, 2 * (∑ j, (a*(x j-r)+b*y j)^2) ≤
    5 * (1-r^2+h) * (a^2+b^2)

variable (c : Cloud)
def width : ℝ := 1-c.r^2

theorem moment : ∑ j, (1-c.x j) = 5*(1-c.r) := by
  simp [sum_sub_distrib,c.sx]
  ring

theorem domain : c.r ≤ 1 := by
  have a : 0 ≤ ∑ j, (1-c.x j) := by
    apply sum_nonneg
    intro i _
    nlinarith [c.unit i, sq_nonneg (c.y i)]
  linarith [moment c]

theorem site (i : I) :
    1+c.r^2-2*c.r*c.x i ≤ 2*(width c+c.h) := by
  let a := c.x i-c.r
  let b := c.y i
  let p : I → ℝ := fun j => a*(c.x j-c.r)+b*c.y j
  have s : ∑ j, p j = 0 := by
    simp [p, sum_add_distrib, ← mul_sum, sum_sub_distrib, c.sx,c.sy]
  have k : p i = a^2+b^2 := by dsimp [p,a,b]; ring
  have h : 2 * ∑ j, (p j)^2 ≤ 5*(width c+c.h)*(p i) := by
    rw [k]
    exact c.upper a b
  have e : 1+c.r^2-2*c.r*c.x i = p i := by
    rw [k]
    dsimp [a,b]
    nlinarith [c.unit i]
  rw [e]
  by_contra! bad
  have z : 0 < p i := by
    unfold width at bad
    nlinarith [c.anis,c.rad,domain c]
  nlinarith [leverage p s i,mul_lt_mul_of_pos_right bad z]

theorem constraint : (2*c.r-1)*width c ≤ (2-c.r)*c.h := by
  have a : 0 ≤ ∑ j, (1-c.x j)*(2*(width c+c.h)-(1+c.r^2-2*c.r*c.x j)) := by
    apply sum_nonneg
    intro i _
    exact mul_nonneg (by nlinarith [c.unit i, sq_nonneg (c.y i)]) (sub_nonneg.mpr (site c i))
  have id : ∀ j, (1-c.x j)*(2*(width c+c.h)-(1+c.r^2-2*c.r*c.x j)) =
      2*c.r*(c.y j)^2 + (width c+2*c.h-2*c.r*(1+c.r))*(1-c.x j) := by
    intro j
    unfold width
    linear_combination -2*c.r*(c.unit j)
  simp_rw [id, sum_add_distrib, ← mul_sum, moment c] at a
  have b : 2 * ∑ j, (c.y j)^2 ≤ 5*(width c+c.h) := by
    simpa [width] using c.upper 0 1
  have k := mul_le_mul_of_nonneg_left b c.rad
  unfold width at *
  linarith

theorem sharp (zero : c.h = 0) (nonconstant : 0 < width c) : 3/4 ≤ width c := by
  have a := constraint c
  rw [zero,mul_zero] at a
  have r : c.r ≤ 1/2 := by nlinarith
  unfold width
  nlinarith [c.rad]

theorem gap (v : ℝ) (positive : 0 ≤ v)
    (small : 25*c.h^2 ≤ 8 * width c * v) :
    9/100 ≤ (3*width c-1)^2+v := by
  have q := domain c
  have r := c.rad
  have w : 0 ≤ width c := by unfold width; nlinarith
  by_cases hi : 1/2 ≤ width c
  · nlinarith
  have s : 7/10 ≤ c.r := by unfold width at hi; nlinarith
  have l : 3/10*width c ≤ c.h := by
    nlinarith [constraint c, c.anis,mul_nonneg (sub_nonneg.mpr s) w,
      mul_nonneg (sub_nonneg.mpr s) c.anis]
  have lower : 9/32*width c ≤ v := by
    by_cases z : width c=0
    · rw [z]; linarith
    have k : (3/10*width c)^2 ≤ c.h^2 := by nlinarith [c.anis]
    by_contra! bad
    nlinarith [mul_lt_mul_of_pos_left bad (lt_of_le_of_ne w (Ne.symm z))]
  nlinarith [sq_nonneg (3*width c - 61/64)]

end Five

#print axioms Five.leverage
#print axioms Five.moment
#print axioms Five.domain
#print axioms Five.site
#print axioms Five.constraint
#print axioms Five.sharp
#print axioms Five.gap
