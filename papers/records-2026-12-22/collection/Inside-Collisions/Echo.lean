import Flags
noncomputable section
open Matrix NormedSpace
namespace Echo
variable {X Y : Type*} [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y]

def sign (X Y : Type*) [DecidableEq X] [DecidableEq Y] :
    Matrix (X ⊕ Y) (X ⊕ Y) ℂ :=
  fromBlocks 1 0 0 (-1)

theorem twice : sign X Y * sign X Y = 1 := by
  simp [sign,fromBlocks_multiply]

theorem change (A : Matrix X X ℂ) (C : Matrix Y X ℂ) (B : Matrix Y Y ℂ) :
    sign X Y * fromBlocks A Cᴴ C B * sign X Y =
      fromBlocks A (-Cᴴ) (-C) B := by
  simp [sign,fromBlocks_multiply]

theorem criterion (A : Matrix X X ℂ) (C : Matrix Y X ℂ) (B : Matrix Y Y ℂ) :
    sign X Y * fromBlocks A Cᴴ C B * sign X Y = -fromBlocks A Cᴴ C B ↔
      A = 0 ∧ B = 0 := by
  rw [change]
  constructor
  · intro e
    have a := congrArg Matrix.toBlocks₁₁ e
    have b := congrArg Matrix.toBlocks₂₂ e
    simp at a b
    constructor
    · ext i j
      have d := congrArg (fun Z => Z i j) a
      change A i j = -A i j at d
      rw [Matrix.zero_apply]
      linear_combination (1/2:ℂ)*d
    · ext i j
      have d := congrArg (fun Z => Z i j) b
      change B i j = -B i j at d
      rw [Matrix.zero_apply]
      linear_combination (1/2:ℂ)*d
  · rintro ⟨rfl,rfl⟩
    ext i j
    cases i <;> cases j <;> simp

theorem detune (C : Matrix Y X ℂ) (V : Matrix Y Y ℂ) :
    sign X Y * Flags.machine C V * sign X Y = -Flags.machine C V ↔ V = 0 := by
  rw [Flags.machine,criterion]
  simp

end Echo

#print axioms Echo.twice
#print axioms Echo.change
#print axioms Echo.criterion
#print axioms Echo.detune
