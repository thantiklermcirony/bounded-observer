import Compare

namespace BO97.Limit
open BO96.Compare

theorem factor {a b c d u P Q : ℝ} (hne : a*d-b*c ≠ 0)
    (h : P*(c*u+d)=Q*(a*u+b)) :
    let J := (a*Q-c*P)/(a*d-b*c)
    P=(a*u+b)*J ∧ Q=(c*u+d)*J := by
  dsimp only
  constructor
  · rw [← mul_div_assoc]
    apply (eq_div_iff hne).mpr
    linear_combination a*h
  · rw [← mul_div_assoc]
    apply (eq_div_iff hne).mpr
    linear_combination c*h

theorem ready {s r t u v : ℝ} (hs : 0 ≤ s) (hr : 0 ≤ r)
    (ht : 0 < t) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (h : 0 < s+r) (h₁ : u ≤ 1) (h₂ : v ≤ 1) :
    0 ≤ (u*(s*t)+v*(r*t))/((s+r)*t) ∧
    (u*(s*t)+v*(r*t))/((s+r)*t) ≤ 1 ∧
    (u*(s*t)+v*(r*t))/((s+r)*t)=(u*s+v*r)/(s+r) := by
  refine ⟨by positivity,?_,?_⟩
  · apply (div_le_one (by positivity)).mpr
    rw [add_mul]
    exact add_le_add (mul_le_of_le_one_left (by positivity) h₁)
      (mul_le_of_le_one_left (by positivity) h₂)
  · rw [← mul_assoc, ← mul_assoc, ← add_mul, mul_div_mul_right _ _ ht.ne']

theorem response {u v c z J : ℝ} (hc : 0 < c) (hj : 0 < J) :
    (u*(c*z^2*J)+v*J)/((1+c*z^2)*J)=BO96.Compare.read (u*c) v c 1 (z^2) := by
  unfold BO96.Compare.read
  field_simp
  ring

theorem noCommonZero {u : ℝ} (hu : 0 < u) :
    0 < (Real.sin u)^2+(Real.sin (Real.sqrt 2*u))^2 := by
  by_contra! h
  have ha : Real.sin u = 0 := by nlinarith [sq_nonneg (Real.sin (Real.sqrt 2*u))]
  have hb : Real.sin (Real.sqrt 2*u) = 0 := by nlinarith [sq_nonneg (Real.sin u)]
  obtain ⟨k,hk⟩ := Real.sin_eq_zero_iff.mp ha
  obtain ⟨l,hl⟩ := Real.sin_eq_zero_iff.mp hb
  have kn : (k : ℝ) ≠ 0 := by
    intro hz
    rw [hz,zero_mul] at hk
    linarith
  have ratio : Real.sqrt 2 = (l : ℝ)/k := by
    apply (eq_div_iff kn).mpr
    apply mul_right_cancel₀ Real.pi_pos.ne'
    rw [mul_assoc, hk, ← hl]
  apply irrational_sqrt_two
  exact ⟨(l : ℚ)/k, by push_cast; exact ratio.symm⟩

#print axioms factor
#print axioms ready
#print axioms response
#print axioms noCommonZero
end BO97.Limit
