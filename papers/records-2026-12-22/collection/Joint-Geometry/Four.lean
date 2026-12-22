import Mathlib
namespace FourReadings

-- Differences from the last mark for the tetrahedral signs in Four.md.
noncomputable def det3 (a b c d e f g h i : ℝ) : ℝ :=
  a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

theorem space (r : ℝ) :
    det3 (2*r) (2*r) 0 (2*r) 0 (-2*r) 0 (2*r) (-2*r) = 16*r^3 := by
  unfold det3
  ring

theorem sameLoad (a b c d E : ℝ) (s : a+b+c+d = 0) :
    E*a + E*b + E*c + E*d = 0 := by
  linear_combination E*s

theorem bend (N M D E Ew k transverse : ℝ)
    (hn : N ≠ 0) (hm : M ≠ 0) (hk : k ≠ 0) (ht : transverse = 0)
    (run : N*D = 0) (run' : M*(D+k*(E+Ew*transverse^2)) = 0) : E = 0 := by
  have hD := (mul_eq_zero.mp run).resolve_left hn
  have h := (mul_eq_zero.mp run').resolve_left hm
  simpa [ht,hD,hk] using h

-- The coefficients of (a*q+u)*(du*q+dv) = beta*q.
theorem freeCoefficients (a u du dv beta : ℝ) (ha : 0 < a) (hb : 0 < beta)
    (quad : a*du = 0) (lin : a*dv+u*du = beta) (c : u*dv = 0) :
    du = 0 ∧ dv = beta/a ∧ u = 0 := by
  have he := (mul_eq_zero.mp quad).resolve_left ha.ne'
  rw [he,mul_zero,add_zero] at lin
  have ed : dv = beta/a := (eq_div_iff ha.ne').mpr (by rw [mul_comm,lin])
  have pos : 0 < dv := by rw [ed]; exact div_pos hb ha
  exact ⟨he,ed,(mul_eq_zero.mp c).resolve_right pos.ne'⟩

theorem transfer (a b : ℝ) (h : (a-b)/4 = 0) : a = b := by linarith

theorem tolerance (D E k d₀ d₁ : ℝ) (first : |D| ≤ d₀) (second : |D+k*E| ≤ d₁) :
    |k| * |E| ≤ d₀ + d₁ := by
  rw [← abs_mul, show k*E = (D+k*E)-D by ring]
  exact (abs_sub _ _).trans (by linarith)

-- The same nonzero rate comes back to the same point on the circle.
theorem circuit (rate logRate shift : ℝ)
    (hr : rate ≠ 0) (hs : shift ≠ 0) (a : 2*rate*logRate = 0)
    (b : 2*rate*logRate+shift = 0) : False := by
  have h0 : logRate = 0 := (mul_eq_zero.mp a).resolve_left (mul_ne_zero (by norm_num) hr)
  rw [h0,mul_zero,zero_add] at b
  exact hs b

#print axioms space
#print axioms sameLoad
#print axioms bend
#print axioms freeCoefficients
#print axioms transfer
#print axioms tolerance
#print axioms circuit
end FourReadings
