import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Row431

open Finset
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem rowError {ι : Type} (s : Finset ι) (r u : E) (w : ι → E)
    (a δ : ι → ℝ) (b : ℝ)
    (ht : u = ∑ i ∈ s, a i • w i)
    (hs : ‖u‖^2 = ∑ i ∈ s, a i ^ 2)
    (hb : ‖r‖^2 ≤ ‖u‖^2 + b)
    (hr : ∀ i ∈ s, a i ^ 2 - δ i ≤ a i * ⟪r, w i⟫) :
    ‖r-u‖^2 ≤ b + 2 * ∑ i ∈ s, δ i := by
  have h : ∑ i ∈ s, (a i ^ 2 - δ i) ≤ ∑ i ∈ s, a i * ⟪r, w i⟫ :=
    sum_le_sum hr
  have h' : ⟪r, u⟫ = ∑ i ∈ s, a i * ⟪r, w i⟫ := by
    rw [ht, inner_sum]
    exact sum_congr rfl fun i _ => real_inner_smul_right _ _ _
  rw [sum_sub_distrib, ← h', ← hs] at h
  rw [norm_sub_sq_real]
  linarith

omit [InnerProductSpace ℝ E] in
theorem exactRow (r u : E) (h : ‖r-u‖^2 ≤ 0) : r = u := by
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm h (sq_nonneg _))))

theorem twoIndependent (m n d : E) (a b : ℝ) (hm : ⟪m,n⟫ = 0)
    (h : d = a • m) (k : d = b • n) : d = 0 := by
  have hz : ⟪d, d⟫ = 0 := by
    calc
      _ = ⟪a • m, b • n⟫ := congrArg₂ (fun (x y : E) => ⟪x,y⟫) h k
      _ = 0 := by rw [real_inner_smul_left, real_inner_smul_right, hm, mul_zero, mul_zero]
  exact inner_self_eq_zero.mp hz

theorem columnCost (u p x : E) (a : ℝ)
    (hx : ⟪u,x⟫ = 0) (hp : ⟪u,p⟫ = 0) :
    ‖u + (p + a • x)‖^2 = ‖p + a • x‖^2 + ‖u‖^2 := by
  rw [norm_add_sq_real, inner_add_right, hp, real_inner_smul_right, hx]
  ring

theorem bothEnds (s t : ℝ) (d v : E) (h : s ≠ 0)
    (ht : d = t • v) (hv : s * t = 0) : d = 0 := by
  rw [ht, (mul_eq_zero.mp hv).resolve_left h, zero_smul]

theorem cycleSlope (r : ℝ) : 2*(1+r^2)-(1+r)^2=(1-r)^2 := by ring

theorem cycleBudget (r a z : ℝ) (h : a^2*(1+r^2)=2)
    (k : z^2 = 4*(1-r^2)) :
    2*a^2*(1+r^2)=4 ∧ 2*a^2*r^2*(1+r^2)+z^2=4 := by
  constructor
  · linarith
  · linarith [congrArg (fun t : ℝ => t*r^2) h]

end Row431

#print axioms Row431.rowError
#print axioms Row431.exactRow
#print axioms Row431.twoIndependent
#print axioms Row431.columnCost
#print axioms Row431.bothEnds
#print axioms Row431.cycleSlope
#print axioms Row431.cycleBudget
