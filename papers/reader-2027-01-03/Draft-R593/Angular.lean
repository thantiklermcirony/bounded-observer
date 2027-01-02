import Mathlib
namespace Angular
/- Selected algebra using ordinary Taylor coefficients. -/
theorem hierarchy (k a e m n p x y w : ℝ)
    (he : e ≠ 0) (hn : n ≠ 0) (hp : p ≠ 0)
    (forcing : n*x = k*(a*m/e))
    (inverse : p*y = -2*x)
    (observation : 2*w=y) :
    w = -(k*a*m)/(n*p*e) := by
  have hh : n*x*e = k*a*m := by
    rw [forcing]
    field_simp
  field_simp
  rw [← observation] at inverse
  linear_combination (n*e/2)*inverse - hh

theorem coefficient :
    -(1/3:ℝ)*(1/2)*(1/3)*(64/21)/(3*4*2^3) = -1/567 := by norm_num

theorem axis (s q : ℝ) (shell : s=4) (fourth : q=4) :
    q - 2*s + 4 = 0 := by linarith

theorem lines (a b c d : ℝ) (mass : a+b+c+d=4)
    (hxy : a+b-c-d=0) (hxz : a-b+c-d=0) (hyz : a-b-c+d=0) :
    a=1 ∧ b=1 ∧ c=1 ∧ d=1 := by
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem bias (a b c d : ℝ)
    (x : a+b-c-d=0) (y : a-b+c-d=0) (z : a-b-c+d=0) :
    a=b ∧ a=c ∧ a=d := by exact ⟨by linarith,by linarith,by linarith⟩

theorem distinct (axial oblique err : ℤ)
    (h : 8875664814597989 ≤ axial)
    (g : oblique ≤ 8875662703949631)
    (e : err ≤ 1000000000) : oblique + err < axial - err := by omega

theorem count (r : ℕ) :
    (2*r+4)*(2*r+3) - (2*r+2)*(2*r+1) = 2*(4*r+5) := by
  have eq : (2*r+4)*(2*r+3) = (2*r+2)*(2*r+1)+2*(4*r+5) := by ring
  rw [eq,Nat.add_sub_cancel_left]
end Angular
#print axioms Angular.hierarchy
#print axioms Angular.coefficient
#print axioms Angular.axis
#print axioms Angular.lines
#print axioms Angular.bias
#print axioms Angular.distinct
#print axioms Angular.count
