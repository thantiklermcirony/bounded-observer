import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Analysis.InnerProductSpace.Orthonormal

/-!
R343. The internal phase average. The auxiliary register starts in a
pure state c and S is its fixed reversible advance. Orthogonality of
the first N+1 powers is necessary and sufficient for zero cross terms.
-/
namespace Counter343
noncomputable section
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
  {S : H ≃ₗᵢ[ℂ] H} {c : H} {N : ℕ}

theorem gap {i j : ℕ} (ij : i ≤ j) :
    ⟪(S^i) c,(S^j) c⟫_ℂ = ⟪c,(S^(j-i)) c⟫_ℂ := by
  calc
    _ = ⟪(S^i) c,(S^i) ((S^(j-i)) c)⟫_ℂ := by
      change _ = ⟪(S^i) c,((S^i) * (S^(j-i))) c⟫_ℂ
      rw [← pow_add, Nat.add_sub_of_le ij]
    _ = _ := (S^i).inner_map_map _ _

theorem zero_iff :
    (∀ j : ℕ, 0 < j → j ≤ N → ⟪c,(S^j) c⟫_ℂ = 0) ↔
    Pairwise (fun i j : Fin (N+1) => ⟪(S^i.val) c,(S^j.val) c⟫_ℂ = 0) := by
  constructor
  · intro zero i j h
    rcases lt_or_gt_of_ne h with ij|ji
    · rw [gap (show i.val ≤ j.val from ij.le)]
      exact zero _ (by omega) (by omega)
    · rw [inner_eq_zero_symm, gap (show j.val ≤ i.val from ji.le)]
      exact zero _ (by omega) (by omega)
  · intro apart j h hj
    have q := apart (show (0 : Fin (N+1)) ≠ ⟨j,by omega⟩ from by
      intro he
      have := congrArg Fin.val he
      simp at this
      omega)
    simpa using q

theorem minimum [FiniteDimensional ℂ H] (hc : c ≠ 0)
    (zero : ∀ j : ℕ, 0 < j → j ≤ N → ⟪c,(S^j) c⟫_ℂ = 0) :
    N+1 ≤ Module.finrank ℂ H := by
  have nz (i : Fin (N+1)) : (S^i.val) c ≠ 0 := by
    intro h
    exact hc ((S^i.val).injective (h.trans (map_zero _).symm))
  have h := linearIndependent_of_ne_zero_of_inner_eq_zero nz (zero_iff.mp zero)
  simpa using h.fintype_card_le_finrank

theorem wraps {u : ℂ} (hc : ‖c‖ = 1) (e : (S^N) c = u • c) :
    ⟪c,(S^N) c⟫_ℂ = u := by
  rw [e,inner_smul_right,inner_self_eq_norm_sq_to_K,hc]
  simp

end
#print axioms gap
#print axioms zero_iff
#print axioms minimum
#print axioms wraps
end Counter343
