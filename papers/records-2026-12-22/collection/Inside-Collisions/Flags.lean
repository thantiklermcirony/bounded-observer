import Convergence
noncomputable section
open Matrix
namespace Flags

variable {X Y : Type*} [Fintype X] [Fintype Y]
def machine (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ) : Matrix (X ⊕ Y) (X ⊕ Y) ℂ :=
  fromBlocks 0 Cᴴ C V

omit [Fintype X] [Fintype Y] in
theorem legal (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ) (h : Vᴴ = V) :
    (machine C V)ᴴ = machine C V := by
  rw [machine,fromBlocks_conjTranspose,h,conjTranspose_conjTranspose,conjTranspose_zero]

theorem square [DecidableEq X] [DecidableEq Y] (C : Matrix Y X ℂ) :
    (machine C 0)^2 = fromBlocks (Cᴴ * C) 0 0 (C * Cᴴ) := by
  simp [sq,machine,fromBlocks_multiply]

theorem acceleration [DecidableEq X] [DecidableEq Y] (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ) :
    ((machine C V)^2).toBlocks₁₁ = Cᴴ * C := by
  simp [sq,machine,fromBlocks_multiply]

theorem mode (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ)
    (u : X → ℂ) (w det : ℂ) (hu : (Cᴴ * C) *ᵥ u = (w*(w-det)) • u)
    (hV : V *ᵥ (C *ᵥ u) = det • (C *ᵥ u)) :
    machine C V *ᵥ Sum.elim ((w-det) • u) (C *ᵥ u) =
    w • Sum.elim ((w-det) • u) (C *ᵥ u) := by
  rw [machine,fromBlocks_mulVec,zero_mulVec,zero_add]
  change Sum.elim (Cᴴ *ᵥ (C *ᵥ u)) (C *ᵥ ((w-det) • u) + V *ᵥ (C *ᵥ u)) = _
  rw [mulVec_mulVec,hu,mulVec_smul,hV,
    ← add_smul,sub_add_cancel,← smul_smul]
  funext i
  cases i <;> rfl

theorem dark (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ) (u : X → ℂ)
    (h : C *ᵥ u = 0) : machine C V *ᵥ Sum.elim u 0 = 0 := by
  rw [machine,fromBlocks_mulVec,zero_mulVec,zero_add]
  change Sum.elim (Cᴴ *ᵥ (0 : Y → ℂ)) (C *ᵥ u + V *ᵥ 0) = _
  rw [mulVec_zero,mulVec_zero,h,zero_add]
  funext i
  cases i <;> rfl

end Flags

#print axioms Flags.legal
#print axioms Flags.square
#print axioms Flags.acceleration
#print axioms Flags.mode
#print axioms Flags.dark
