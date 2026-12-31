import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel

namespace Inside524.Period

open Module
open scoped InnerProductSpace

variable {A E I : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℂ E]

theorem apart (T d : ℕ) (a : ℤ → A) (v : I → ℤ → E)
    (mismatch : ∀ h : ℤ, 0 < h → h < d →
      ∃ k : ℤ, -(T : ℤ) ≤ k ∧ k+h ≤ T ∧ a k ≠ a (k+h))
    (shift : ∀ x y i j k, ⟪v x i,v y j⟫_ℂ = ⟪v x (i+k),v y (j+k)⟫_ℂ)
    (read : ∀ x y (i j : ℤ), -(T : ℤ) ≤ i → i ≤ j → j ≤ T →
      a i ≠ a j → ⟪v x i,v y j⟫_ℂ = 0)
    (x y : I) (i j : ℤ) (lo : i < j) (hi : j-i < d) :
    ⟪v x i,v y j⟫_ℂ = 0 := by
  obtain ⟨k, left, right, diff⟩ := mismatch (j-i) (by omega) hi
  rw [shift x y i j (k-i),show i+(k-i) = k by omega,
    show j+(k-i) = k+(j-i) by omega]
  exact read x y k (k+(j-i)) left (by omega) right diff

theorem dimension [Fintype I] [FiniteDimensional ℂ E]
    (T d : ℕ) (a : ℤ → A) (v : I → ℤ → E)
    (mismatch : ∀ h : ℤ, 0 < h → h < d →
      ∃ k : ℤ, -(T : ℤ) ≤ k ∧ k+h ≤ T ∧ a k ≠ a (k+h))
    (unit : ∀ x i, ‖v x i‖ = 1)
    (start : ∀ x y i, x ≠ y → ⟪v x i,v y i⟫_ℂ = 0)
    (shift : ∀ x y i j k, ⟪v x i,v y j⟫_ℂ = ⟪v x (i+k),v y (j+k)⟫_ℂ)
    (read : ∀ x y (i j : ℤ), -(T : ℤ) ≤ i → i ≤ j → j ≤ T →
      a i ≠ a j → ⟪v x i,v y j⟫_ℂ = 0) :
    Fintype.card I * (d) ≤ finrank ℂ E := by
  let w : I × Fin (d) → E := fun x => v x.1 x.2.val
  have ortho : Orthonormal ℂ w := by
    refine ⟨fun x => unit x.1 x.2.val, ?_⟩
    rintro ⟨x,i⟩ ⟨y,j⟩ ne
    change ⟪v x i.val,v y j.val⟫_ℂ = 0
    rcases lt_trichotomy i j with lt | same | gt
    · exact apart T d a v mismatch shift read _ _ _ _ (by omega) (by omega)
    · subst j
      exact start x y _ (fun e => ne (by rw [e]))
    · rw [← inner_conj_symm]
      rw [apart T d a v mismatch shift read y x j.val i.val (by omega) (by omega),
        map_zero]
  simpa using ortho.linearIndependent.fintype_card_le_finrank

end Inside524.Period

#print axioms Inside524.Period.apart
#print axioms Inside524.Period.dimension
