import Mathlib

/-!
# The finite canonical bracket and a local current

The input is a pair of gradient formulas for each smearing. We prove the
bracket identity and the continuity law algebraically, with no equation of
motion beyond the canonical convention {F,G} = F_φ G_p - F_p G_φ.

The permutation s is the successor of each site. Its inverse gives the
predecessor. There can be disjoint cycles and even cycles of length one.
The coefficient called current here has the sign of the bracket formula.
The flux oriented from i toward s i is its negative.
-/

noncomputable section
namespace ChainCurrent

variable {V : Type*} (s : Equiv.Perm V) (v A w N M : V → ℝ)

/-- A bond contributes at both endpoints. -/
def bond (i : V) : ℝ := (N i * A i + N (s i) * A (s i)) * w i

def dPhi (i : V) : ℝ := bond s A w N (s.symm i) - bond s A w N i
def dP (i : V) : ℝ := N i * v i

def current (i : V) : ℝ := w i * (A i * v (s i) + A (s i) * v i)
def wedge (i : V) : ℝ := N i * M (s i) - M i * N (s i)

/-- Split each site into its incoming and outgoing contributions before
changing the index of summation. -/
theorem site_split (i : V) :
    dPhi s A w N i * dP v M i - dP v N i * dPhi s A w M i =
      wedge s N M (s.symm i) * w (s.symm i) * (A (s.symm i) * v (s (s.symm i))) +
      wedge s N M i * w i * (A (s i) * v i) := by
  simp only [dPhi, dP, bond, wedge, Equiv.apply_symm_apply]
  ring

variable [Fintype V]

def bracket : ℝ :=
  ∑ i, (dPhi s A w N i * dP v M i - dP v N i * dPhi s A w M i)

/-- Exact for the supplied gradients on the finite chain. -/
theorem bracket_eq :
    bracket s v A w N M =
      ∑ i, (N i * M (s i) - M i * N (s i)) * w i *
        (A i * v (s i) + A (s i) * v i) := by
  unfold bracket
  simp_rw [site_split]
  rw [Finset.sum_add_distrib,
    Equiv.sum_comp s.symm (fun i => wedge s N M i * w i * (A i * v (s i))),
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [← mul_add, wedge]

/-- Summation by parts, allowing an inhomogeneous Hamiltonian smearing M. -/
theorem weighted_continuity :
    bracket s v A w N M = ∑ i, N i *
      (M (s i) * current s v A w i - M (s.symm i) * current s v A w (s.symm i)) := by
  rw [bracket_eq]
  have changeIndex :
      (∑ i, N i * (M (s.symm i) * current s v A w (s.symm i))) =
        ∑ i, N (s i) * (M i * current s v A w i) := by
    rw [← Equiv.sum_comp s (fun i => N i *
      (M (s.symm i) * current s v A w (s.symm i)))]
    simp only [Equiv.symm_apply_apply]
  simp only [mul_sub, Finset.sum_sub_distrib]
  rw [changeIndex, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold current
  ring

/-- The unit smearing gives the change of any weighted sum of site energies. -/
theorem continuity :
    bracket s v A w N (fun _ => 1) = ∑ i, N i *
      (current s v A w i - current s v A w (s.symm i)) := by
  simpa only [one_mul] using weighted_continuity s v A w N (fun _ => 1)

/-- For a single site, the time derivative is the difference of the two
neighboring bond currents, using the sign convention above. -/
theorem local_continuity [DecidableEq V] (i : V) :
    bracket s v A w (fun j => if j = i then 1 else 0) (fun _ => 1) =
      current s v A w i - current s v A w (s.symm i) := by
  rw [continuity]
  simp [ite_mul]

theorem total_conserved :
    bracket s v A w (fun _ => 1) (fun _ => 1) = 0 := by
  rw [bracket_eq]
  simp

#print axioms site_split
#print axioms bracket_eq
#print axioms weighted_continuity
#print axioms continuity
#print axioms local_continuity
#print axioms total_conserved

end ChainCurrent
