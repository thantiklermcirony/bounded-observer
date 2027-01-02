import Lean

/- Two rows j < k on the 500 cell ring. Each target Fourier weight divided by
the missing alternating weight must have the same phase at both omitted rows.
The three congruences are stated in integer units of 2 pi / 500. -/
namespace RowReadout
def same (d : Int) : Prop :=
  ∃ a b c : Int, 250*d = 500*a ∧ 248*d = 500*b ∧ 252*d = 500*c

theorem opposite (d : Int) (h : 1 ≤ d) (hu : d ≤ 499) :
    same d ↔ d = 250 := by
  constructor
  · rintro ⟨a,b,c,h₀,h₁,_⟩
    have hz : d = 250*(a-b) := by omega
    have he : 0 < a-b ∧ a-b < 2 := by omega
    omega
  · rintro rfl
    exact ⟨125,124,126,by decide⟩

theorem noThird (a b c : Int) (ha : 0 ≤ a) (hab : a < b) (hbc : b < c) (hc : c < 500)
    (ab : same (b-a)) (ac : same (c-a)) : False := by
  have p := (opposite (b-a) (by omega) (by omega)).mp ab
  have q := (opposite (c-a) (by omega) (by omega)).mp ac
  omega

theorem errorBudget : (2 * 650^2 : Nat) < 920^2 := by decide
end RowReadout
#print axioms RowReadout.opposite
#print axioms RowReadout.noThird
#print axioms RowReadout.errorBudget
