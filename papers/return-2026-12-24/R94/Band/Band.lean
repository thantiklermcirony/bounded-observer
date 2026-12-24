import Mathlib

/-! A conservative band budget for the explicit meV example. -/
namespace BO94.Band
noncomputable section

def contribution (L H E : ℝ) : ℝ := if L ≤ E ∧ E ≤ H then E else 0

theorem inside {x y L H s : ℝ} (hl : 0 ≤ L) (h1 : x ≤ H) (h2 : y ≤ H)
    (h3 : s ≤ x+y) (h4 : 2*L < s) :
    s-L ≤ contribution L H x + contribution L H y := by
  unfold contribution
  split_ifs with h k k
  · linarith
  · have hy : y < L := by by_contra! hc; exact k ⟨hc,h2⟩
    linarith
  · have hx : x < L := by by_contra! hc; exact h ⟨hc,h1⟩
    linarith
  · have hx : x < L := by by_contra! hc; exact h ⟨hc,h1⟩
    have hy : y < L := by by_contra! hc; exact k ⟨hc,h2⟩
    linarith

def chosen (M u : ℝ) : Prop :=
  (M=48 ∧ u=45/2) ∨ (M=36 ∧ u=16) ∨
  (M=144 ∧ u=135/2) ∨ (M=60 ∧ u=96/5)

theorem minimum {M u x y : ℝ} (hc : chosen M u)
    (hx : x ≤ u) (hy : y ≤ u) (hs : 2*u/3 ≤ x+y) :
    (13/100)*M ≤ contribution 5 80 x + contribution 5 80 y := by
  obtain ⟨h,h',h''⟩ : u ≤ 80 ∧ 2*5 < 2*u/3 ∧ (13/100)*M ≤ 2*u/3-5 := by
    rcases hc with h | h | h | h <;> rcases h with ⟨rfl,rfl⟩ <;> norm_num
  exact h''.trans (inside (by norm_num) (hx.trans h) (hy.trans h) hs h')

theorem allowance {ι : Type*} [Fintype ι] (w M u x y : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hc : ∀ i, chosen (M i) (u i))
    (hx : ∀ i, x i ≤ u i) (hy : ∀ i, y i ≤ u i) (hs : ∀ i, 2*u i/3 ≤ x i+y i)
    (hj : 4832000 * (∑ i, w i * (contribution 5 80 (x i)+contribution 5 80 (y i))) ≤ 28) :
    ∑ i, w i*M i < 45/1000000 := by
  have h : (13/100) * ∑ i, w i*M i ≤
      ∑ i, w i * (contribution 5 80 (x i)+contribution 5 80 (y i)) := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (minimum (hc i) (hx i) (hy i) (hs i)) (hw i)
  linarith

#print axioms inside
#print axioms minimum
#print axioms allowance
end
end BO94.Band
