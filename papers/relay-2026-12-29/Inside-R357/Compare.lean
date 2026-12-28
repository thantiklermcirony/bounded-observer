import Echo
import Three

/-! A phase-independent four-reading obstruction. Does not assume
    a dimension bound on the rival linear isometry. -/
namespace Compare357
open Calibrate357 Three357 Echo357
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem normalize (b : ℂ) : ∃ z : ℂ, ‖z‖ = 1 ∧ z*b = (‖b‖ : ℂ) := by
  by_cases h : b = 0
  · exact ⟨1,norm_one,by simp [h]⟩
  exact ⟨(‖b‖:ℂ)/b,by rw [norm_div,Complex.norm_real,Real.norm_eq_abs,
    abs_of_nonneg (norm_nonneg _),div_self (norm_ne_zero_iff.mpr h)],
    div_mul_cancel₀ _ h⟩

def shifted (U : E →ₗᵢ[ℂ] E) (z : ℂ) (h : ‖z‖ = 1) : E →ₗᵢ[ℂ] E where
  toLinearMap := z • U.toLinearMap
  norm_map' x := by
    change ‖z • U x‖ = ‖x‖
    rw [norm_smul,h,one_mul,U.norm_map]

theorem phase_free (U : E →ₗᵢ[ℂ] E) {v : E} (hv : ‖v‖ = 1)
    (lt : ‖inner ℂ v (U v)‖^2 < 1) :
    let p := ‖inner ℂ v (U v)‖^2
    let q := ‖inner ℂ v (U (U v))‖^2
    let s := ‖inner ℂ v (U (U (U v)))‖^2
    let e := ‖inner ℂ v (U (flip v (U v)))‖^2
    0 ≤ defect p q s ∧ defect p q s ≤ 4*budget p q e := by
  obtain ⟨z,hz,fix⟩ := normalize (inner ℂ v (U v))
  let W := shifted U z hz
  have step (x : E) : W x = z • U x := rfl
  have zero : inner ℂ v (W v) = (‖inner ℂ v (U v)‖ : ℂ) := by
    rw [step,inner_smul_right,fix]
  have comm : flip v (z • U v) = z • flip v (U v) := by
    rw [Echo357.flip,Echo357.flip,inner_smul_right,smul_sub,smul_smul]
    congr 2
    ring
  have f := four_readings W hv zero (sub_pos.mpr lt)
  dsimp only at f ⊢
  simp only [step,comm,map_smul,inner_smul_right,norm_mul,hz,one_mul] at f
  exact f

def echoTarget (h : ℝ) (w : ℂ) :=
  2*((1-yes h w 1)^2+(yes h w 1)^2)-yes h w 2

theorem no_match (U : E →ₗᵢ[ℂ] E) {v : E} (hv : ‖v‖ = 1)
    {h : ℝ} {w : ℂ} (hh : 0 < h) (loss : level w < 1)
    (p : ‖inner ℂ v (U v)‖^2 = yes h w 1)
    (q : ‖inner ℂ v (U (U v))‖^2 = yes h w 2)
    (s : ‖inner ℂ v (U (U (U v)))‖^2 = yes h w 3) :
    ‖inner ℂ v (U (flip v (U v)))‖^2 ≠ echoTarget h w := by
  rw [level,←Complex.normSq_eq_norm_sq,Complex.normSq_apply] at loss
  have lo : w.re^2+w.im^2 < 1 := by simpa only [pow_two] using loss
  have lw : w.re < 1 := by nlinarith [sq_nonneg w.im]
  have lt : ‖inner ℂ v (U v)‖^2 < 1 := by
    rw [p,←sub_pos,first]
    exact mul_pos hh (sub_pos.mpr lw)
  have test := phase_free U hv lt
  dsimp only at test
  intro e
  rw [p,q,s,e] at test
  have A : yes h w 1 = 1-h*(1-w.re) := by linarith [first h w]
  have B : yes h w 2 = 1-h*(1-w.re^2+w.im^2) := by linarith [second h w]
  have C : yes h w 3 = 1-h*(1-w.re^3+3*w.re*w.im^2) := by linarith [third h w]
  rw [A,B,C] at test
  apply separation hh lw lo _ test.2
  rw [echoTarget,A,B,budget]
  ring

theorem delayed (U : E →ₗᵢ[ℂ] E) {v : E} (hv : ‖v‖ = 1)
    {a h : ℝ} {z : ℂ} (hh : 0 < h) (ha : Calibrate357.positive a)
    (unit : ‖z‖ = 1) (ne : z ≠ 1)
    (p : ‖inner ℂ v (U v)‖^2 = yes h (response a z) 1)
    (q : ‖inner ℂ v (U (U v))‖^2 = yes h (response a z) 2)
    (s : ‖inner ℂ v (U (U (U v)))‖^2 = yes h (response a z) 3) :
    ‖inner ℂ v (U (flip v (U v)))‖^2 ≠ echoTarget h (response a z) :=
  no_match U hv hh (inside ha unit ne) p q s

end
end Compare357

#print axioms Compare357.normalize
#print axioms Compare357.phase_free
#print axioms Compare357.no_match
#print axioms Compare357.delayed
