import Mathlib

/-! Local algebra. J = dR/dx and X = Gamma^2. The differential and
calibration assumptions generating the two rows are stated in the paper. -/
noncomputable section
namespace Radial

theorem inversion {a b c d u h J X : ℝ}
    (hu : u ≠ 0) (hx : X ≠ 0) (hJ : J ≠ 0)
    (hdet : a*d-b*c ≠ 0)
    (first : J*X*a = u*J*c - u*h*X)
    (second : J*X*b = X+u*J*d) :
    (c+u*h*d ≠ 0) ∧ (a+u*h*b ≠ 0) ∧
    J = -(c+u*h*d)/(a*d-b*c) ∧ X = u*(c+u*h*d)/(a+u*h*b) := by
  have p : J*(a*d-b*c) = -(c+u*h*d) := by
    apply mul_left_cancel₀ hx
    linear_combination d*first - c*second
  have q : X*(a+u*h*b) = u*(c+u*h*d) := by
    apply mul_left_cancel₀ hJ
    linear_combination first + u*h*second
  have hp : c+u*h*d ≠ 0 := by
    intro z
    rw [z,neg_zero] at p
    exact (mul_ne_zero hJ hdet) p
  have hq : a+u*h*b ≠ 0 := by
    intro z
    rw [z,mul_zero] at q
    exact (mul_ne_zero hu hp) q.symm
  exact ⟨hp,hq,(eq_div_iff hdet).mpr p,(eq_div_iff hq).mpr q⟩

theorem rest {a b J X : ℝ} (hx : X ≠ 0) (hJ : J ≠ 0)
    (first : J*X*a = 0) (second : J*X*b = X) :
    a = 0 ∧ J*b = 1 := by
  refine ⟨(mul_eq_zero.mp first).resolve_left (mul_ne_zero hJ hx), ?_⟩
  apply mul_left_cancel₀ hx
  linear_combination second

/-- The continuous extension when the leading-order work defect vanishes. -/
theorem rest_calibrated {b c J h X : ℝ} (hh : h ≠ 0)
    (hb : J*b=1) (hc : J*c=X*h) : X = c/(h*b) := by
  have hn := (mul_ne_zero_iff.mp (show J*b ≠ 0 by rw [hb]; norm_num)).2
  apply (eq_div_iff (mul_ne_zero hh hn)).mpr
  linear_combination c*hb - b*hc

theorem closure {r m g f k : ℝ} (hr : r ≠ 0)
    (shell : r*(1-k) = f) (cal : f = 2*g*m) : k = 1-2*g*m/r := by
  field_simp
  linear_combination -shell - cal

theorem residual {r m g q k : ℝ} (hr : r ≠ 0)
    (eqn : k = 1-2*g*m/r+q/r^2) :
    r*(1-k)-2*g*m = -q/r := by
  rw [eqn]
  field_simp
  ring

theorem one_port {a b c d u h J X T D : ℝ}
    (hu : u ≠ 0) (hx : X ≠ 0) (hJ : J ≠ 0)
    (first : J*X*a = u*J*c - u*h*X)
    (second : J*X*b = X+u*J*d)
    (trace : T = a+d) (det : D = a*d-b*c) (visible : a*d-D ≠ 0) :
    J*a+u*h ≠ 0 ∧ c = -J*D-u*h*(T-a) ∧
    X = u*J*(-J*D-u*h*(T-a))/(J*a+u*h) := by
  subst T
  subst D
  have hc : c ≠ 0 := by
    intro z
    rw [z] at visible
    exact visible (by ring)
  have p : c = -J*(a*d-b*c)-u*h*(a+d-a) := by
    apply mul_left_cancel₀ hx
    linear_combination d*first - c*second
  have q : X*(J*a+u*h) = u*J*c := by linear_combination first
  have hq : J*a+u*h ≠ 0 := by
    intro z
    rw [z,mul_zero] at q
    exact (mul_ne_zero (mul_ne_zero hu hJ) hc) q.symm
  refine ⟨hq,p,?_⟩
  rw [← p]
  exact (eq_div_iff hq).mpr q

theorem iteration {A : ℕ → ℝ} {g : ℝ} (h : ∀ i, A (i+1) = A i)
    (weakLimit : Filter.Tendsto A Filter.atTop (nhds (2*g))) : A 0 = 2*g := by
  have e : ∀ i, A i = A 0 := by
    intro i
    induction i with
    | zero => rfl
    | succ n ih => exact (h n).trans ih
  apply tendsto_nhds_unique _ weakLimit
  exact tendsto_const_nhds.congr (fun i => (e i).symm)

#print axioms one_port
#print axioms iteration
#print axioms inversion
#print axioms rest
#print axioms rest_calibrated
#print axioms closure
#print axioms residual
end Radial
