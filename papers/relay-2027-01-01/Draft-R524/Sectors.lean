import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional
import Mathlib.Tactic.Abel

namespace Inside524.Sectors

open Module
open scoped InnerProductSpace

variable {G E I : Type*} [AddCommGroup G] [NormedAddCommGroup E]
    [InnerProductSpace ℂ E]

theorem incompatible (x y h : G) (honest : h+h ≠ 0) (k l : ℕ)
    (a : x + k • h = y + (l+1) • h)
    (b : x + (k+1) • h = y + l • h) : False := by
  rw [succ_nsmul,← add_assoc] at b
  rw [succ_nsmul,← add_assoc] at a
  rw [a,add_assoc] at b
  exact honest (add_left_cancel (b.trans (add_zero _).symm))

theorem separated (T : ℕ) (h : G) (honest : h+h ≠ 0) (label : I → G)
    (v : I → ℤ → E)
    (shift : ∀ x y i j k, ⟪v x i,v y j⟫_ℂ = ⟪v x (i+k),v y (j+k)⟫_ℂ)
    (read : ∀ x y (k l : ℕ), k ≤ T → l ≤ T →
      label x + k • h ≠ label y + l • h →
      ⟪v x (-(k : ℤ)),v y l⟫_ℂ = 0)
    (x y : I) (i j : ℤ) (lo : i < j) (hi : j-i < 2*(T:ℤ)) :
    ⟪v x i,v y j⟫_ℂ = 0 := by
  let k := (j-i).toNat / 2
  let l := (j-i).toNat - k - 1
  have e : (k:ℤ)+l+1 = j-i := by unfold l k; omega
  have a : k+1 ≤ T := by unfold k; omega
  have b : l+1 ≤ T := by unfold l k; omega
  have hit (u v' : ℕ) (hu : u ≤ T) (hv : v' ≤ T) (d : (u:ℤ)+v' = j-i)
      (ne : label x + u • h ≠ label y + v' • h) : ⟪v x i,v y j⟫_ℂ = 0 := by
    rw [shift x y i j (-(u:ℤ)-i),show i + (-(u:ℤ)-i) = -u by omega,
      show j + (-(u:ℤ)-i) = v' by omega]
    exact read x y u v' hu hv ne
  by_cases first : label x + k • h = label y + (l+1) • h
  · exact hit (k+1) l a (by omega) (by omega)
      (fun next => incompatible _ _ _ honest k l first next)
  · exact hit k (l+1) (by omega) b (by omega) first

theorem dimension [Fintype I] [FiniteDimensional ℂ E]
    (T : ℕ) (h : G) (honest : h+h ≠ 0) (label : I → G) (v : I → ℤ → E)
    (unit : ∀ x i, ‖v x i‖ = 1)
    (start : ∀ x y i, x ≠ y → ⟪v x i,v y i⟫_ℂ = 0)
    (shift : ∀ x y i j k, ⟪v x i,v y j⟫_ℂ = ⟪v x (i+k),v y (j+k)⟫_ℂ)
    (read : ∀ x y (k l : ℕ), k ≤ T → l ≤ T →
      label x + k • h ≠ label y + l • h →
      ⟪v x (-(k : ℤ)),v y l⟫_ℂ = 0) :
    Fintype.card I * (2*T) ≤ finrank ℂ E := by
  let w : I × Fin (2*T) → E := fun x => v x.1 x.2.val
  have ortho : Orthonormal ℂ w := by
    refine ⟨fun x => unit x.1 x.2.val, ?_⟩
    rintro ⟨x,i⟩ ⟨y,j⟩ ne
    change ⟪v x i.val,v y j.val⟫_ℂ = 0
    rcases lt_trichotomy i j with lt | same | gt
    · exact separated T h honest label v shift read _ _ _ _ (by omega) (by omega)
    · subst j
      exact start x y _ (fun e => ne (by rw [e]))
    · rw [← inner_conj_symm]
      rw [separated T h honest label v shift read y x j.val i.val (by omega) (by omega),
        map_zero]
  simpa using ortho.linearIndependent.fintype_card_le_finrank

end Inside524.Sectors

#print axioms Inside524.Sectors.incompatible
#print axioms Inside524.Sectors.separated
#print axioms Inside524.Sectors.dimension
