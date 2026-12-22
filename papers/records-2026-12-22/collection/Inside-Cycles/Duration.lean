import Dual
noncomputable section
open Real

namespace Band

variable {I : Type*} [Fintype I]

/-- Exact separation of wave packets with frequencies 1/2,1/3,1/4
forces the first three cosine moments of the spectral measure to vanish. -/
def silent (w t : I → ℝ) : Prop :=
  (∑ i, w i * cos (t i)) = 0 ∧
  (∑ i, w i * cos (2*t i)) = 0 ∧
  (∑ i, w i * cos (3*t i)) = 0

theorem witness (x a b : ℝ) (ha : a^2 = 1/2) :
    (cos x - b)*(cos x - a)^2 =
    -(a+b) + (1 + 2*a*b + 1/4)*cos x - (a+b/2)*cos (2*x) + cos (3*x)/4 := by
  rw [cos_two_mul,cos_three_mul]
  linear_combination (cos x - b) * ha

theorem length (w rate : I → ℝ) (pos : ∀ i, 0 ≤ w i) (unit : (∑ i, w i) = 1)
    (lim : ∀ i, |rate i| ≤ 1) (T : ℝ) (hT : 0 ≤ T)
    (h : silent w (fun i => T * rate i / 12)) : 9*π ≤ T := by
  by_contra! short
  let a := Real.sqrt 2/2
  have ha : a^2 = 1/2 := by
    unfold a
    rw [div_pow, Real.sq_sqrt (by norm_num)]
    norm_num
  let b := Real.cos (T/12)
  have outside : -a < b := by
    have c : Real.cos (π - π/4) = -a := by rw [cos_pi_sub,cos_pi_div_four]
    rw [← c]
    exact Real.cos_lt_cos_of_nonneg_of_le_pi (by linarith) (by linarith [pi_pos]) (by linarith)
  let t := fun i => T * rate i / 12
  have supported (i : I) : b ≤ cos (t i) := by
    rw [← cos_abs]
    apply Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [pi_pos])
    dsimp [t]
    rw [abs_div,abs_mul,abs_of_nonneg hT,abs_of_pos (by norm_num : (0:ℝ) < 12)]
    exact div_le_div_of_nonneg_right (mul_le_of_le_one_right hT (lim i)) (by norm_num)
  obtain ⟨l,m,r⟩ := h
  let y := fun i => cos (t i)
  have high : (∑ i, w i * ((y i-b)*(y i-a)^2)) = -(a+b) := by
    have f (i : I) : w i * ((y i-b)*(y i-a)^2) =
        -(a+b)*w i + (1+2*a*b+1/4)*(w i * cos (t i)) -
        (a+b/2)*(w i * cos (2*t i)) + (1/4)*(w i * cos (3*t i)) := by
      rw [show y i = cos (t i) from rfl,witness _ _ _ ha]
      ring
    simp only [f,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
      t,l,m,r,unit]
    ring
  have low : 0 ≤ ∑ i, w i * ((y i-b)*(y i-a)^2) :=
    Finset.sum_nonneg fun i _ => mul_nonneg (pos i)
      (mul_nonneg (sub_nonneg.mpr (supported i)) (sq_nonneg _))
  linarith


def levels : Fin 4 → ℝ := ![-1,-1/3,1/3,1]

theorem attained :
    (∑ _ : Fin 4, (1/4 : ℝ)) = 1 ∧
    (∀ i, |levels i| ≤ 1) ∧ silent (fun _ => 1/4) (fun i => 9*π * levels i / 12) := by
  refine ⟨by norm_num,?_,?_⟩
  · intro i
    fin_cases i <;> norm_num [levels]
  · have e : cos (9*π/4) = cos (π/4) := by
      rw [show 9*π/4=π/4+2*π by ring,cos_add_two_pi]
    have a : cos (3*π/4) = -cos (π/4) := by
      rw [show 3*π/4=π-π/4 by ring,cos_pi_sub]
    have b : cos (3*π/2) = 0 := by
      rw [show 3*π/2=π/2+π by ring,cos_add_pi,cos_pi_div_two,neg_zero]
    have h : (fun i => 9*π * levels i / 12) =
        (![-(3*π/4),-(π/4),π/4,3*π/4] : Fin 4 → ℝ) := by
      funext i
      fin_cases i <;> simp [levels] <;> ring
    rw [h]
    norm_num [silent,Fin.sum_univ_succ,mul_neg,cos_neg,
      show 2*(3*π/4)=3*π/2 by ring,show 2*(π/4)=π/2 by ring,
      show 3*(3*π/4)=9*π/4 by ring,show 3*(π/4)=3*π/4 by ring,a,b,e,cos_pi_div_two]

end Band

#print axioms Band.witness
#print axioms Band.length
#print axioms Band.attained
