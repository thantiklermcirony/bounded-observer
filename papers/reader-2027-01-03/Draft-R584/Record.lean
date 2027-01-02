import Mathlib

/-! Sharp separation for the six-symbol observation in Robust.md. -/
namespace RecordBound
open Finset

noncomputable def score (v : Fin 6 → ℝ) := v 1 + v 4 - 2*(v 0 + v 3)
noncomputable def dist (f g : Fin 6 → ℝ) := (∑ i, |f i - g i|) / 2
noncomputable def ideal : Fin 6 → ℝ := ![3/93,6/93,12/93,24/93,48/93,0]
noncomputable def alternative : Fin 6 → ℝ := ![3/93,13/93,12/93,17/93,48/93,0]

theorem null_score (v : Fin 6 → ℝ)
    (h : v 1 ≤ 2*v 0) (k : v 4 ≤ 2*v 3) : score v ≤ 0 := by
  unfold score
  linarith

theorem oscillation (f g : Fin 6 → ℝ) (h : ∑ i, f i = ∑ i, g i) :
    score g - score f ≤ 3*dist f g := by
  norm_num [Fin.sum_univ_succ] at h
  norm_num [score, dist, Fin.sum_univ_succ]
  have u (i : Fin 6) := le_abs_self (f i - g i)
  have v (i : Fin 6) := neg_le_abs (f i - g i)
  linarith! [u 0,v 1,u 2,v 2,u 3,v 4,u 5,v 5]

theorem sharp (v : Fin 6 → ℝ) (h : ∑ i, v i = 1)
    (u : v 1 ≤ 2*v 0) (w : v 4 ≤ 2*v 3) :
    dist ideal alternative = 7/93 ∧ 7/93 ≤ dist v alternative := by
  constructor
  · norm_num [dist, ideal, alternative, Fin.sum_univ_succ]
  have ha : ∑ i, alternative i = 1 := by norm_num [alternative, Fin.sum_univ_succ]
  have hs : score alternative = 21/93 := by norm_num [score, alternative]
  linarith [oscillation v alternative (h.trans ha.symm), null_score v u w]

theorem overlap :
    ∃ g : Fin 6 → ℝ, (∑ i, g i) = 1 ∧ (∀ i, 0 ≤ g i) ∧
      dist ideal g = 7/186 ∧ dist g alternative = 7/186 := by
  refine ⟨![3/93,19/186,12/93,41/186,48/93,0], ?_, ?_, ?_, ?_⟩
  · norm_num [Fin.sum_univ_succ]
  · intro i
    fin_cases i <;> norm_num
  · norm_num [dist, ideal, Fin.sum_univ_succ]
  · norm_num [dist, alternative, Fin.sum_univ_succ]

theorem separation (u v δ : ℝ) (h : δ < 7/186)
    (hu : u ≤ 3*δ) (hv : 21/93 - 3*δ ≤ v) : u < v := by
  linarith

end RecordBound
#print axioms RecordBound.null_score
#print axioms RecordBound.oscillation
#print axioms RecordBound.sharp
#print axioms RecordBound.overlap
#print axioms RecordBound.separation
