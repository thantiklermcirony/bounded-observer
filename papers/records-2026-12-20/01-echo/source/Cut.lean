import Mathlib

/-!
# Recovering edge weights from cuts

The vertex labels are fixed. No sign or normalization is assumed.
Single-vertex cuts and all two-vertex cuts are required, including pairs
that are disconnected. The diagonal entries cannot be seen by cuts.
-/

namespace Cut

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The sum counts each crossing from inside to outside once. -/
noncomputable def weight (w : V → V → ℝ) (S : Finset V) : ℝ :=
  ∑ i ∈ S, ∑ j ∈ Sᶜ, w i j

/-- Without symmetry this identity determines the sum of the two directions. -/
theorem split_pair (w : V → V → ℝ) {i j : V} (hij : i ≠ j) :
    weight w {i} + weight w {j} - weight w {i,j} = w i j + w j i := by
  have hi : ({i} : Finset V)ᶜ = insert j ({i,j} : Finset V)ᶜ := by
    ext k
    simp only [Finset.mem_compl, Finset.mem_singleton, Finset.mem_insert]
    grind
  have hj : ({j} : Finset V)ᶜ = insert i ({i,j} : Finset V)ᶜ := by
    ext k
    simp only [Finset.mem_compl, Finset.mem_singleton, Finset.mem_insert]
    grind
  have a : i ∉ ({i,j} : Finset V)ᶜ := by simp
  have b : j ∉ ({i,j} : Finset V)ᶜ := by simp
  have c : i ∉ ({j} : Finset V) := by simp [hij]
  unfold weight
  rw [Finset.sum_singleton, Finset.sum_singleton, Finset.sum_insert c,
    Finset.sum_singleton, hi, hj, Finset.sum_insert b, Finset.sum_insert a]
  ring

variable {w u : V → V → ℝ}

/-- Recover any off-diagonal edge with three cut readings. -/
theorem reconstruct (hw : ∀ i j, w i j = w j i) {i j : V} (hij : i ≠ j) :
    w i j = (weight w {i} + weight w {j} - weight w {i,j}) / 2 := by
  rw [split_pair w hij, hw j i]
  ring

/-- Equal singleton and pair readings force equal off-diagonal weights. -/
theorem rigidity (hw : ∀ i j, w i j = w j i) (hu : ∀ i j, u i j = u j i)
    (hs : ∀ i, weight w {i} = weight u {i})
    (hp : ∀ i j, i ≠ j → weight w {i,j} = weight u {i,j}) :
    ∀ i j, i ≠ j → w i j = u i j := by
  intro i j h
  rw [reconstruct hw h, reconstruct hu h, hs i, hs j, hp i j h]

/-- The same test certifies equality of every cut. -/
theorem all_cuts (hw : ∀ i j, w i j = w j i) (hu : ∀ i j, u i j = u j i)
    (hs : ∀ i, weight w {i} = weight u {i})
    (hp : ∀ i j, i ≠ j → weight w {i,j} = weight u {i,j}) :
    ∀ S, weight w S = weight u S := by
  intro S
  refine Finset.sum_congr rfl fun i hi => Finset.sum_congr rfl fun j hj => ?_
  apply rigidity hw hu hs hp i j
  intro h
  exact (Finset.mem_compl.mp hj) (h ▸ hi)

/-- Uniform errors a for singletons and b for pairs cost at most a + b/2 per edge. -/
theorem stability (hw : ∀ i j, w i j = w j i) (hu : ∀ i j, u i j = u j i)
    {a b : ℝ} (hs : ∀ i, |weight w {i} - weight u {i}| ≤ a)
    (hp : ∀ i j, i ≠ j → |weight w {i,j} - weight u {i,j}| ≤ b) :
    ∀ i j, i ≠ j → |w i j - u i j| ≤ a + b / 2 := by
  intro i j h
  obtain ⟨li, ri⟩ := abs_le.mp (hs i)
  obtain ⟨lj, rj⟩ := abs_le.mp (hs j)
  obtain ⟨lp, rp⟩ := abs_le.mp (hp i j h)
  rw [reconstruct hw h, reconstruct hu h, abs_le]
  constructor <;> linarith

#print axioms split_pair
#print axioms reconstruct
#print axioms rigidity
#print axioms all_cuts
#print axioms stability
end Cut
