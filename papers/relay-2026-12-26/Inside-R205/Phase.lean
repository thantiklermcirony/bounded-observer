import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Phase
open scoped InnerProductSpace

variable {H : Type*} [NormedAddCommGroup H]

theorem contrast {u v x y : H} {a b : ℝ}
    (hu : ‖u-x‖ ≤ a) (hv : ‖v-y‖ ≤ b) :
    |‖u-v‖ - ‖x-y‖| ≤ a+b := by
  apply (abs_norm_sub_norm_le _ _).trans
  rw [show u-v-(x-y)=u-x-(v-y) by abel]
  exact (norm_sub_le _ _).trans (add_le_add hu hv)

theorem collision {u v x y : H} {a b : ℝ}
    (hu : ‖u-x‖ ≤ a) (hv : ‖v-y‖ ≤ b)
    (signal : a+b < ‖u-v‖) : x ≠ y := by
  intro h
  have w := (abs_le.mp (contrast hu hv)).2
  rw [h, sub_self, norm_zero, sub_zero] at w
  exact (not_lt.mpr w) signal

variable [InnerProductSpace ℂ H]

theorem amplitude {u v x y : H} {a b : ℝ}
    (hu : ‖u-x‖ ≤ a) (hv : ‖v-y‖ ≤ b) :
    ‖⟪u,v⟫_ℂ-⟪x,y⟫_ℂ‖ ≤ a*‖y‖ + ‖x‖*b + a*b := by
  have pos : 0 ≤ a := (norm_nonneg _).trans hu
  have id : ⟪u,v⟫_ℂ-⟪x,y⟫_ℂ = ⟪u-x,y⟫_ℂ+⟪x,v-y⟫_ℂ+⟪u-x,v-y⟫_ℂ := by
    simp only [inner_sub_left, inner_sub_right]
    ring
  rw [id]
  have bound : ‖⟪u-x,v-y⟫_ℂ‖ ≤ a*b :=
    (norm_inner_le_norm _ _).trans (mul_le_mul hu hv (norm_nonneg _) pos)
  refine (norm_add_le _ _).trans (add_le_add ?_ bound)
  exact (norm_add_le _ _).trans (add_le_add
    ((norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_right hu (norm_nonneg _)))
    ((norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left hv (norm_nonneg _))))

theorem difference (u v : H) :
    (‖u+v‖^2 - ‖u-v‖^2)/4 = (⟪u,v⟫_ℂ).re := by
  rw [norm_add_sq (𝕜 := ℂ), norm_sub_sq (𝕜 := ℂ)]
  simp only [RCLike.re_to_complex]
  ring

theorem quadrature (u v : H) :
    (‖u+(-Complex.I) • v‖^2 - ‖u-(-Complex.I) • v‖^2)/4 = (⟪u,v⟫_ℂ).im := by
  rw [difference, inner_smul_right]
  simp

theorem rate {p q a b e L : ℝ} (hp : |p-a| ≤ e) (hq : |q-b| ≤ e) :
    |L^2*(p-q)/4-L^2*(a-b)/4| ≤ L^2*e/2 := by
  have s : |p-q-(a-b)| ≤ 2*e := by
    rw [show p-q-(a-b) = p-a-(q-b) by ring]
    linarith [abs_sub (p-a) (q-b)]
  rw [show L^2*(p-q)/4-L^2*(a-b)/4 = L^2/4*(p-q-(a-b)) by ring,
    abs_mul, abs_of_nonneg (show 0 ≤ L^2/4 by positivity)]
  linarith [mul_le_mul_of_nonneg_left s (sq_nonneg L)]

end Phase

#print axioms Phase.contrast
#print axioms Phase.collision
#print axioms Phase.amplitude
#print axioms Phase.difference
#print axioms Phase.quadrature
#print axioms Phase.rate
