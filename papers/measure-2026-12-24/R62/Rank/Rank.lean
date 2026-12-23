import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite algebra of the Ricci readout. The Einstein and wave-map equations,
the frame computation, local existence and smooth continuation of vertical
planes are written arguments in the companion note.
-/

namespace SurfaceRank
noncomputable section

/-- The determinant of the positive Ricci tensor h is measured as a
bilinear form. J is the differential of the map to the target. -/
theorem pullback_det (J G : Matrix (Fin 4) (Fin 4) ℝ) :
    (J.transpose * G * J).det = J.det ^ 2 * G.det := by
  rw [Matrix.det_mul, Matrix.det_mul, Matrix.det_transpose]
  ring

theorem full_rank {J G : Matrix (Fin 4) (Fin 4) ℝ}
    (h : 0 < (J.transpose * G * J).det) : J.det ≠ 0 := by
  rw [pullback_det] at h
  intro hz
  simp [hz] at h

/-- Determinant after deleting the radial row and column of Ric(h).
F = f² / 2, where f is the curvature coefficient of the connection.
p,q are half the two derivatives of f. -/
theorem block_det (K r F p q : ℝ) :
    Matrix.det !![K-r^2*F, 0, -r*q;
                   0, K-r^2*F, r*p;
                  -r*q, r*p, r^2*F] =
      (K-r^2*F) * r^2 * ((K-r^2*F)*F - (p^2+q^2)) := by
  rw [Matrix.det_fin_three]
  simp
  ring

/-- u denotes squared distance in the fibre. -/
def minor (K F D u : ℝ) := (K-u*F)*u*((K-u*F)*F-D)

theorem exceptional {K F D u : ℝ} (hu : 0 < u) (h : minor K F D u = 0) :
    K-u*F = 0 ∨ (K-u*F)*F = D := by
  unfold minor at h
  rw [mul_eq_zero, mul_eq_zero, sub_eq_zero] at h
  rcases h with (a | b) | c
  · exact Or.inl (sub_eq_zero.mpr a)
  · exact False.elim (hu.ne' b)
  · exact Or.inr (sub_eq_zero.mp c)

/-- At most two exceptional positive squared radii. -/
theorem generic_rank {K F D u v w : ℝ} (hf : 0 < F)
    (hu : 0 < u) (huv : u < v) (hvw : v < w) :
    minor K F D u ≠ 0 ∨ minor K F D v ≠ 0 ∨ minor K F D w ≠ 0 := by
  have a := sub_lt_sub_left (mul_lt_mul_of_pos_right huv hf) K
  have b := sub_lt_sub_left (mul_lt_mul_of_pos_right hvw hf) K
  have c := mul_lt_mul_of_pos_right a hf
  have d := mul_lt_mul_of_pos_right b hf
  by_contra! h
  rcases exceptional hu h.1 with x | x <;>
    rcases exceptional (hu.trans huv) h.2.1 with y | y <;>
    rcases exceptional ((hu.trans huv).trans hvw) h.2.2 with z | z <;>
    linarith

/-- The Newton operator bound from a source supported in the radius-two
ball gives an explicit interval for the initial conformal factor. -/
theorem factor {M : ℝ} (h : M ≤ 1 + (73 / 1024 : ℝ)*M) :
    M ≤ 1024 / 951 := by
  linarith

#print axioms pullback_det
#print axioms full_rank
#print axioms block_det
#print axioms exceptional
#print axioms generic_rank
#print axioms factor

end
end SurfaceRank
