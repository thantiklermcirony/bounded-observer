import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Ring

/-!
Finite tests of loop actions on a given unit vector. The conclusion is
pointwise fixation of the vector. It does not assert operator equality.
-/

namespace TransferLoops

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {L : Type*} [Fintype L]

/-- The one-loop defect for two unit endpoints. -/
theorem unit_defect {ψ η : E} (hψ : ‖ψ‖ = 1) (hη : ‖η‖ = 1) :
    1 - (⟪ψ, η⟫_ℂ).re = ‖η - ψ‖ ^ 2 / 2 := by
  rw [norm_sub_rev, @norm_sub_sq ℂ, hψ, hη]
  change 1 - (⟪ψ, η⟫_ℂ).re = (1 ^ 2 - 2 * (⟪ψ, η⟫_ℂ).re + 1 ^ 2) / 2
  ring

noncomputable def defect (ψ : E) (U : L → E → E) (w : L → ℝ) : ℝ :=
  ∑ j, w j * (1 - (⟪ψ, U j ψ⟫_ℂ).re)

variable {ψ : E} {U : L → E → E} {w : L → ℝ}

/-- Equality holds even before imposing signs on the real weights. -/
theorem defect_eq (hψ : ‖ψ‖ = 1) (hU : ∀ j v, ‖U j v‖ = ‖v‖) (w : L → ℝ) :
    defect ψ U w = (∑ j, w j * ‖U j ψ - ψ‖ ^ 2) / 2 := by
  unfold defect
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro j _
  rw [unit_defect hψ ((hU j ψ).trans hψ), mul_div_assoc]

theorem defect_nonneg (hψ : ‖ψ‖ = 1) (hU : ∀ j v, ‖U j v‖ = ‖v‖)
    (hw : ∀ j, 0 ≤ w j) : 0 ≤ defect ψ U w := by
  rw [defect_eq hψ hU]
  exact div_nonneg (Finset.sum_nonneg fun j _ =>
    mul_nonneg (hw j) (sq_nonneg _)) zero_le_two

/-- A single moved vector certifies a quantitative lower bound. -/
theorem one_loop_bound (hψ : ‖ψ‖ = 1) (hU : ∀ j v, ‖U j v‖ = ‖v‖)
    (hw : ∀ j, 0 ≤ w j) (i : L) :
    w i * ‖U i ψ - ψ‖ ^ 2 ≤ 2 * defect ψ U w := by
  rw [defect_eq hψ hU, mul_div_cancel₀ _ (two_ne_zero : (2 : ℝ) ≠ 0)]
  exact Finset.single_le_sum (f := fun j => w j * ‖U j ψ - ψ‖ ^ 2)
    (fun j _ => mul_nonneg (hw j) (sq_nonneg _)) (Finset.mem_univ i)

theorem defect_zero_iff (hψ : ‖ψ‖ = 1) (hU : ∀ j v, ‖U j v‖ = ‖v‖)
    (hw : ∀ j, 0 < w j) : defect ψ U w = 0 ↔ ∀ j, U j ψ = ψ := by
  constructor
  · intro h i
    have b := one_loop_bound hψ hU (fun j => (hw j).le) i
    rw [h, mul_zero] at b
    by_contra moved
    exact (not_lt_of_ge b) (mul_pos (hw i)
      (pow_pos (norm_pos_iff.mpr (sub_ne_zero.mpr moved)) 2))
  · intro fixed
    rw [defect_eq hψ hU]
    simp [fixed]

theorem defect_positive_iff (hψ : ‖ψ‖ = 1) (hU : ∀ j v, ‖U j v‖ = ‖v‖)
    (hw : ∀ j, 0 < w j) : 0 < defect ψ U w ↔ ∃ j, U j ψ ≠ ψ := by
  rw [lt_iff_le_and_ne, and_iff_right (defect_nonneg hψ hU (fun j => (hw j).le)),
    ne_comm, Ne, defect_zero_iff hψ hU hw, not_forall]

omit [InnerProductSpace ℂ E] in
/-- A finite path controls endpoint displacement, with no linearity needed. -/
theorem path_bound (p : ℕ → E) (n : ℕ) :
    ‖p n - p 0‖ ≤ ∑ k ∈ Finset.range n, ‖p (k+1) - p k‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    calc
      ‖p (n+1) - p 0‖ = ‖(p n - p 0) + (p (n+1) - p n)‖ := by
        rw [add_comm (p n - p 0), sub_add_sub_cancel]
      _ ≤ ‖p n - p 0‖ + ‖p (n+1) - p n‖ := norm_add_le _ _
      _ ≤ _ := add_le_add_left ih _

#print axioms unit_defect
#print axioms defect_eq
#print axioms defect_nonneg
#print axioms one_loop_bound
#print axioms defect_zero_iff
#print axioms defect_positive_iff
#print axioms path_bound

end TransferLoops
