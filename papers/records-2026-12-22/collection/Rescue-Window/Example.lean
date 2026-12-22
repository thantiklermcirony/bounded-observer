import SharedRecord
/-! A whole pulse from an explicit pure state. -/
namespace SameRoom
open Real
noncomputable section

def phase (t : ℝ) := π / 4 - t
def sample (t : ℝ) := record (sin (phase t)) (cos (phase t))

theorem explicit_run (t : ℝ) : runs sample 1 (-1) t := by
  have h : HasDerivAt phase (-1) t := by
    exact (hasDerivAt_id t).const_sub (π/4)
  unfold runs
  simp only [sample, controls, (signals _ _).1, (signals _ _).2,
    (tomography _ _).2.1, (tomography _ _).2.2]
  exact ⟨h.sin.congr_deriv (by ring), h.cos.congr_deriv (by ring)⟩

theorem pulse :
    π/2 = 2 / RescueWindow.returnRate 1 1 *
      (arctan (RescueWindow.returnRate 1 1 / RescueWindow.returnRate 1 1) +
      arctan (RescueWindow.returnRate 1 1 / RescueWindow.returnRate 1 1)) := by
  apply (timed (R := sample) (T := π/2) one_pos one_pos ?_ ?_ ?_).2
  · simp only [sample,read,(tomography _ _).2.1,(tomography _ _).2.2,
      phase,sub_zero,← tan_eq_sin_div_cos,tan_pi_div_four,sqrt_one]
  · simp only [sample,read,(tomography _ _).2.1,(tomography _ _).2.2,
      phase,show π/4-π/2 = -(π/4) by ring,← tan_eq_sin_div_cos,
      tan_neg,tan_pi_div_four,sqrt_one]
  · intro t ht
    rw [Set.uIcc_of_le (by positivity : (0:ℝ) ≤ π/2)] at ht
    refine ⟨explicit_run t,⟨_,_,rfl⟩,?_⟩
    rw [sample,(tomography _ _).2.2]
    unfold phase
    have hp := Real.pi_pos
    exact (cos_pos_of_mem_Ioo ⟨by linarith [ht.2],by linarith [ht.1]⟩).ne'

#print axioms explicit_run
#print axioms pulse
end
end SameRoom
