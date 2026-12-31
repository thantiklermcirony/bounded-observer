import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module
import Mathlib.Tactic.NormNum

namespace Inside536.Pieces
open scoped RealInnerProductSpace
open Finset

variable {H K : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    [NormedAddCommGroup K] [InnerProductSpace ℝ K]

theorem defectSum (R : H → H) (C : H → K)
    (pass : ∀ x y, ⟪C x,C y⟫ + ⟪R x,R y⟫ = ⟪x,y⟫)
    (x y : H) (n : ℕ) :
    (∑ j ∈ range n, ⟪C (R^[j] x),C (R^[j] y)⟫) + ⟪R^[n] x,R^[n] y⟫ = ⟪x,y⟫ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, add_assoc, Function.iterate_succ_apply', Function.iterate_succ_apply',
      pass, ih]

omit [InnerProductSpace ℝ H] in
theorem noCircle (R : H → H) (S : H → H)
    (tail : ∀ x, x ≠ 0 → ∃ n : ℕ, ‖S^[n] x‖ < ‖x‖)
    (agree : ∀ x, ‖R x‖ = ‖x‖ → R x = S x)
    (x : H) (flat : ∀ n : ℕ, ‖R^[n] x‖ = ‖x‖) : x = 0 := by
  have eq (n : ℕ) : S^[n] x = R^[n] x := by
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [Function.iterate_succ_apply', ih, Function.iterate_succ_apply']
      exact (agree (R^[n] x) (by rw [← Function.iterate_succ_apply' R n x,flat,flat])).symm
  by_contra ne
  obtain ⟨n,bad⟩ := tail x ne
  rw [eq,flat] at bad
  exact (lt_irrefl _ bad)

def stitch {E : Type*} (up down : ℕ → E) : ℤ → E
  | Int.ofNat i => up i
  | Int.negSucc i => down i

theorem advance {E : Type*} (a b c d : ℕ → E)
    (right : ∀ k, c (k+1) = a k) (left : ∀ k, d k = b (k+1)) (cross : c 0 = b 0)
    (j : ℤ) : stitch c d (j+1) = stitch a b j := by
  cases j with
  | ofNat j => exact right j
  | negSucc j =>
    cases j with
    | zero => exact cross
    | succ j => exact left j

theorem sameStep (u v : H) (join : H → K)
    (isom : ∀ x, ‖join x‖ = ‖x‖) (R : K → K)
    (closed : ‖v‖ = ‖u‖) (kept : ‖R (join u)‖ = ‖join u‖)
    (compressed : ⟪join v, R (join u)⟫ = ⟪v,v⟫) :
    R (join u) = join v := by
  have z : ‖R (join u) - join v‖ ^ 2 = 0 := by
    rw [norm_sub_sq_real, real_inner_comm (join v), compressed,
      real_inner_self_eq_norm_sq, kept, isom, isom, closed]
    ring
  exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp z))

omit [NormedAddCommGroup H] [InnerProductSpace ℝ H] [NormedAddCommGroup K] [InnerProductSpace ℝ K] in
theorem markedStep {I : Type*} (Q : I → H → H) (S : I → K → K)
    (J : H → K) (h : List I → H) (k : List I → K)
    (start : k [] = J (h [])) (n : ℕ)
    (a : ∀ l : List I, l.length < n → ∀ i, h (i::l) = Q i (h l))
    (b : ∀ l : List I, l.length < n → ∀ i, k (i::l) = S i (k l))
    (c : ∀ l : List I, l.length < n → ∀ i, S i (J (h l)) = J (Q i (h l)))
    (l : List I) (short : l.length ≤ n) : k l = J (h l) := by
  induction l with
  | nil => exact start
  | cons i l ih =>
    have small : l.length < n := short
    rw [b l small,ih small.le,c l small,a l small]

theorem reversalGap (a b d e : ℝ)
    (prior : a ≥ 23/40 - e) (later : b ≤ 17/40 + e)
    (margin : e < 3/40) (rise : 0 ≤ d) (fit : d = b - a) : False := by
  linarith

end Inside536.Pieces

#print axioms Inside536.Pieces.defectSum
#print axioms Inside536.Pieces.noCircle
#print axioms Inside536.Pieces.advance
#print axioms Inside536.Pieces.sameStep
#print axioms Inside536.Pieces.markedStep
#print axioms Inside536.Pieces.reversalGap
