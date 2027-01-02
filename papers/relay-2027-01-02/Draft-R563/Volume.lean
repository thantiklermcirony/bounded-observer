import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing

/-! Algebra of record volumes. The operator model supplying the hypotheses
and its convergence are written arguments. -/
namespace ObserverVolume
theorem volume (a b c m : ℝ) (hm : 0 < m)
    (rowS : a + b ≤ 1) (rowW : c + b ≤ m)
    (positive : 0 ≤ m^2*a - 2*m*b + c) :
    (m+1)*b ≤ m := by
  have t := mul_le_mul_of_nonneg_left rowS (sq_nonneg m)
  apply le_of_mul_le_mul_left _ (show 0 < m+1 by linarith)
  linarith

theorem necessary (a b c m e : ℝ) (hm : 0 < m)
    (rowS : a+b ≤ 1) (rowW : c+b ≤ m)
    (positive : 0 ≤ m^2*a - 2*m*b + c) (conf : 1-e ≤ b) :
    1 ≤ (m+1)*e := by
  have t := volume a b c m hm rowS rowW positive
  have u := mul_le_mul_of_nonneg_left conf (show 0 ≤ m+1 by linarith)
  linarith

theorem eventual (n m h d b : ℝ) (hn : 0 ≤ n)
    (hd : 0 < d) (hb : 0 ≤ b) (hr : h ≤ d)
    (stationary : b*((m+1)*d+n*h) = m*d) :
    m ≤ (m+1+n)*b := by
  have t := mul_le_mul_of_nonneg_left hr hn
  have u := mul_le_mul_of_nonneg_left t hb
  apply le_of_mul_le_mul_right _ hd
  linarith

theorem enough (n m b e : ℝ) (hn : 0 ≤ n) (hm : 0 < m)
    (lo : m ≤ (m+1+n)*b) (size : (1+n)*(1-e) ≤ m*e) :
    1-e ≤ b := by
  apply le_of_mul_le_mul_left _ (show 0 < m+1+n by linarith)
  linarith

section Algebra
variable {A : Type*} [Ring A]

/-- F and G are the rectangular maps embedded as blocks.
R is the inverse normalization on the traceless block. -/
theorem projection (F G R : A) (h : F * G * R * F = F) :
    G * R * F * (G * R * F) = G * R * F := by
  calc
    _ = G * R * (F * G * R * F) := by noncomm_ring
    _ = _ := by rw [h]

theorem annihilate (F G R X : A) (h : F * X = 0) :
    G * R * F * X = 0 := by rw [mul_assoc, h, mul_zero]

theorem no_click_iff (F G R X : A) (h : F * G * R * F = F) :
    G * R * F * X = 0 ↔ F * X = 0 := by
  constructor
  · intro a
    calc
      _ = F * G * R * F * X := by rw [h]
      _ = F * (G * R * F * X) := by noncomm_ring
      _ = 0 := by rw [a,mul_zero]
  · exact annihilate F G R X
end Algebra
end ObserverVolume

#print axioms ObserverVolume.volume
#print axioms ObserverVolume.necessary
#print axioms ObserverVolume.eventual
#print axioms ObserverVolume.enough
#print axioms ObserverVolume.projection
#print axioms ObserverVolume.annihilate
#print axioms ObserverVolume.no_click_iff
