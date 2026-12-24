import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar parts of the local-access and translated packet arguments. -/
namespace Aperture

theorem controlled_overlap (p a b : ℝ) :
    (p + (1-p)*a)^2 - (p + (1-p)*b)^2 =
    (1-p)*(a-b)*(2*p+(1-p)*(a+b)) := by ring

theorem exact_access {p a : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1)
    (ha : 0 ≤ a) (ha' : a < 1) :
    (p + (1-p)*a)^2 = 1 ↔ p = 1 := by
  constructor
  · intro h
    have h0 : 0 ≤ p + (1-p)*a := add_nonneg hp (mul_nonneg (by linarith) ha)
    have h1 : p + (1-p)*a = 1 := by nlinarith
    by_contra hn
    have hp0 : p < 1 := lt_of_le_of_ne hp' hn
    nlinarith [mul_pos (sub_pos.mpr hp0) (sub_pos.mpr ha')]
  · rintro rfl
    norm_num

theorem separated (p q c : ℝ) (hp : 0 < p) (hq : c < q)
    (h : p*q ≤ p*c) : False :=
  (not_lt.mpr h) (mul_lt_mul_of_pos_left hq hp)

theorem projection_bound {a b c d x y : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (ha' : a^2+c^2 = 1) (hb' : b^2+d^2 = 1) (hx' : x^2+y^2 = 1)
    (h : b ≤ a*x+c*y) :
    b*c-a*d ≤ y := by
  have h1 : b^2 ≤ (a*x+c*y)^2 := by nlinarith
  have h2 : (a*x+c*y)^2+(c*x-a*y)^2=1 := by
    calc
      _ = (a^2+c^2)*(x^2+y^2) := by ring
      _ = _ := by rw [ha',hx',mul_one]
  have h3 : d ≥ c*x-a*y := by nlinarith
  calc
    _ ≤ (a*x+c*y)*c-a*(c*x-a*y) := by
      linarith [mul_le_mul_of_nonneg_right h hc,mul_le_mul_of_nonneg_left h3 ha]
    _ = (a^2+c^2)*y := by ring
    _ = y := by rw [ha',one_mul]

end Aperture
#print axioms Aperture.controlled_overlap
#print axioms Aperture.exact_access
#print axioms Aperture.separated
#print axioms Aperture.projection_bound
