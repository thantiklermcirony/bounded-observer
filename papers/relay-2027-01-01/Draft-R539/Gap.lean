import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside539.Gap
open Finset

theorem carry {I J : Type*} [Fintype I]
    (before : I → ℤ) (after : J → ℤ) (T : J → I → ℂ) (x : I → ℂ)
    (d s : ℤ) (mode : ∀ i, before i ≠ d → x i = 0)
    (allowed : ∀ j i, after j ≠ before i+s → T j i = 0) :
    ∀ j, after j ≠ d+s → ∑ i, T j i*x i = 0 := by
  intro j hj
  apply sum_eq_zero
  intro i _
  by_cases h : before i = d
  · rw [allowed j i (by rw [h]; exact hj),zero_mul]
  · rw [mode i h,mul_zero]

theorem cut {I : Type*} [Fintype I] (charge : I → ℤ)
    (past future : I → I → ℂ) (d : ℤ)
    (mode : ∀ i j, charge i-charge j ≠ d → past i j = 0)
    (absent : ∀ i j, charge i-charge j ≠ d) :
    ∑ i, ∑ j, future i j * past i j = 0 := by
  apply sum_eq_zero
  intro i _
  apply sum_eq_zero
  intro j _
  rw [mode i j (absent i j),mul_zero]

theorem sameExhaust (r₁ r₀ t₁ t₀ b₁ b₀ d : ℤ)
    (old : r₁-r₀ = d) (new : t₁-t₀ = d+(b₁-b₀)) :
    r₁+b₁-t₁ = r₀+b₀-t₀ := by omega

theorem crossing (b D h : ℕ) (hb : 0 < b) (hd : 0 < D) (pos : 0 < h) (bound : h < b+D) :
    ∃ i, i < b ∧ b ≤ i+h ∧ i+h < b+D := by
  exact ⟨b-h, by omega, by omega, by omega⟩

theorem record (b D : ℕ) (a : ℕ → ℕ → ℂ) (hb : 0 < b) (hd : 0 < D)
    (orbit : ∀ i h, a i (i+h) = a 0 h)
    (status : ∀ i j, i < b → b ≤ j → j < b+D → a i j = 0) :
    ∀ i j, i < j → j < b+D → a i j = 0 := by
  intro i j lt top
  obtain ⟨k,hk,lo,hi⟩ := crossing b D (j-i) hb hd (by omega) (by omega)
  have v := orbit i (j-i)
  rw [Nat.add_sub_of_le lt.le] at v
  rw [v,← orbit k (j-i)]
  exact status k _ hk lo hi

theorem repeated (p : ℝ) (cap : p ≤ 1) (n : ℕ) :
    1-(1-p)^n ≤ (n:ℝ)*p := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,Nat.cast_succ]
    nlinarith only [ih, mul_nonneg (show 0 ≤ (n:ℝ) by exact_mod_cast Nat.zero_le n)
      (sq_nonneg p), mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr cap)]

theorem ladder (i r : ℤ) (S : ℤ → Prop)
    (missing : ∀ q, S q → S (q+1) → S (q+2) → False)
    (low : S (i-r)) (middle : S (i+1-r)) (high : S (i+2-r)) : False := by
  apply missing (i-r) low
  · convert middle using 1
    omega
  · convert high using 1
    omega

theorem split (x y p q : ℝ) (first : x^2 ≤ p) (second : y^2 ≤ q)
    (disjoint : p+q ≤ 1) : (x+y)^2 ≤ 2 := by
  nlinarith only [first, second, disjoint, sq_nonneg (x-y)]

theorem orderGap (x y : ℝ) (splitBound : (x+y)^2 ≤ 2) :
    (x+y)/16 < 1/8 := by
  nlinarith only [splitBound, sq_nonneg (x+y-2)]

end Inside539.Gap

#print axioms Inside539.Gap.carry
#print axioms Inside539.Gap.cut
#print axioms Inside539.Gap.sameExhaust
#print axioms Inside539.Gap.crossing
#print axioms Inside539.Gap.record
#print axioms Inside539.Gap.repeated

#print axioms Inside539.Gap.ladder
#print axioms Inside539.Gap.split
#print axioms Inside539.Gap.orderGap
