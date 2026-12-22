import Convergence
noncomputable section
namespace Junction

def response (z : ℝ) := (z-1)/(z+1)
def mixed (z A B : ℝ) :=
  response (z*A*B) - response (z*A) - response (z*B) + response z

theorem rect {z A B : ℝ} (hz : 0 < z) (ha : 0 < A) (hb : 0 < B) :
    mixed z A B =
      -2*z*(A-1)*(B-1)*(A*B*z^2-1)/((z+1)*(A*z+1)*(B*z+1)*(A*B*z+1)) := by
  unfold mixed response
  rw [show z*A*B=A*B*z by ring,mul_comm z A,mul_comm z B]
  field_simp
  ring

theorem criterion {z A B : ℝ} (hz : 0 < z) (ha : 0 < A) (hb : 0 < B)
    (e : A ≠ 1) (f : B ≠ 1) : mixed z A B = 0 ↔ A*B*z^2 = 1 := by
  rw [rect hz ha hb,div_eq_zero_iff]
  have h : -2*z*(A-1)*(B-1) ≠ 0 :=
    mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hz.ne') (sub_ne_zero.mpr e))
      (sub_ne_zero.mpr f)
  have d : (z+1)*(A*z+1)*(B*z+1)*(A*B*z+1) ≠ 0 := by positivity
  rw [mul_eq_zero,or_iff_right h,or_iff_left d,sub_eq_zero]

theorem third {z A B C : ℝ} (hz : 0 < z) (ha : 0 < A) (hb : 0 < B) (hc : 0 < C)
    (e : A ≠ 1) (f : B ≠ 1) (g : C ≠ 1) :
    mixed z A B ≠ 0 ∨ mixed (z*C) A B ≠ 0 := by
  by_cases q : mixed z A B = 0
  · right
    rw [criterion hz ha hb e f] at q
    intro t
    rw [criterion (mul_pos hz hc) ha hb e f, mul_pow, ← mul_assoc, q, one_mul] at t
    exact g (by nlinarith)
  · exact Or.inl q

theorem equalThree {v : ℝ} (h : 0 < v) (j : v < 1) :
    let z := (1+v)/(1-v)
    (response (z^3)-3*response z)/4 = -2*v^3/(1+3*v^2) ∧
      -2*v^3/(1+3*v^2) < 0 := by
  dsimp only
  have d : 0 < 1-v := by linarith
  constructor
  · unfold response
    field_simp
    ring
  · exact div_neg_of_neg_of_pos (by nlinarith [show 0 < v^3 by positivity]) (by positivity)
end Junction

#print axioms Junction.rect
#print axioms Junction.criterion
#print axioms Junction.third
#print axioms Junction.equalThree
