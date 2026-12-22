import ArcLine
noncomputable section
open Real Subtick
namespace NoDirect

variable {ι : Type*} [Fintype ι] {a : ℝ} {u : ι → ℝ} {w : ι → ℂ}

def transition (u : ι → ℝ) (w : ι → ℂ) (a : ℝ) :=
  ∑ i, w i * wave (2*(u i*a))

def entry (u : ι → ℝ) (w : ι → ℂ) := ∑ i, w i * (u i : ℂ)

theorem subtract (u : ι → ℝ) (a : ℝ) (o : ∑ i, w i = 0) :
    (∑ i, w i * ArcLine.deviation a (u i)) =
      transition u w a - (Complex.I * ↑(sin (2*a))) * entry u w := by
  have e (i : ι) : w i * (Complex.I * ↑(u i*sin (2*a))) =
      (Complex.I * ↑(sin (2*a))) * (w i * ↑(u i)) := by push_cast; ring
  simp only [ArcLine.deviation,transition,entry,mul_sub,Finset.sum_sub_distrib,
    e,← Finset.sum_mul,o,zero_mul,sub_zero,← Finset.mul_sum]

theorem estimate (aa : 0 ≤ a) (top : a ≤ π/2) (cap : ∀ i, |u i| ≤ 1)
    (mass : ∑ i, ‖w i‖ ≤ 1) (o : ∑ i, w i = 0) :
    ‖transition u w a‖ ≤ sin a^2 + |sin (2*a)| * ‖entry u w‖ := by
  have k : ‖∑ i, w i * ArcLine.deviation a (u i)‖ ≤ sin a^2 := by
    calc
      _ ≤ ∑ i, ‖w i * ArcLine.deviation a (u i)‖ := norm_sum_le _ _
      _ ≤ ∑ i, ‖w i‖ * sin a^2 := by
        apply Finset.sum_le_sum
        intro i _
        rw [norm_mul]
        exact mul_le_mul_of_nonneg_left (ArcLine.ceiling aa top (cap i)) (norm_nonneg _)
      _ ≤ _ := by
        rw [← Finset.sum_mul]
        simpa only [one_mul] using mul_le_mul_of_nonneg_right mass (sq_nonneg (sin a))
  rw [subtract u a o] at k
  have y := norm_sub_le (transition u w a - (Complex.I * ↑(sin (2*a))) * entry u w)
    (-((Complex.I * ↑(sin (2*a))) * entry u w))
  rw [sub_neg_eq_add,sub_add_cancel,norm_neg,norm_mul,norm_mul,Complex.norm_I,
    one_mul,Complex.norm_real,Real.norm_eq_abs] at y
  exact y.trans (add_le_add_left k _)

theorem speed (aa : 0 ≤ a) (top : a ≤ π/2) (cap : ∀ i, |u i| ≤ 1)
    (mass : ∑ i, ‖w i‖ ≤ 1) (o : ∑ i, w i = 0) (no : entry u w = 0) :
    ‖transition u w a‖^2 ≤ sin a^4 := by
  have e := estimate aa top cap mass o
  rw [no,norm_zero,mul_zero,add_zero] at e
  simpa only [← pow_mul] using pow_le_pow_left₀ (norm_nonneg _) e 2

theorem third (cap : ∀ i, |u i| ≤ 1) (mass : ∑ i, ‖w i‖ ≤ 1)
    (o : ∑ i, w i = 0) (no : entry u w = 0) :
    ‖transition u w (π/6)‖^2 ≤ 1/16 := by
  have e := speed (a:=π/6) (by positivity) (by linarith [pi_pos]) cap mass o no
  rw [sin_pi_div_six] at e
  norm_num at e
  exact e

theorem overlap (x y : ι → ℂ) (nx : ∑ i, ‖x i‖^2 = 1) (ny : ∑ i, ‖y i‖^2 = 1) :
    ∑ i, ‖star (y i) * x i‖ ≤ 1 := by
  have s (i : ι) : 2*‖star (y i) * x i‖ ≤ ‖x i‖^2 + ‖y i‖^2 := by
    rw [norm_mul,norm_star]
    nlinarith [sq_nonneg (‖x i‖-‖y i‖)]
  have g := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => s i)
  rw [← Finset.mul_sum,Finset.sum_add_distrib,nx,ny] at g
  linarith

end NoDirect

#print axioms NoDirect.subtract
#print axioms NoDirect.estimate
#print axioms NoDirect.speed
#print axioms NoDirect.third
#print axioms NoDirect.overlap
