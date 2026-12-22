import WeightTest
noncomputable section
open Real WeightTest ClockFrame
namespace PhaseBudget

theorem width (x : ℝ) : x^2 ≤ (2+|x|) * defect x := by
  have pos : Monotone (fun y : ℝ => y-2+(y+2)*exp (-y)) := by
    apply monotone_of_hasDerivAt_nonneg (f' := fun y => 1-(y+1)*exp (-y))
    · intro y
      convert ((hasDerivAt_id' y).sub_const 2).add
        (((hasDerivAt_id' y).add_const 2).mul (hasDerivAt_id' y).neg.exp) using 1
      simp only [Pi.neg_apply]
      ring
    · intro y
      have b := mul_le_mul_of_nonneg_right (add_one_le_exp y) (exp_pos (-y)).le
      rw [← exp_add,add_neg_cancel,exp_zero] at b
      exact sub_nonneg.mpr b
  have neg : Monotone (fun y : ℝ => 2*(exp y-y-1)-y^2) := by
    apply monotone_of_hasDerivAt_nonneg (f' := fun y => 2*(exp y-y-1))
    · intro y
      convert ((((Real.hasDerivAt_exp y).sub (hasDerivAt_id' y)).sub_const 1).const_mul 2).sub
        ((hasDerivAt_id' y).pow 2) using 1
      norm_num
      ring
    · intro y
      change 0 ≤ 2*(exp y-y-1)
      linarith [add_one_le_exp y]
  rcases le_total 0 x with a|a
  · have h := pos a
    simp only [neg_zero,exp_zero] at h
    rw [abs_of_nonneg a,defect]
    linarith
  · have h := neg (neg_nonneg.mpr a)
    simp only [exp_zero] at h
    calc
      _ ≤ 2 * defect x := by unfold defect; linarith
      _ ≤ _ := mul_le_mul_of_nonneg_right (le_add_of_nonneg_right (abs_nonneg x)) (good x)

def factor (t : ℝ) := 2*(t^2 + |t|)

theorem budget (t x d : ℝ) (h : d ≤ 2) (a : d ≤ |t*x|) (b : 0 ≤ d) :
    d^2 ≤ factor t * defect x := by
  by_cases z : x = 0
  · subst x
    simp only [mul_zero,abs_zero] at a
    rw [le_antisymm a b,defect,neg_zero,exp_zero]
    norm_num
  apply le_of_mul_le_mul_right _ (sq_pos_of_ne_zero z)
  have ht : d^2 ≤ t^2*x^2 := by
    simpa only [sq_abs,mul_pow] using pow_le_pow_left₀ b a 2
  have hd : d^2*|x| ≤ 2*|t| * x^2 := by
    have r := mul_le_mul h a b (by norm_num)
    rw [abs_mul] at r
    have l := mul_le_mul_of_nonneg_right r (abs_nonneg x)
    rw [← mul_assoc, mul_assoc (2 * |t|),abs_mul_abs_self] at l
    simpa only [sq] using l
  calc
    _ ≤ d^2 * ((2+|x|) * defect x) := mul_le_mul_of_nonneg_left (width x) (sq_nonneg d)
    _ = (2*d^2+d^2*|x|) * defect x := by ring
    _ ≤ (2*(t^2*x^2)+2*|t| * x^2) * defect x :=
      mul_le_mul_of_nonneg_right (by linarith) (good x)
    _ = _ := by unfold factor; ring

theorem chord (t a b : ℝ) :
    ‖phase 1 t a - phase 1 t b‖^2 = (2*|sin (t*(b-a)/2)|)^2 := by
  have q (v : ℝ) : phase 1 t v = Complex.exp ((↑(-t*v) : ℂ) * Complex.I) := by
    unfold phase
    congr 1
    push_cast
    ring
  have e : (phase 1 t a * star (phase 1 t b)).re = cos (t*(b-a)) := by
    rw [q,q,Complex.star_def,← Complex.exp_conj,← Complex.exp_add]
    rw [← Complex.exp_ofReal_mul_I_re]
    congr 2
    simp only [map_mul,Complex.conj_ofReal,Complex.conj_I]
    push_cast
    ring
  rw [Complex.sq_norm,Complex.normSq_sub,Complex.normSq_eq_norm_sq,
    Complex.normSq_eq_norm_sq,normPhase,normPhase,← Complex.star_def,e,mul_pow,sq_abs]
  have k := cos_two_mul' (t*(b-a)/2)
  rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0)] at k
  linarith [sin_sq_add_cos_sq (t*(b-a)/2)]

theorem phaseBound (t a b : ℝ) :
    ‖phase 1 t a - phase 1 t b‖^2 ≤ factor t * defect (b-a) := by
  rw [chord]
  apply budget
  · linarith [abs_sin_le_one (t*(b-a)/2)]
  · have h : |sin (t*(b-a)/2)| ≤ |t*(b-a)/2| := Real.abs_sin_le_abs
    rw [abs_div,abs_of_pos (by norm_num : (0:ℝ)<2)] at h
    linarith
  · positivity

end PhaseBudget

#print axioms PhaseBudget.width
#print axioms PhaseBudget.budget
#print axioms PhaseBudget.chord
#print axioms PhaseBudget.phaseBound
