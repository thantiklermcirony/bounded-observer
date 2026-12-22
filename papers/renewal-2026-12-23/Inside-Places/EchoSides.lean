import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
namespace EchoSides
open Finset
variable {I : Type*} [Fintype I] [DecidableEq I]

theorem row (w : I → ℝ) (k : I) (gap : I → ℝ) (a : ℝ)
    (hw : ∀ i, 0 ≤ w i) (h : ∑ i, w i = 3) (d : w k ≤ 1)
    (ha : 0 ≤ a) (g : ∀ i, i ≠ k → a ≤ gap i) (z : gap k = 0) :
    2*a ≤ ∑ i, w i * gap i := by
  have l : 2 ≤ ∑ i ∈ univ.erase k, w i := by
    have m := sum_erase_add univ w (mem_univ k)
    linarith
  calc
    _ ≤ (∑ i ∈ univ.erase k, w i)*a := mul_le_mul_of_nonneg_right l ha
    _ = ∑ i ∈ univ.erase k, w i*a := by rw [sum_mul]
    _ ≤ ∑ i ∈ univ.erase k, w i * gap i := sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (g i (mem_erase.mp hi).1) (hw i)
    _ = ∑ i, w i * gap i := by
      simp [z]

noncomputable def miss (w gap : I → I → ℝ) (p : I → ℝ) :=
  (∑ k, p k * ∑ i, w k i * gap k i) / 12

theorem detection (w gap : I → I → ℝ) (p : I → ℝ) (a : ℝ)
    (prob : ∀ k, 0 ≤ p k) (total : ∑ k, p k = 1)
    (hw : ∀ k i, 0 ≤ w k i) (h : ∀ k, ∑ i, w k i = 3)
    (d : ∀ k, w k k ≤ 1) (ha : 0 ≤ a)
    (g : ∀ k i, i ≠ k → a ≤ gap k i) (z : ∀ k, gap k k = 0) :
    a / 6 ≤ miss w gap p := by
  have aux : (∑ k, p k * (2*a)) ≤ ∑ k, p k * ∑ i, w k i * gap k i :=
    sum_le_sum fun k _ => mul_le_mul_of_nonneg_left
      (row (w k) k (gap k) a (hw k) (h k) (d k) ha (g k) (z k)) (prob k)
  rw [← sum_mul,total,one_mul] at aux
  unfold miss
  linarith

theorem bloch {u v x y : ℝ} (t : u+v=1) (h : x^2+y^2 ≤ u*v) :
    (2*x)^2+(2*y)^2+(u-v)^2 ≤ 1 := by nlinarith [congrArg (fun a : ℝ => a^2) t]

theorem sharp {a x y z : ℝ} (h : x = a) (k : y = a) (g : z = 0) :
    (x+y+z)/12 = a/6 := by linarith

theorem repeats {p a : ℝ} (h : a / 6 ≤ p) (k : p ≤ 1) (n : ℕ) :
    (1-p)^n ≤ (1-a/6)^n := by
  exact pow_le_pow_left₀ (by linarith) (by linarith) n

end EchoSides

#print axioms EchoSides.row
#print axioms EchoSides.detection
#print axioms EchoSides.bloch
#print axioms EchoSides.sharp
#print axioms EchoSides.repeats
