import Mathlib
namespace Shell
-- On shell the change of the rod flux fixes the coefficient of the metric bracket.
theorem subtractProbe (a b flux t₁ t₂ β : ℝ)
    (one : a + flux + β*t₁ = 0) (two : b + flux + β*t₂ = 0) :
    a-b = -β*(t₁-t₂) := by linarith

-- A*B_y - B*A_y = 0 and crossed differentiation force A_y = 0.
-- x is the matching momentum slot, y is any other slot.
theorem rigid (a b ax ay bx byy β : ℝ) (hβ : 0 < β)
    (p : a*bx - b*ax = -2*β)
    (q : a*byy - b*ay = 0)
    (cross : ax*byy = ay*bx) : ay = 0 := by
  have hz : 2*β*ay = 0 := by linear_combination ay*p - ax*q + a*cross
  exact (mul_eq_zero.mp hz).resolve_left (by positivity)

theorem kinetic (a b c t : ℝ) :
    ((a+t)^2+(b+t)^2+(c+t)^2-(a+b+c+3*t)^2/2)
     = a^2+b^2+c^2-(a+b+c)^2/2 - t*(a+b+c) - 3*t^2/2 := by ring

theorem homogeneous (p : ℝ) : 3*(p/2)^2 - (3*p/2)^2/2 = -3*p^2/8 := by ring

theorem branch (ρ l β γ y : ℝ) (hg : γ ≠ 0)
    (h : -3*β*y^2/(8*γ)+l+ρ = 0) : 3*β*y^2 = 8*γ*(ρ+l) := by
  field_simp at h
  nlinarith

-- A transverse principal symbol for one diagonal pair.
theorem screens (a b d e u v x y β : ℝ) (ha : a > 0) (hb : b > 0)
    (diag : a*v = b*u) (off1 : a*x = 0) (off2 : b*y = 0)
    (s1 : a*e-u*v = β) (s2 : b*d-u*v = β) :
    x = 0 ∧ y = 0 ∧ a*e = b*d ∧ a*v = b*u := by
  exact ⟨(mul_eq_zero.mp off1).resolve_left ha.ne',
    (mul_eq_zero.mp off2).resolve_left hb.ne', by linarith, diag⟩

theorem stiffness (a b z β : ℝ) (hβ : 0 < β) (h : a*z = β)
    (k : b*z = β) : a = b := by
  have hz : z ≠ 0 := by intro hn; rw [hn, mul_zero] at h; linarith
  exact mul_right_cancel₀ hz (h.trans k.symm)

theorem bornInfeld (x y z t : ℝ) (ht : t ≠ 0)
    (h : t^2 = (1+2*x)*(1+2*y)-z^2) :
    ((1+2*y)/t)*((1+2*x)/t)-(-z/t)^2 = 1 := by
  field_simp
  nlinarith

#print axioms subtractProbe
#print axioms rigid
#print axioms kinetic
#print axioms homogeneous
#print axioms branch
#print axioms screens
#print axioms stiffness
#print axioms bornInfeld
end Shell
