import Tilt
import Mathlib.Tactic.GCongr

open scoped RealInnerProductSpace
namespace Echo
open Tilt
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Compression of a local isometric dilation into the part which is
read back and the part which goes to an unobserved register. -/
theorem defect (U : E →ₗ[ℝ] F) (Q : Op E) (J : E →ₗ[ℝ] F) (R : E →ₗ[ℝ] F)
    (iso : ∀ x, ‖U x‖ = ‖x‖) (insert : ∀ x, ‖J x‖ = ‖x‖)
    (split : ∀ x, U x = J (Q x) + R x)
    (orth : ∀ x y, ⟪J x,R y⟫ = 0) (x : E) :
    ‖Q x‖^2 + ‖R x‖^2 = ‖x‖^2 := by
  have h := congrArg (fun t : ℝ => t^2) (iso x)
  change ‖U x‖^2 = ‖x‖^2 at h
  rw [split, norm_add_sq_real,orth,insert] at h
  linarith

theorem insertion (U J R : E →ₗ[ℝ] F) (Q M : Op E) (L : Op F)
    (split : ∀ x, U x = J (Q x) + R x)
    (same : ∀ x y, ⟪J x,L (J y)⟫=⟪x,M y⟫)
    (zero : ∀ x y, ⟪J x,L (R y)⟫=0)
    (back : ∀ x y, ⟪R x,L (J y)⟫=0) (x y : E) :
    ⟪Q y,M (Q x)⟫ = ⟪U y,L (U x)⟫ - ⟪R y,L (R x)⟫ := by
  rw [split y,split x,map_add,inner_add_left,inner_add_right,inner_add_right,same,zero,back]
  ring

theorem slack (Q M : Op E) (R : E →ₗ[ℝ] F) (mix : cap M 1)
    (dec : ∀ x, ‖Q x‖^2+‖R x‖^2=‖x‖^2) (x y : E) :
    2*⟪Q y,M (Q x)⟫ ≤ ‖x‖^2+‖y‖^2-(‖R x‖^2+‖R y‖^2) := by
  have v := (abs_le.mp (bilinear M 1 mix (Q y) (Q x))).2
  nlinarith [sq_nonneg (‖Q x‖-‖Q y‖),dec x,dec y]

theorem error (K : Op F) (bound : cap K 1) (x y dx dy : F) (a b : ℝ)
    (ex : ‖dx‖ ≤ a) (ey : ‖dy‖ ≤ b) :
    ⟪y,K x⟫-⟪y+dy,K (x+dx)⟫ ≤ a*‖y‖+b*‖x‖+a*b := by
  rw [map_add,inner_add_left,inner_add_right,inner_add_right]
  have h (z w : F) := (abs_le.mp (bilinear K 1 bound z w)).1
  have b0 : 0 ≤ b := le_trans (norm_nonneg dy) ey
  nlinarith [h y dx,h dy x,h dy dx,mul_le_mul_of_nonneg_left ex (norm_nonneg y),
    mul_le_mul_of_nonneg_right ey (norm_nonneg x), mul_le_mul ex ey (norm_nonneg dy) (le_trans (norm_nonneg dx) ex)]

/-- The first-order cost of the hidden register is absorbed by the
slack of the visible contraction. The estimate is uniform in M. -/
theorem pair (Q M P : Op E) (K : Op F) (R X Y : E →ₗ[ℝ] F) (δ : ℝ)
    (mix : cap M 1) (kmix : cap K 1)
    (dec : ∀ x, ‖Q x‖^2+‖R x‖^2=‖x‖^2)
    (left : ∀ x, ‖X x‖ ≤ δ*‖x‖) (right : ∀ y, ‖Y y‖ ≤ δ*‖y‖)
    (bil : ∀ x y, ⟪y,P x⟫ = ⟪Q y,M (Q x)⟫ + ⟪R y,K (R x)⟫ -
      ⟪R y+Y y,K (R x+X x)⟫) : cap P (1+2*δ^2) := by
  apply grows P _ (by positivity)
  intro y x
  rw [bil]
  have e := error K kmix (R x) (R y) (X x) (Y y) _ _ (left x) (right y)
  have h := slack Q M R mix dec x y
  nlinarith [sq_nonneg (δ*‖x‖-‖R y‖),sq_nonneg (δ*‖y‖-‖R x‖),
    sq_nonneg (δ*‖x‖-δ*‖y‖)]

end Echo
#print axioms Echo.defect
#print axioms Echo.insertion
#print axioms Echo.slack
#print axioms Echo.error
#print axioms Echo.pair
