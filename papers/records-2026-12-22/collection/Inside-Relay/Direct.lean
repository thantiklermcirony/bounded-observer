import Contrast
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge PhaseWindow NodeAverage
open Immediate MustMeet Writer ThreePorts Subtick Swing Contrast
open scoped InnerProductSpace
namespace Direct

variable {n K : ℕ} {ι : Type*} {X : ι → Space n} {p : Fin n → ℝ} {t : ℝ}

theorem onlyTwo (grid : Grid p X K t) (two : K=2) (i : ι) (j : Fin n) (w : X i j ≠ 0) :
    t * (cost p j - average p X i) = π/2 ∨ t * (cost p j - average p X i) = -(π/2) := by
  subst K
  obtain ⟨l,_,v⟩ := Finset.mem_image.mp (grid i j (by simpa [weight] using
    (sq_pos_of_ne_zero (norm_ne_zero_iff.mpr w))))
  unfold energy at v
  fin_cases l <;> norm_num [node] at v <;> first | (left; linarith) | (right; linarith)

theorem split (grid : Grid p X K t) (two : K=2) (i : ι) (s : ℝ) :
    wave (s*(t*average p X i)) • roll (cost p) (s*t) X 1 i =
      (↑(cos (π*s/2)):ℂ) • X i +
      (↑(sin (π*s/2)):ℂ) • (wave (t*average p X i) • later p t X i) := by
  apply PiLp.ext
  intro j
  let m := average p X i
  let E := cost p j
  change wave (s*(t*m)) * (X i j * phase 1 (s*t) E) =
      ↑(cos (π*s/2)) * X i j + ↑(sin (π*s/2)) * (wave (t*m) * (X i j * phase 1 t E))
  by_cases w : X i j = 0
  · simp [w]
  have id : wave (t*m)*phase 1 t E = wave (-(t*(E-m))) := by
    simpa [show t*m-t*E = -(t*(E-m)) by ring] using combine (t*m) 1 t E
  rw [mul_left_comm,combine,mul_left_comm (wave _),id,show t*m-t*E = -(t*(E-m)) by ring,form,form]
  have u : t*(E-m) = π/2 ∨ t*(E-m) = -(π/2) := onlyTwo grid two i j w
  rcases u with a|a <;> rw [a] <;>
    simp [show s*(π/2) = π*s/2 by ring] <;> ring

theorem read (grid : Grid p X K t) (two : K=2) (i : ι) (s : ℝ)
    (y : Space n) (z : ⟪y,X i⟫_ℂ = 0) :
    chance p t X i y s = line s * ‖⟪y,later p t X i⟫_ℂ‖^2 := by
  unfold chance
  rw [← one_mul ‖_‖, ← Subtick.unit (s*(t*average p X i)),← norm_mul,← inner_smul_right,
    split grid two,inner_add_right,inner_smul_right,z,mul_zero,zero_add,
    inner_smul_right,inner_smul_right,norm_mul,norm_mul,Subtick.unit,one_mul,
    mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs]
  have c := Real.cos_two_mul' (π*s/2)
  rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0)] at c
  rw [line,c]
  congr 1
  linarith [Real.sin_sq_add_cos_sq (π*s/2)]

end Direct

#print axioms Direct.onlyTwo
#print axioms Direct.split
#print axioms Direct.read
