import Tangent
import Mathlib.Tactic.LinearCombination

namespace Hand

/-- Combined mass term M, handed slope J and nonnegative quadratic allowance D. -/
theorem cap (M J D r : ℝ) (p : 0 < r)
    (left : 0 ≤ M + r^2*D - 2*r*J) (right : 0 ≤ M + r^2*D + 2*r*J) :
    |J| ≤ (M + r^2*D)/(2*r) := by
  rw [abs_le]
  have h : 0 < 2*r := by linarith
  constructor
  · rw [neg_le, le_div_iff₀ h]
    linarith
  · rw [le_div_iff₀ h]
    linarith

theorem edge (M J : ℝ) (lo : ∀ r : ℝ, 0 ≤ M - 2*r*J) :
    J = 0 := by
  by_contra h
  have z : 2*((M+1)/(2*J))*J=M+1 := by field_simp
  linarith [lo ((M+1)/(2*J))]

theorem separate (a b U V M : ℝ) (ha : 0<a) (hb : 0<b)
    (f : ∀ r : ℝ, 0 ≤ M - 2*r*(V-a*U))
    (g : ∀ r : ℝ, 0 ≤ M - 2*r*(V+b*U)) :
    U=0 ∧ V=0 := by
  have h := edge _ _ f
  have k := edge _ _ g
  have z : (a+b)*U = 0 := by linarith
  have u := (mul_eq_zero.mp z).resolve_left (ne_of_gt (add_pos ha hb))
  exact ⟨u,by rw [u] at h; linarith⟩

/-- Values on the coordinate planes determine all but the cubic term. -/
theorem planes (f : ℝ → ℝ → ℝ → ℝ) (c a b d e g h t : ℝ)
    (law : ∀ x y z, f x y z =
      c+a*x+b*y+d*z+e*x*y+g*x*z+h*y*z+t*x*y*z)
    (samples : f 0 0 0=0 ∧ f 1 0 0=0 ∧ f 0 1 0=0 ∧ f 0 0 1=0 ∧
      f 1 1 0=0 ∧ f 1 0 1=0 ∧ f 0 1 1=0) :
    ∀ x y z, f x y z = t*x*y*z := by
  rcases samples with ⟨h0,h1,h2,h3,h4,h5,h6⟩
  simp only [law] at h0 h1 h2 h3 h4 h5 h6 ⊢
  have c0 : c=0 := by linarith
  have a0 : a=0 := by linarith
  have b0 : b=0 := by linarith
  have d0 : d=0 := by linarith
  have e0 : e=0 := by linarith
  have g0 : g=0 := by linarith
  have h0' : h=0 := by linarith
  simp [c0,a0,b0,d0,e0,g0,h0']

end Hand
#print axioms Hand.cap
#print axioms Hand.edge
#print axioms Hand.separate
#print axioms Hand.planes
