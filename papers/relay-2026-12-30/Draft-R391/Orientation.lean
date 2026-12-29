import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local to global alignment of hidden signs, in any real inner product space. -/
namespace Orientation391

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem gap (v x : E) (u : ‖x‖ = 1) :
    ‖v - inner ℝ v x • x‖^2 = ‖v‖^2 - (inner ℝ v x)^2 := by
  rw [norm_sub_sq_real, real_inner_smul_right, norm_smul, u,
      Real.norm_eq_abs, mul_one, sq_abs]
  ring

theorem saturate (v x : E) (u : ‖x‖ = 1) (h : ‖v‖^2 = (inner ℝ v x)^2) :
    v = inner ℝ v x • x := by
  have e := gap v x u
  rw [h, sub_self, sq_eq_zero_iff, norm_eq_zero] at e
  exact sub_eq_zero.mp e

theorem align (v x y : E) (a b : ℝ) (hv : v ≠ 0)
    (ux : ‖x‖ = 1) (uy : ‖y‖ = 1) (i : v = a • x) (j : v = b • y) :
    (a = b ∧ x = y) ∨ (a = -b ∧ x = -y) := by
  have ne : a ≠ 0 := by
    intro e
    rw [e, zero_smul] at i
    exact hv i
  have eq := congrArg norm (i.symm.trans j)
  rw [norm_smul, norm_smul, ux, uy, Real.norm_eq_abs, Real.norm_eq_abs,
      mul_one, mul_one] at eq
  rcases abs_eq_abs.mp eq with s|s
  · left
    refine ⟨s, smul_right_injective E ne ?_⟩
    exact i.symm.trans (s.symm ▸ j : v = a • y)
  · right
    refine ⟨s, smul_right_injective E ne ?_⟩
    change a • x = a • (-y)
    rw [← i, s, neg_smul, smul_neg, neg_neg]
    exact j

theorem approxAlign (v x y : E) (a b : ℝ) :
    |a| * ‖x - y‖ ≤ ‖v - a • x‖ + ‖v - b • y‖ + |a-b| * ‖y‖ := by
  have e := norm_sub_le_norm_sub_add_norm_sub (a • x) v (a • y)
  have g := norm_sub_le_norm_sub_add_norm_sub v (b • y) (a • y)
  rw [← smul_sub, norm_smul, Real.norm_eq_abs, norm_sub_rev (a • x) v] at e
  rw [norm_sub_rev (b • y) _, ← sub_smul, norm_smul, Real.norm_eq_abs] at g
  linarith

theorem correlation (x y : E) (ux : ‖x‖ = 1) (uy : ‖y‖ = 1) :
    ‖x - y‖^2 = 2 * (1 - inner ℝ x y) := by
  rw [norm_sub_sq_real, ux, uy]
  ring

variable {ι : Type*}

theorem component (s : ι → E) (R : ι → ι → Prop)
    (edge : ∀ i j, R i j → ∃ v : E, ∃ a b : ℝ, v ≠ 0 ∧ v = a • s i ∧ v = b • s j)
    (u : ∀ i, ‖s i‖ = 1) {i j : ι} (p : Relation.ReflTransGen R i j) :
    s i = s j ∨ s i = -s j := by
  induction p with
  | refl => exact Or.inl rfl
  | @tail k l _ e ih =>
    obtain ⟨v,a,b,hv,i1,i2⟩ := edge k l e
    rcases align _ _ _ _ _ hv (u k) (u l) i1 i2 with ⟨_,d⟩|⟨_,d⟩
    · rw [d] at ih
      exact ih
    · rw [d,neg_neg] at ih
      exact ih.symm

end Orientation391
#print axioms Orientation391.gap
#print axioms Orientation391.saturate
#print axioms Orientation391.align
#print axioms Orientation391.approxAlign
#print axioms Orientation391.correlation
#print axioms Orientation391.component
