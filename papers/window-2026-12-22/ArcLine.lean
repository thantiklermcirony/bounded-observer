import TwoWaits
noncomputable section
open Real Subtick
namespace ArcLine

variable {a u : ℝ}

theorem chord (aa : 0 ≤ a) (top : a ≤ π/2) (lo : 0 ≤ u) (hi : u ≤ 1) :
    u*sin a ≤ sin (u*a) := by
  simpa using strictConcaveOn_sin_Icc.concaveOn.2 ⟨le_rfl,pi_pos.le⟩
    ⟨aa,by linarith [pi_pos]⟩ (sub_nonneg.mpr hi) lo (by ring)

theorem tilt (aa : 0 ≤ a) (top : a ≤ π/2) (lo : 0 ≤ u) (hi : u ≤ 1) :
    cos a * sin (u*a) ≤ u*sin a*cos (u*a) := by
  have e := chord aa top (sub_nonneg.mpr hi) (by linarith)
  rw [show (1-u)*a=a-u*a by ring,Real.sin_sub] at e
  have v := mul_nonneg (mul_nonneg (sub_nonneg.mpr hi)
    (sin_nonneg_of_nonneg_of_le_pi aa (by linarith [pi_pos]))) (sub_nonneg.mpr (cos_le_one (u*a)))
  linarith

theorem arc (aa : 0 ≤ a) (top : a ≤ π/2) (lo : 0 ≤ u) (hi : u ≤ 1) :
    (cos (2*(u*a)) - cos a ^ 2)^2 + (sin (2*(u*a)) - u*sin (2*a))^2 ≤ (sin a ^ 2)^2 := by
  have s := chord aa top lo hi
  have sa := sin_nonneg_of_nonneg_of_le_pi aa (by linarith [pi_pos])
  have ca := cos_nonneg_of_mem_Icc (show a ∈ Set.Icc (-(π/2)) (π/2) by
    exact ⟨by linarith [pi_pos],top⟩)
  have x := (mul_nonneg lo sa).trans s
  have g := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (mul_nonneg lo sa) s 2) (sq_nonneg (cos a))
  have h := mul_le_mul_of_nonneg_left (tilt aa top lo hi) (mul_nonneg ca x)
  have e := congrArg (fun z : ℝ => z^2) (show sin a^2 = 1-cos a^2 by
    linarith [sin_sq_add_cos_sq a])
  rw [cos_two_mul_eq_one_sub,sin_two_mul,sin_two_mul]
  linarith [congrArg (fun z : ℝ => sin (u*a)^2 * z) (sin_sq_add_cos_sq (u*a))]

def deviation (a u : ℝ) := wave (2*(u*a)) - ((cos a ^ 2 : ℝ) : ℂ) -
  Complex.I * ↑(u*sin (2*a))

theorem ceiling (aa : 0 ≤ a) (top : a ≤ π/2) (range : |u| ≤ 1) :
    ‖deviation a u‖ ≤ sin a^2 := by
  apply (sq_le_sq₀ (norm_nonneg _) (sq_nonneg _)).mp
  have e := arc aa top (abs_nonneg u) range
  rw [deviation,Subtick.form,Complex.sq_norm,Complex.normSq_apply]
  simp only [Complex.sub_re,Complex.add_re,Complex.ofReal_re,Complex.mul_re,Complex.I_re,
    Complex.I_im,Complex.sub_im,Complex.add_im,Complex.ofReal_im,Complex.mul_im,
    zero_mul,mul_zero,one_mul,add_zero,zero_add,sub_zero,← sq]
  norm_num
  rcases le_total 0 u with h|h
  · rw [abs_of_nonneg h] at e
    exact e
  · rw [abs_of_nonpos h,neg_mul,mul_neg,cos_neg,sin_neg,neg_mul] at e
    linarith

end ArcLine

#print axioms ArcLine.chord
#print axioms ArcLine.tilt
#print axioms ArcLine.arc
#print axioms ArcLine.ceiling
