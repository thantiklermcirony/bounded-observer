import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


import Mathlib.Tactic.NoncommRing

namespace Rings502

theorem localIdentity {R : Type} [Ring R] (A D Z W : R)
    (ha : A*A=1) :
    (Z-A)*(Z-A) + (W - (Z-(A-D))*Z - Z*(Z-(A-D))) =
    W - Z*Z + 1 - (D*Z+Z*D) := by
  rw [← ha]; noncomm_ring

theorem measured {R : Type} [Ring R] (A D Z W Q : R)
    (ha : A*A=1) (hq : Q = W - (Z-(A-D))*Z - Z*(Z-(A-D)))
    (p w : R →+ ℝ) (hp : p 1 = 1) (hw : w 1 = 1)
    (h : w W = w (Z*Z) - p (Z*Z)) :
    p ((Z-A)*(Z-A)) + w ((Z-A)*(Z-A)) + w Q =
    2 - p (A*Z+Z*A) - w (D*Z+Z*D) := by
  have he : (Z-A)*(Z-A) = Z*Z + 1 - (A*Z + Z*A) := by
    rw [← ha]; noncomm_ring
  rw [add_assoc, ← map_add, hq, localIdentity A D Z W ha, he]
  rw [map_sub p, map_add p, hp, map_sub w, map_add w, map_sub w, hw, h]
  ring

theorem zero (x y z c : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hz : 0 ≤ z) (hc : c = x+y+z) : c = 0 ↔ x=0 ∧ y=0 ∧ z=0 := by
  constructor
  · intro he
    exact ⟨by linarith, by linarith, by linarith⟩
  · rintro ⟨rfl,rfl,rfl⟩
    linarith

theorem strict (a b c d : ℝ) (ha : 0 < a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (h : 2*d = a+b+c) : 0 < d := by
  linarith

theorem fit (a b x x₀ : ℝ) (ha : 0 < a) (hs : b = -2*a*x₀) (hne : x ≠ x₀) :
    a*x₀^2+b*x₀ < a*x^2+b*x := by
  rw [hs]
  nlinarith [mul_pos ha (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))]

theorem margins (a b c h : ℝ)
    (ha : a ≤ b+h) (hb : b ≤ c+h) : a ≤ c+2*h := by
  linarith

end Rings502

#print axioms Rings502.localIdentity
#print axioms Rings502.measured
#print axioms Rings502.zero
#print axioms Rings502.strict
#print axioms Rings502.fit
#print axioms Rings502.margins
