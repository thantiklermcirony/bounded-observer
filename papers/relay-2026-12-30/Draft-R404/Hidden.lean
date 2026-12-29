import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Finite real coordinates, applied after separating real and imaginary parts.
Unnormalized weights allow losses. Operator interpretation in Hidden.md. -/
namespace Hidden404
open Finset

theorem exchangeBounds {ι κ : Type} [Fintype ι] [Fintype κ] (x : ι → ι → κ → ℝ) :
    let mass := ∑ i, ∑ j, ∑ k, x i j k ^ 2
    let swap := ∑ i, ∑ j, ∑ k, x i j k * x j i k
    0 ≤ mass - swap ∧ mass - swap ≤ 2 * mass := by
  intro mass swap
  have mirror : (∑ i, ∑ j, ∑ k, x j i k ^ 2) = mass := by
    exact sum_comm
  have bound (ε : ℝ) (he : ε^2=1) : 2*ε*swap ≤ mass + mass := by
    conv_rhs => rhs; rw [← mirror]
    unfold swap mass
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    apply sum_le_sum
    intro j _
    apply sum_le_sum
    intro k _
    have h := congrArg (fun z : ℝ => z*(x i j k)^2) he
    linarith [sq_nonneg (ε*x i j k-x j i k)]
  constructor <;> linarith [bound 1 (by norm_num), bound (-1) (by norm_num)]

theorem signedDifference {ι : Type} [Fintype ι] (u v : ι → ℝ) :
    (∑ i, u i ^ 2)-(∑ i, v i ^ 2) = ∑ i, (u i+v i)*(u i-v i) := by
  rw [← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem hiddenBound (a c s f g h t n : ℝ)
    (agree : c ≤ g+s-a-t) (cross : g-h ≤ f)
    (memory : h-t ≤ 2*n) :
    a+c-s-f ≤ 2*n := by linarith

theorem pooled (a c s f p r n : ℝ) (hp : 2*p=2-a-c)
    (survive : s ≤ 1) (fr : f ≤ r) (h : a+c-s-f ≤ 2*n) :
    1 ≤ 2*p+r+2*n := by linarith

theorem threshold (p f : ℝ) (h : 1 ≤ 2*p+f) :
    0.46 ≤ p ∨ 0.0064 ≤ f^2 := by
  by_cases k : 0.46 ≤ p
  · exact Or.inl k
  · right
    have : 0.08 ≤ f := by linarith
    nlinarith

end Hidden404

#print axioms Hidden404.exchangeBounds
#print axioms Hidden404.signedDifference
#print axioms Hidden404.hiddenBound
#print axioms Hidden404.pooled
#print axioms Hidden404.threshold
