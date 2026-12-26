import Mathlib.Analysis.Normed.Operator.Basic
import Mathlib.Topology.Baire.CompleteMetrizable
import Mathlib.Topology.Baire.Lemmas

namespace Probe

variable {X Y : Type*}
  [NormedAddCommGroup X] [NormedSpace ℝ X]
  [NormedAddCommGroup Y] [NormedSpace ℝ Y]

-- One nonzero linear reading has a kernel with empty interior.
theorem outside (T : X →L[ℝ] Y) (h : T ≠ 0) : Dense {x : X | T x ≠ 0} := by
  change Dense ((↑(LinearMap.ker T.toLinearMap) : Set X)ᶜ)
  rw [← interior_eq_empty_iff_dense_compl]
  by_contra hn
  have top := (LinearMap.ker T.toLinearMap).eq_top_of_nonempty_interior'
    (Set.ne_empty_iff_nonempty.mp hn)
  apply h
  apply ContinuousLinearMap.ext
  intro x
  exact DFunLike.congr_fun (LinearMap.ker_eq_top.mp top) x

variable [CompleteSpace X] {ι : Type*} [Countable ι]

-- Countably many such readings can all be nonzero on a single probe.
theorem dense (T : ι → X →L[ℝ] Y) (h : ∀ i, T i ≠ 0) :
    Dense {x : X | ∀ i, T i x ≠ 0} := by
  have ho : ∀ i, IsOpen {x : X | T i x ≠ 0} :=
    fun i => isOpen_ne_fun (T i).continuous continuous_const
  simpa only [Set.ofPred_forall] using
    dense_iInter_of_isOpen ho (fun i => outside (T i) (h i))

theorem small (T : ι → X →L[ℝ] Y) (h : ∀ i, T i ≠ 0) {ε : ℝ} (hε : 0 < ε) :
    ∃ x : X, ‖x‖ < ε ∧ ∀ i, T i x ≠ 0 := by
  obtain ⟨x, hx, hit⟩ := (dense T h).exists_dist_lt (0 : X) hε
  exact ⟨x, by simpa using hit, hx⟩

end Probe

#print axioms Probe.outside
#print axioms Probe.dense
#print axioms Probe.small
