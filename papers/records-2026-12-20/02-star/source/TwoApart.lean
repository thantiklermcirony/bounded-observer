import Mathlib
/-!
Algebra for a separated pair of one-site update functions on a chain.
The interpretation of each derivative and the Taylor expansion are separate.
-/
namespace TwoApart

theorem forced {a b x y l r : ℝ} (hne : x ≠ y)
    (total : l + r = a + b)
    (first : l*y + r*x = a*x + b*y) : l = b ∧ r = a := by
  have h : (x-y)*(l-b) = 0 := by
    linear_combination x * total - first
  have hl := sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hne))
  exact ⟨hl, by linarith⟩

theorem coeff_deriv {g K q : ℝ} (h : 0 < g + 2*K*q) :
    HasDerivAt (fun x => x/(2*(g+2*K*x))) (g/(2*(g+2*K*q)^2)) q := by
  have hp : 2*(g+2*K*q) ≠ 0 := by positivity
  have a := (hasDerivAt_id' q).div
    (((((hasDerivAt_id' q).const_mul (2*K)).const_add g)).const_mul 2) hp
  convert a using 1
  field_simp
  ring

noncomputable def pair (a da x y : ℝ) :=
  (a*x)*(da*y^2/2) - (da*x^2/2)*(-a*y)

theorem cubic (a da x y : ℝ) :
    pair a da x y = (a*da/2)*x*y*(x+y) := by
  unfold pair
  ring

theorem obstruct {a da t : ℝ} (ha : 0 < a) (hd : 0 < da) (ht : 0 < t) :
    0 < pair a da t t := by
  rw [cubic]
  positivity

/-- Leading Jacobi sum times 2h for three adjacent cells. -/
def cycle (l r dl dr Qleft Qright x y : ℝ) :=
  (l*x*y + dl*x^2*Qright) + (-r*y*x - dr*y^2*Qleft)

theorem jacobi_constraints {l r dl dr Qleft Qright : ℝ}
    (p : 0 < Qleft) (q : 0 < Qright)
    (jac : ∀ x y, cycle l r dl dr Qleft Qright x y = 0) :
    dl = 0 ∧ dr = 0 ∧ l = r := by
  have u := jac 1 0
  have v := jac 0 1
  have w := jac 1 1
  simp [cycle] at u v w
  have a : dl = 0 := by
    exact u.resolve_right q.ne'
  have b : dr = 0 := by
    exact v.resolve_right p.ne'
  exact ⟨a,b,by rw [a,b] at w; linarith⟩

theorem jacobi_fails {a da Qleft Qright : ℝ}
    (p : 0 < Qleft) (q : 0 < Qright) (hd : 0 < da) :
    ¬ ∀ x y, cycle a a da da Qleft Qright x y = 0 := by
  intro h
  exact hd.ne' (jacobi_constraints p q h).1

#print axioms jacobi_constraints
#print axioms jacobi_fails
#print axioms forced
#print axioms coeff_deriv
#print axioms cubic
#print axioms obstruct
end TwoApart
