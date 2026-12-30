import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Occupation constraints and the cost of a phase reference. -/
namespace Levels414

theorem collision (M n a b c a' b' c' : ℕ)
    (gap : 2 ≤ M) (size : n ≤ M)
    (one : a+b+c = n) (two : a'+b'+c' = n)
    (same : b+M*c = b'+M*c') (order : c < c') :
    n = M ∧ a = 0 ∧ b = M ∧ c = 0 ∧ a' = M-1 ∧ b' = 0 ∧ c' = 1 := by
  have h := Nat.mul_le_mul_left M (show c+1 ≤ c' from order)
  rw [Nat.mul_add, Nat.mul_one] at h
  have z : c = 0 := by omega
  rw [z, Nat.mul_zero] at same
  have u : c' ≤ 1 := by
    by_contra! gt
    have := Nat.mul_le_mul_left M (show 2 ≤ c' from gt)
    omega
  omega

theorem noSignalBefore (M n a b c a' b' c' : ℕ)
    (gap : 2 ≤ M) (size : n < M)
    (one : a+b+c = n) (two : a'+b'+c' = n)
    (same : b+M*c = b'+M*c') :
    a=a' ∧ b=b' ∧ c=c' := by
  rcases lt_trichotomy c c' with h|h|h
  · have := (collision M n a b c a' b' c' gap (Nat.le_of_lt size) one two same h).1
    omega
  · subst c'
    omega
  · have := (collision M n a' b' c' a b c gap (Nat.le_of_lt size) two one same.symm h).1
    omega

theorem gapWitness (M : ℕ) (gap : 2 ≤ M) :
    (M-1)+0+1 = M ∧ 0+M*1 = M+M*0 := by
  simp only [Nat.add_zero,Nat.mul_zero,Nat.mul_one]
  omega

/-- In a sector, count overlap in both directions across the parity split. -/
theorem sector (p q a b : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ap : a ≤ p) (aq : a ≤ q) (bp : b ≤ p) (bq : b ≤ q) :
    a+b ≤ 2*Real.sqrt (p*q) := by
  have root := Real.sq_sqrt (mul_nonneg hp hq)
  have nn := Real.sqrt_nonneg (p*q)
  rcases le_total p q with h|h
  · have u : p ≤ Real.sqrt (p*q) := by
      by_contra! z
      nlinarith [mul_nonneg hp (sub_nonneg.mpr h)]
    linarith
  · have u : q ≤ Real.sqrt (p*q) := by
      by_contra! z
      nlinarith [mul_nonneg hq (sub_nonneg.mpr h)]
    linarith

theorem sufficientHalf (m n contrast : ℝ) (hn : 0 < n+1)
    (cost : 6*m^2 ≤ n+1)
    (lower : 1 - m*Real.sqrt (3/(2*(n+1))) ≤ contrast) :
    1/2 ≤ contrast := by
  have den : 0 < 2*(n+1) := by linarith
  have sq := Real.sq_sqrt (div_nonneg (by norm_num : (0:ℝ) ≤ 3) den.le)
  have a : m^2 * (3/(2*(n+1))) ≤ 1/4 := by
    rw [← mul_div_assoc, div_le_iff₀ den]
    linarith
  rw [← sq, ← mul_pow] at a
  nlinarith

end Levels414

#print axioms Levels414.collision
#print axioms Levels414.noSignalBefore
#print axioms Levels414.gapWitness
#print axioms Levels414.sector
#print axioms Levels414.sufficientHalf
