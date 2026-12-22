import Mathlib
namespace Decision

variable {A : Type} [Fintype A]

/-- A rule accepts the signal with probability f after seeing a sign word. -/
noncomputable def risk (p q f : A → ℝ) : ℝ :=
  (∑ x, (p x * (1 - f x) + q x * f x)) / 2

theorem lower (p q f : A → ℝ) (hf : ∀ x, 0 ≤ f x ∧ f x ≤ 1) :
    (∑ x, min (p x) (q x))/2 ≤ risk p q f := by
  unfold risk
  apply div_le_div_of_nonneg_right _ (by norm_num)
  apply Finset.sum_le_sum
  intro i _
  obtain ⟨l,h⟩ := hf i
  rcases le_total (p i) (q i) with a|a
  · rw [min_eq_left a]
    nlinarith
  · rw [min_eq_right a]
    nlinarith

theorem optimal (p q : A → ℝ) :
    risk p q (fun x => if q x ≤ p x then 1 else 0) = (∑ x, min (p x) (q x))/2 := by
  unfold risk
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  dsimp only
  split_ifs with a
  · simp [min_eq_right a]
  · simp [min_eq_left (le_of_not_ge a)]

theorem pure [DecidableEq A] (good : A) (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) :
    (∑ x : A, min (if x=good then (1:ℝ) else 0) u)/2 = u/2 := by
  have point (x : A) :
      min (if x=good then (1:ℝ) else 0) u = if x=good then u else 0 := by
    split_ifs
    · exact min_eq_right hi
    · exact min_eq_left lo
  simp_rw [point]
  simp

theorem twenty : ((1:ℝ)/2)^20/2=1/2097152 := by norm_num

end Decision

#print axioms Decision.lower
#print axioms Decision.optimal
#print axioms Decision.pure
#print axioms Decision.twenty
