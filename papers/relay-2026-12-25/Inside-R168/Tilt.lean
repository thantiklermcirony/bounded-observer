import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

import Mathlib.Tactic.Module

open scoped RealInnerProductSpace
namespace Tilt

/-- The eigenvalue bound for the real two by two comparison. -/
theorem plane {a k h : ℝ} (nonneg : 0 ≤ h) (radius : h^2 = a^2+k^2) (x y : ℝ) :
    a*(x^2-y^2) + 2*k*x*y ≤ h*(x^2+y^2) := by
  have lo := mul_nonneg nonneg (add_nonneg (sq_nonneg x) (sq_nonneg y))
  have eq : (h*(x^2+y^2))^2-(a*(x^2-y^2)+2*k*x*y)^2 =
      (k*(x^2-y^2)-2*a*x*y)^2 := by
    rw [mul_pow h, radius]
    ring
  nlinarith [sq_nonneg (k*(x^2-y^2)-2*a*x*y)]

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
abbrev Op (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] := E →ₗ[ℝ] E
def sym (Q : Op E) := ∀ x y, ⟪x,Q y⟫ = ⟪y,Q x⟫
def skew (Q : Op E) := ∀ x y, ⟪x,Q y⟫ = -⟪y,Q x⟫
def cap (Q : Op E) (p : ℝ) := ∀ x, ‖Q x‖ ≤ p*‖x‖

theorem band (Q J H : Op E) (p : ℝ) (bound : cap Q p)
    (iso : ∀ x, ‖J x‖ = ‖x‖) (cut : ∀ x, (2:ℝ) • H x = Q x - J (Q (J x))) :
    cap H p := by
  intro x
  have m := norm_sub_le (Q x) (J (Q (J x)))
  rw [← cut, norm_smul, Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2), iso] at m
  have b := bound (J x)
  rw [iso] at b
  linarith [bound x]

theorem rotated (A B H K : Op E) (p : ℝ) (cut : cap H p)
    (left : ∀ x, ‖A x‖=‖x‖) (right : ∀ x, ‖B x‖=‖x‖)
    (form : ∀ x, K x = A (H (B x))) : cap K p := by
  intro x
  rw [form,left]
  exact (cut (B x)).trans_eq (by rw [right])

theorem bilinear (Q : Op E) (p : ℝ) (bound : cap Q p) (x y : E) :
    |⟪x,Q y⟫| ≤ p*‖x‖*‖y‖ := by
  refine (abs_real_inner_le_norm x (Q y)).trans ?_
  have h := mul_le_mul_of_nonneg_left (bound y) (norm_nonneg x)
  linarith

theorem parts (Q : Op E) (p : ℝ) (bound : cap Q p) (self : sym Q) (x y : E) :
    ⟪x+y,Q (x-y)⟫ ≤ p*(‖x‖^2+‖y‖^2) := by
  rw [map_sub,inner_add_left,inner_sub_right,inner_sub_right,self x y]
  linarith [(abs_le.mp (bilinear Q p bound x x)).2, (abs_le.mp (bilinear Q p bound y y)).1]

theorem cross (Q : Op E) (p : ℝ) (bound : cap Q p) (odd : skew Q) (x y : E) :
    ⟪x+y,Q (x-y)⟫ ≤ 2*p*‖x‖*‖y‖ := by
  rw [map_sub,inner_add_left,inner_sub_right,inner_sub_right]
  linarith [odd x y,odd x x,odd y y,(abs_le.mp (bilinear Q p bound x y)).1]

theorem half (u v : E) :
    ∃ x y : E, u=x+y ∧ v=x-y := by
  refine ⟨(2:ℝ)⁻¹ • (u+v), (2:ℝ)⁻¹ • (u-v), ?_, ?_⟩
  · module
  · module

/-- A tilted real symmetric nearest-layer step has growth at most
p*c + sqrt(a^2+(p*s)^2). Inputs Q,H,K are the centered operator,
its off-diagonal sum and the signed off-diagonal difference. -/
theorem comparison (Q H K M : Op E) (a p c s h : ℝ)
    (cc : 1 ≤ c) (ss : 0 ≤ s) (pos : 0 ≤ h) (rad : h^2=a^2+(p*s)^2)
    (q : cap Q p) (d : cap H p) (k : cap K p)
    (qs : sym Q) (ds : sym H) (ks : skew K)
    (form : ∀ v, M v=a • v+Q v+(c-1) • H v+s • K v)
    (u v : E) : 2*⟪u,M v⟫ ≤ (p*c+h)*(‖u‖^2+‖v‖^2) := by
  obtain ⟨x,y,rfl,rfl⟩ := half u v
  have z : ⟪x+y,x-y⟫=‖x‖^2-‖y‖^2 := by
    rw [inner_add_left,inner_sub_right,inner_sub_right,real_inner_self_eq_norm_sq,
      real_inner_self_eq_norm_sq,real_inner_comm y x]
    ring
  rw [form,inner_add_right,inner_add_right,inner_add_right,real_inner_smul_right,
    real_inner_smul_right,real_inner_smul_right,z,parallelogram_law_with_norm ℝ]
  have a1 := parts Q p q qs x y
  have a2 := mul_le_mul_of_nonneg_left (parts H p d ds x y) (sub_nonneg.mpr cc)
  have a3 := mul_le_mul_of_nonneg_left (cross K p k ks x y) ss
  have a4 := plane pos rad ‖x‖ ‖y‖
  linarith

theorem grows (M : Op E) (r : ℝ) (rp : 0<r)
    (h : ∀ u v, 2*⟪u,M v⟫ ≤ r*(‖u‖^2+‖v‖^2)) : cap M r := by
  intro x
  have k := h (M x) (r • x)
  rw [map_smul, real_inner_smul_right, real_inner_self_eq_norm_sq, norm_smul,
    Real.norm_of_nonneg rp.le] at k
  have v : r * ‖M x‖^2 ≤ r*(r*‖x‖)^2 := by linarith
  have z := (mul_le_mul_iff_right₀ rp).mp v
  nlinarith [norm_nonneg (M x), mul_nonneg rp.le (norm_nonneg x)]

end Tilt
#print axioms Tilt.plane
#print axioms Tilt.band
#print axioms Tilt.rotated
#print axioms Tilt.bilinear
#print axioms Tilt.parts
#print axioms Tilt.cross
#print axioms Tilt.half
#print axioms Tilt.comparison
#print axioms Tilt.grows
