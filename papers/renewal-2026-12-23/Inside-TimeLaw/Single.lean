import Gain
namespace Single

noncomputable def x (m e : ℝ) := 1/(m^2+1)+4*m^4*e/(m^2+1)^3
noncomputable def y (m e : ℝ) := 1/(m^2+1)+4*m^4*(1-e)/(m^2+1)^3
noncomputable def ceiling (m : ℝ) := ((m+1)/(m-1))^2

theorem separated {m : ℝ} (p : 1 < m) :
    Gain.All ((m^2+1)/(2*m)) 1 (-1) 0 ((m+1)/(m-1)) := by
  have pos : 0 < m := by linarith
  have h : 0 < m-1 := by linarith
  have k : 1 ≤ (m+1)/(m-1) := (one_le_div h).mpr (by linarith)
  rw [Gain.sharp (by positivity) k (by norm_num)]
  apply le_of_eq
  field_simp
  ring

theorem ideal (m : ℝ) :
    1-m^2/(m^2+1)=x m 0 ∧
    1-m^2/(m^2+1)*((m^2-1)/(m^2+1))^2=y m 0 := by
  unfold x y
  constructor <;> field_simp <;> ring

theorem mixture (m e : ℝ) :
    (1-e)*x m 0 + e*y m 0=x m e ∧
    (1-e)*y m 0 + e*x m 0=y m e := by
  unfold x y
  constructor <;> ring

theorem criterion {m e : ℝ} (h : 1 < m) :
    ceiling m*x m e < y m e ↔
    3*m^4+2*m^2+1 < m^3*(m^2+1)*(1-2*e) := by
  have pos : 0< m := by linarith
  have d : 0< m-1 := by linarith
  rw [← sub_pos,← sub_pos (b:=3*m^4+2*m^2+1)]
  have id : y m e - ceiling m*x m e =
      4*m/((m-1)^2*(m^2+1)^3)*(m^3*(m^2+1)*(1-2*e)-(3*m^4+2*m^2+1)) := by
    unfold x y ceiling
    field_simp
    ring
  rw [id]
  exact mul_pos_iff_of_pos_left (by positivity)

theorem detects {m e : ℝ} (h : 1 < m) (strong : 3< m*(1-2*e)) :
    ceiling m*x m e < y m e := by
  rw [criterion h]
  have z : 0 < m := by linarith
  have t := mul_lt_mul_of_pos_left strong (show 0< m^2*(m^2+1) by positivity)
  nlinarith

theorem any_link {e : ℝ} (p : e<1/2) :
    ∃ m : ℕ, 1 < (m : ℝ) ∧ ceiling m*x m e < y m e := by
  obtain ⟨m,h⟩ := exists_nat_gt (max 1 (3/(1-2*e)))
  have z := lt_of_le_of_lt (le_max_left _ _) h
  exact ⟨m,z,detects z ((div_lt_iff₀ (by linarith : 0<1-2*e)).mp
    (lt_of_le_of_lt (le_max_right _ _) h))⟩

theorem example_five : x 5 (1/10)=463/8788 ∧ y 5 (1/10)=1463/8788 ∧
    ceiling 5 = 9/4 ∧ ceiling 5*x 5 (1/10) < y 5 (1/10) := by
  norm_num [x,y,ceiling]

theorem boundary (e : ℝ) :
    (∀ m : ℕ, 1 < (m : ℝ) → y m e ≤ ceiling m * x m e) ↔ 1/2 ≤ e := by
  constructor
  · intro h
    by_contra! bad
    obtain ⟨m,p,q⟩ := any_link bad
    exact (not_lt_of_ge (h m p)) q
  · intro h m p
    apply le_of_not_gt
    rw [criterion p]
    have z : 0 < (m : ℝ) := by linarith
    have u := mul_nonpos_of_nonneg_of_nonpos
      (show (0 : ℝ) ≤ (m:ℝ)^3*((m:ℝ)^2+1) by positivity)
      (show 1-2*e ≤ 0 by linarith)
    nlinarith [sq_nonneg ((m:ℝ)^2)]

end Single

#print axioms Single.separated
#print axioms Single.ideal
#print axioms Single.mixture
#print axioms Single.criterion
#print axioms Single.detects
#print axioms Single.any_link
#print axioms Single.example_five
#print axioms Single.boundary
