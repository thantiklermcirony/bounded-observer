import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R402. Spectral sector and pressure calculations for the joint bound. -/
namespace Joint402

theorem chord {ι : Type} [Fintype ι] (w u f : ι → ℝ) (a b : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1)
    (hf : ∀ i, f i ≤ (1-u i)*a+u i*b) :
    (∑ i, w i*f i) ≤ (1-∑ i, w i*u i)*a+(∑ i, w i*u i)*b := by
  have t := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => mul_le_mul_of_nonneg_left (hf i) (hw i))
  simp only [mul_add, ← mul_assoc, mul_sub, mul_one, Finset.sum_add_distrib,
    ← Finset.sum_mul, Finset.sum_sub_distrib, hs] at t
  exact t

theorem tight (q a b : ℝ) (hab : a < b) (hq : q ≤ 1)
    (he : b ≤ (1-q)*a+q*b) : q=1 := by
  by_contra hn
  have t : q < 1 := lt_of_le_of_ne hq hn
  linarith [mul_pos (sub_pos.mpr t) (sub_pos.mpr hab)]

theorem lastVector {ι : Type} [Fintype ι] (p mu nu : ι → ℝ) (z : ℝ)
    (nz : ∀ i, p i ≠ 0)
    (hm : ∑ i, mu i = 1) (hn : ∑ i, nu i = 1)
    (coef : ∀ i, p i*nu i=z*(p i*mu i)) :
    z=1 ∧ nu=mu := by
  have r (i : ι) : nu i = z*mu i := by
    apply mul_left_cancel₀ (nz i)
    rw [coef i]
    ring
  have h : (∑ i, nu i) = ∑ i, z*mu i := Finset.sum_congr rfl (fun i _ => r i)
  rw [hn, ← Finset.mul_sum, hm, mul_one] at h
  exact ⟨h.symm, funext (fun i => by rw [r, ← h, one_mul])⟩

theorem coefficient (a b j n : ℝ) (hj : 1 ≤ j) (hn : 2*j ≤ n)
    (hf : (a*b)^2 ≤ 105) :
    (a*b)^2 ≤ (2*j+1)*(2*n+3)*(2*n+1) := by
  have h : 21 ≤ (2*j+1)*(2*n+3) := by
    nlinarith [mul_nonneg (show 0 ≤ 2*j-2 by linarith) (show 0 ≤ 2*n-4 by linarith)]
  linarith [mul_le_mul_of_nonneg_right h (show 0 ≤ 2*n+1 by linarith)]

theorem curvature (u r g h : ℝ) (hr : r=4*u*(1-u)) (hp : 2*(1-r)*h < g) :
    (4-8*u)^2*h - 8*g < 0 := by
  subst r
  linarith

end Joint402

#print axioms Joint402.chord
#print axioms Joint402.tight
#print axioms Joint402.lastVector
#print axioms Joint402.coefficient
#print axioms Joint402.curvature
