import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Sharing
open Set

/-- The continuous cost of the opposite deflections is zero at zero.
    A lower curvature bound and a big enough group provide a root. -/
theorem make_shell (cost : ℝ → ℝ) (n κ h g : ℝ)
    (hn : 0 < n) (hk : 0 < κ) (hh : 0 < h) (hg : 0 < g)
    (hc : ContinuousOn cost (Icc 0 h)) (hz : cost 0 = 0)
    (low : ∀ x ∈ Icc 0 h, n*κ*x^2 ≤ 2*cost x)
    (space : 2*g < n*κ*h^2) :
    ∃ x ∈ Ioo 0 h, cost x = g ∧ x^2 ≤ 2*g/(n*κ) := by
  have top : g < cost h := by linarith [low h (right_mem_Icc.mpr hh.le)]
  obtain ⟨x,hx,he⟩ := intermediate_value_Icc hh.le hc (show g ∈ Icc (cost 0) (cost h)
    from ⟨by linarith,top.le⟩)
  have pos : 0 < x := lt_of_le_of_ne hx.1 (by intro e; rw [←e,hz] at he; linarith)
  have lt : x < h := lt_of_le_of_ne hx.2 (by intro e; rw [e] at he; linarith)
  refine ⟨x,⟨pos,lt⟩,he,?_⟩
  apply (le_div_iff₀ (mul_pos hn hk)).mpr
  rw [mul_comm]
  linarith [low x hx]

/-- Quantitative form. Here n is the size of an even group. -/
theorem share (cost : ℝ → ℝ) (n κ h g gap L k : ℝ)
    (hn : 0 < n) (hk : 0 < κ) (hh : 0 < h)
    (hc : ContinuousOn cost (Icc 0 h)) (hz : cost 0 = 0)
    (low : ∀ x ∈ Icc 0 h, n*κ*x^2 ≤ 2*cost x)
    (deficit : 2*n*(gap-g) ≤ L*k^2)
    (enough : L*k^2 < 2*n*gap)
    (upper : g ≤ gap) (room : 2*gap < n*κ*h^2) :
    ∃ x ∈ Ioo 0 h, cost x = g ∧ x^2 ≤ 2*gap/(n*κ) := by
  have hg : 0 < g := by
    by_contra! he
    nlinarith
  obtain ⟨x,hx,found,bound⟩ := make_shell cost n κ h g hn hk hh hg hc hz low (by linarith)
  exact ⟨x,hx,found,bound.trans (div_le_div_of_nonneg_right
    (by linarith) (mul_pos hn hk).le)⟩

theorem any_even (r : ℝ) : ∃ k : ℕ, r < 2*(k:ℝ) := by
  obtain ⟨k,hk⟩ := exists_nat_gt (r/2)
  exact ⟨k, by linarith⟩

theorem tangent (p energy outgoing v : ℝ)
    (plane : v*p ≤ energy) (convex : outgoing ≤ v*p) :
    outgoing-energy ≤ 0 := by linarith

#print axioms make_shell
#print axioms share
#print axioms any_even
#print axioms tangent
end Sharing
