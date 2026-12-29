import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R401. Finite-window comparison once the one-reader norm estimates hold.
Use h = (5/8)^2 and scale = 1-(1-h/2)^4. -/
namespace Return401

theorem product (a b u : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : u ≤ 2-a-b) : a^2*b^2 ≤ (1-u/2)^4 := by
  have t : a*b ≤ (1-u/2)^2 := by
    nlinarith [sq_nonneg (a-b), mul_nonneg (show 0 ≤ 2-a-b-u by linarith)
      (show 0 ≤ 2+a+b-u by linarith)]
  have h := mul_nonneg (sub_nonneg.mpr t) (add_nonneg (sq_nonneg (1-u/2)) (mul_nonneg ha hb))
  linarith

theorem chord (u h : ℝ) (hu : 0 ≤ u) (hh : h ≤ 1) (hs : u ≤ h) :
    (1-(1-h/2)^4)*u ≤ h*(1-(1-u/2)^4) := by
  have t : 0 ≤ 24 - 8*(u+h) + u^2 + u*h + h^2 := by
    nlinarith [sq_nonneg u, sq_nonneg h]
  have z := mul_nonneg (mul_nonneg (mul_nonneg hu (hu.trans hs)) (sub_nonneg.mpr hs)) t
  linarith

theorem branch (a b e h : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : e^2 ≤ 2-a-b) (hs : e^2 ≤ h) (hh : h ≤ 1) :
    (1-(1-h/2)^4)*e^2 ≤ h*(1-a^2*b^2) := by
  have q := chord (e^2) h (sq_nonneg e) hh hs
  have t := mul_le_mul_of_nonneg_left (product a b (e^2) ha hb hx)
    ((sq_nonneg e).trans hs)
  linarith


theorem mix {I : Type} [Fintype I] (w e r : I → ℝ) (scale h m : ℝ)
    (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1) (hs : 0 ≤ scale)
    (avg : ∑ i, w i*e i = m)
    (bound : ∀ i, scale*(e i)^2 ≤ h*(1-r i)) :
    scale*m^2 ≤ h*(1-∑ i, w i*r i) := by
  have pt (i : I) :
      scale*(2*m*(w i*e i) - m^2*w i) ≤ h*(w i - w i*r i) := by
    linarith [mul_le_mul_of_nonneg_left (bound i) (hw i),
      mul_nonneg (mul_nonneg hs (hw i)) (sq_nonneg (e i-m))]
  have t := Finset.sum_le_sum (s := Finset.univ) (fun i _ => pt i)
  rw [← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_sub_distrib,
    Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, avg, mass] at t
  linarith

theorem cutoff (e r : ℝ)
    (bound : (1-(1-((5/8)^2)/2)^4)*e^2 ≤ ((5/8)^2)*(1-r))
    (high : 994/1000 ≤ r) : e + 3/8 < 439/1000 := by
  by_contra! bad
  nlinarith

end Return401

#print axioms Return401.product
#print axioms Return401.chord
#print axioms Return401.branch
#print axioms Return401.mix
#print axioms Return401.cutoff
