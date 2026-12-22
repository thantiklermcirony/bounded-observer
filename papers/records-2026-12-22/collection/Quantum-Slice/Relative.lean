import Mathlib

namespace Relative

theorem commonMove (p q u v c : ℝ) (hp : p ≠ 0) (hq : q ≠ 0) :
    (u+p*c)/p-(v+q*c)/q = u/p-v/q := by
  field_simp
  ring

theorem rotate (p q u v : ℝ) :
    (p*u+q*v)^2+(q*u-p*v)^2=(p^2+q^2)*(u^2+v^2) := by ring

theorem cost (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    4 ≤ (x+y)*(1/x+1/y) := by
  field_simp
  nlinarith [sq_nonneg (x-y)]

theorem cap (n x y s w : ℝ) (hn : 0 < n) (hx : 0 < x) (hy : 0 < y)
    (light : x+y ≤ 2*s/n)
    (noise : 1/x+1/y ≤ w) :
    2*n ≤ s*w := by
  have h : 4 ≤ (2*s/n)*w := by
    apply (cost x y hx hy).trans
    gcongr
    linarith
  field_simp at h
  nlinarith

theorem pairs (x y z : ℝ) (order : x ≤ y) (third : y ≤ z) :
    x+y ≤ 2*(x+y+z)/3 := by linarith

#print axioms commonMove
#print axioms rotate
#print axioms cost
#print axioms cap
#print axioms pairs
end Relative
