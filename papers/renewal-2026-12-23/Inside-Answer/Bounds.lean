import Routing
open Routing
noncomputable section
namespace Bounds

theorem six : Fintype.card Addr = 6 := by decide

theorem cover (w : Word) : (∑ e : Addr, (outsideActive w e : ℝ)) ≤ 2 := by
  have h := coverage w
  rw [Fintype.sum_prod_type]
  simp only [Fin.sum_univ_three,Fintype.sum_bool]
  exact_mod_cast (show outsideActive w (0,true) + outsideActive w (0,false) +
    (outsideActive w (1,true) + outsideActive w (1,false)) +
    (outsideActive w (2,true) + outsideActive w (2,false)) ≤ 2 by omega)

def mass (p : Word → ℝ) (e : Addr) :=
  ∑ w, p w * outsideActive w e

theorem total (p : Word → ℝ) (pos : ∀ w, 0 ≤ p w) :
    ∑ e, mass p e ≤ 2 * ∑ w, p w := by
  unfold mass
  rw [Finset.sum_comm,Finset.mul_sum]
  refine Finset.sum_le_sum (fun w _ => ?_)
  rw [← Finset.mul_sum,mul_comm 2]
  exact mul_le_mul_of_nonneg_left (cover w) (pos w)

/-- Each of the two fixed terminal vectors would need too much total
weight in the distinguishing subspaces. -/
theorem noTwo (p q : Word → ℝ) (hp : ∀ w, 0 ≤ p w) (hq : ∀ w, 0 ≤ q w)
    (sp : ∑ w, p w = 1) (sq : ∑ w, q w = 1) :
    ¬ ∀ e, 1 ≤ mass p e + mass q e := by
  intro h
  have a := total p hp
  have b := total q hq
  have c := Finset.sum_le_sum (s := Finset.univ) (fun e _ => h e)
  rw [Finset.sum_add_distrib] at c
  simp only [Finset.sum_const,Finset.card_univ,six,nsmul_eq_mul,Nat.cast_ofNat] at c
  linarith

theorem distance {x y : ℝ} (h : 2 ≤ (x+y)^2) :
    1 ≤ x^2+y^2 := by nlinarith [sq_nonneg (x-y)]

/-- Square of the sum of products of active norms, before division by 6. -/
theorem oneUse (x y : Addr → ℝ) (m : ℝ) (hm : 0 ≤ m)
    (center : ∀ e, x e ^ 2 ≤ m)
    (outside : (∑ e, y e ^ 2) ≤ 2*(1-m)) :
    (∑ e, x e*y e)^2 ≤ 3 := by
  have hx := Finset.sum_le_sum (s := Finset.univ) (fun e _ => center e)
  simp only [Finset.sum_const,Finset.card_univ,six,nsmul_eq_mul,Nat.cast_ofNat] at hx
  have step := mul_le_mul hx outside
    (Finset.sum_nonneg (fun e _ => sq_nonneg (y e))) (by positivity)
  apply (Finset.sum_mul_sq_le_sq_mul_sq Finset.univ x y).trans
  apply step.trans
  nlinarith [sq_nonneg (2*m-1)]

theorem width {a b : ℕ} (output : 2 ≤ a) (store : 1 ≤ b)
    (simple : b = 1 → 6 ≤ 2*a) : 4 ≤ a+b := by omega

/-- A column supported on two sites in the six-cycle. Orthogonal rows
meet in at most one column. -/
theorem corner (x y : ℝ) (row : x^2+y^2=1) (cross : x*y=0) :
    (x^2=1 ∧ y=0) ∨ (y^2=1 ∧ x=0) := by
  rcases mul_eq_zero.mp cross with h|h
  · right; exact ⟨by simpa [h] using row,h⟩
  · left; exact ⟨by simpa [h] using row,h⟩

/-- Telescoping along a path. z is the accumulated error and d is the
new propagation defect. -/
theorem step (k z d E : ℝ) (old : z^2 ≤ k*E) (hk : 1 ≤ k) :
    (z+d)^2 ≤ (k+1)*(E+d^2) := by
  have u : 0 ≤ E + k*d^2 - 2*z*d := by
    apply nonneg_of_mul_nonneg_right _ (show 0 < k by linarith)
    nlinarith [sq_nonneg (z-k*d)]
  nlinarith

theorem gap (p E : ℝ) (v : Fin 6 → ℝ) (totalMass : p ≤ ∑ r, v r)
    (stepBound : ∀ r, v r ≤ (r.val+1:ℝ)*E) : p ≤ 21*E := by
  refine totalMass.trans ((Finset.sum_le_sum (fun i _ => stepBound i)).trans ?_)
  rw [← Finset.sum_mul, show (∑ r : Fin 6, (r.val+1:ℝ)) = 21 by
    norm_num [Fin.sum_univ_succ]]

end Bounds

#print axioms Bounds.six
#print axioms Bounds.cover
#print axioms Bounds.total
#print axioms Bounds.noTwo
#print axioms Bounds.distance
#print axioms Bounds.oneUse
#print axioms Bounds.width
#print axioms Bounds.corner
#print axioms Bounds.step
#print axioms Bounds.gap
