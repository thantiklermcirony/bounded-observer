import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Score432

open Finset
open scoped RealInnerProductSpace
variable {E ι : Type*} [NormedAddCommGroup E]

def cost (h : ℝ) (L : E → E) (A B S : E) : ℝ :=
  ‖S-A‖^2 + h^2 * ‖L S-B‖^2

theorem nonnegative (h : ℝ) (L : E → E) (A B S : E) :
    0 ≤ cost h L A B S :=
  add_nonneg (sq_nonneg _) (mul_nonneg (sq_nonneg _) (sq_nonneg _))

theorem exactCost {h : ℝ} (hh : h ≠ 0) (L : E → E) (A B S : E) :
    cost h L A B S = 0 ↔ S = A ∧ L A = B := by
  unfold cost
  constructor
  · intro H
    have h₁ : ‖S-A‖^2 = 0 := by
      linarith [sq_nonneg ‖S-A‖, mul_nonneg (sq_nonneg h) (sq_nonneg ‖L S-B‖)]
    have h₂ : ‖L S-B‖^2 = 0 :=
      (mul_eq_zero.mp (show h^2 * ‖L S-B‖^2 = 0 by linarith)).resolve_left (pow_ne_zero 2 hh)
    have hs : S = A := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h₁))
    rw [hs] at h₂
    exact ⟨hs, sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h₂))⟩
  · rintro ⟨rfl,H⟩
    simp [H]

theorem pooled {h : ℝ} (hh : h ≠ 0) (L : E → E) (s : Finset ι) (A B S : ι → E) :
    (∑ i ∈ s, cost h L (A i) (B i) (S i)) = 0 ↔
    ∀ i ∈ s, S i = A i ∧ L (A i) = B i := by
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => nonnegative h L (A i) (B i) (S i))]
  simp only [exactCost hh]

theorem expansion [InnerProductSpace ℝ E] (h : ℝ) (L : E → E) (A B S : E) :
    cost h L A B S =
    ‖A‖^2 + h^2 * ‖B‖^2 + ‖S‖^2 - 2 * ⟪S,A⟫ +
    h^2 * ‖L S‖^2 - 2*h^2*⟪L S,B⟫ := by
  unfold cost
  rw [norm_sub_sq_real, norm_sub_sq_real]
  ring

theorem timeBound (a b h t c : ℝ) :
    ((2+c*t)*a + t*(h*b))^2 ≤ ((2+c*t)^2+t^2)*(a^2+h^2*b^2) := by
  linarith only [sq_nonneg ((2+c*t)*(h*b) - t*a)]

theorem lagMass (m : ℝ) (hm : 0 ≤ m) (hn : m ≤ 2) :
    (1+m)^2 ≤ 1+4*m := by
  nlinarith

theorem quadratic (b d e : ℝ) (h : b^2 ≤ d + e*b) :
    (2*b-e)^2 ≤ e^2+4*d := by
  linarith

theorem polarCost (s t : ℝ) (h : t ≤ s) :
    2*(1-s) ≤ 2*(1-t) := by linarith

end Score432

#print axioms Score432.nonnegative
#print axioms Score432.exactCost
#print axioms Score432.pooled
#print axioms Score432.expansion
#print axioms Score432.timeBound
#print axioms Score432.lagMass
#print axioms Score432.quadratic
#print axioms Score432.polarCost
