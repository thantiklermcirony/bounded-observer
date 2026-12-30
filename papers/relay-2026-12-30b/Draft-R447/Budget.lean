import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Budget447

-- Control weights in temporal order.
def cost : List ℝ → ℝ
  | [] => 0
  | x::xs => x + cost xs

def cross : List ℝ → ℝ
  | [] => 0
  | x::xs => x * cost xs + cross xs

def squares : List ℝ → ℝ
  | [] => 0
  | x::xs => x^2 + squares xs

theorem identity (xs : List ℝ) :
    cost xs ^ 2 = squares xs + 2 * cross xs := by
  induction xs with
  | nil => simp [cost, squares, cross]
  | cons x xs ih =>
    simp only [cost, squares, cross]
    linear_combination ih

theorem pairBound (xs : List ℝ) :
    2 * cross xs ≤ cost xs ^ 2 := by
  have h : 0 ≤ squares xs := by
    induction xs with
    | nil => exact le_rfl
    | cons x xs ih => exact add_nonneg (sq_nonneg x) ih
  rw [identity]
  linarith

-- Raw local coefficient for a history having preceding control cost b.
def accumulated : ℝ → List ℝ → ℝ
  | _, [] => 0
  | b, x::xs => x*(3+2*b) + accumulated (b+x) xs

theorem telescoped (b : ℝ) (xs : List ℝ) :
    accumulated b xs = (3+2*b)*cost xs + 2*cross xs := by
  induction xs generalizing b with
  | nil => simp [accumulated, cost, cross]
  | cons x xs ih =>
    rw [accumulated, ih, cost, cross]
    ring

theorem includingTerminal (xs : List ℝ) :
    accumulated 0 xs + (1 + cost xs) ≤ 1 + 4*cost xs + cost xs ^ 2 := by
  rw [telescoped]
  linarith [pairBound xs]

theorem bilinear (a b P : ℝ) (h : a+b ≤ 2*P) (h0 : 0 ≤ a+b) :
    a*b ≤ P^2 := by
  have aux : 0 ≤ (2*P-(a+b))*(2*P+(a+b)) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith [sq_nonneg (a-b)]

theorem linearConstant (xs : List ℝ) (P s : ℝ) (hs : 0 ≤ s) :
    ((5/3 : ℝ)*cost xs*s*(2*P+P^2) +
    4*cross xs*s*(1+P)^2)/2 ≤
    ((5/6 : ℝ)*cost xs*P*(P+2) + cost xs ^ 2 * (P+1)^2)*s := by
  have h := mul_le_mul_of_nonneg_right (pairBound xs) (mul_nonneg hs (sq_nonneg (1+P)))
  linarith

end Budget447

#print axioms Budget447.identity
#print axioms Budget447.pairBound
#print axioms Budget447.telescoped
#print axioms Budget447.includingTerminal
#print axioms Budget447.bilinear
#print axioms Budget447.linearConstant
