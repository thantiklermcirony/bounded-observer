import Mathlib
/- The input endpoints are fixed-point integer enclosures from closed.py.
   This file verifies the consequences of the intervals, not the ODE integrator. -/
namespace Bands
set_option maxRecDepth 12000
set_option maxHeartbeats 2500000
def band : Fin 14 → ℕ × ℕ :=
  ![(8915294544814517, 8915321872432569),
    (8896187594141843, 8896216800120922),
    (8908368989852240, 8908397236644885),
    (8921816531444684, 8921844549434315),
    (8935139330011203, 8935164653828311),
    (8941883367034444, 8941910635826504),
    (8952234636291873, 8952258749001504),
    (8856205528062580, 8856239854527596),
    (8837484150023260, 8837520744845473),
    (8849423347453196, 8849458810153170),
    (8862594860924163, 8862629910565112),
    (8875647039270542, 8875679061815434),
    (8882254083537352, 8882287991122147),
    (8892398493113787, 8892428817747750)]

def separated (i j : Fin 14) (e : ℕ) : Bool :=
  decide ((band i).2+2*e < (band j).1 ∨ (band j).2+2*e < (band i).1)

theorem known : ∀ i j : Fin 14, i ≠ j → i.val / 7 = j.val / 7 →
    separated i j 3000000000000 = true := by decide

theorem all : ∀ i j : Fin 14, i ≠ j →
    separated i j 1800000000000 = true := by decide

theorem shifted : ∀ i : Fin 7, (band ⟨i.val + 7, by omega⟩).2+58000000000000 <
    (band ⟨i.val, by omega⟩).1 := by decide

def compatible (i : Fin 14) (e : ℕ) (y : ℝ) : Prop :=
    (↑(band i).1 : ℝ) - ↑e ≤ y ∧ y ≤ (↑(band i).2 : ℝ) + ↑e

theorem disjoint {i j : Fin 14} {e : ℕ} {y : ℝ}
    (h : separated i j e = true)
    (u : compatible i e y) (v : compatible j e y) : False := by
  unfold separated at h
  rcases of_decide_eq_true h with h | h
  · have h' : (↑(band i).2 : ℝ)+2*↑e < ↑(band j).1 := by exact_mod_cast h
    linarith [u.2,v.1]
  · have h' : (↑(band j).2 : ℝ)+2*↑e < ↑(band i).1 := by exact_mod_cast h
    linarith [v.2,u.1]

theorem unique {i j : Fin 14} {y : ℝ} (u : compatible i 1800000000000 y)
    (v : compatible j 1800000000000 y) : i=j :=
  Classical.byContradiction fun h => disjoint (all i j h) u v

end Bands
#print axioms Bands.known
#print axioms Bands.all
#print axioms Bands.shifted
#print axioms Bands.disjoint
#print axioms Bands.unique
