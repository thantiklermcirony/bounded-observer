import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace RelayGap
noncomputable section

/-- Consecutive tail determinants for tridiagonal hopping with nonzero links. -/
theorem adjacentMinor (p a w : ℕ → ℝ)
    (base : p 0 = 1)
    (hop : ∀ i, w i ≠ 0)
    (step : ∀ i, p (i+2) = a i*p (i+1) - (w i)^2*p i)
    (n : ℕ) : ¬ (p n = 0 ∧ p (n+1) = 0) := by
  induction n with
  | zero =>
    intro h
    linarith [h.1]
  | succ n ih =>
    rintro ⟨h, k⟩
    have hx : p (n+2) = 0 := k
    rw [step n, h, mul_zero, zero_sub, neg_eq_zero] at hx
    exact ih ⟨(mul_eq_zero.mp hx).resolve_left (pow_ne_zero 2 (hop n)),h⟩

/-- A root of the whole determinant cannot be a root of the first minor. -/
theorem onePort (p a w : ℕ → ℝ)
    (base : p 0 = 1) (hop : ∀ i, w i ≠ 0)
    (step : ∀ i, p (i+2) = a i*p (i+1) - (w i)^2*p i)
    (n : ℕ) (root : p (n+1) = 0) : p n ≠ 0 := by
  intro h
  exact adjacentMinor p a w base hop step n ⟨h,root⟩

/-- A shift on the entering site subtracts delta times the minor. -/
theorem twoPorts (p a w : ℕ → ℝ)
    (base : p 0 = 1) (hop : ∀ i, w i ≠ 0)
    (step : ∀ i, p (i+2) = a i*p (i+1) - (w i)^2*p i)
    (n : ℕ) (root : p (n+1) = 0) (δ : ℝ) :
    p (n+1) - δ*p n = 0 ↔ δ = 0 := by
  have h := onePort p a w base hop step n root
  rw [root,zero_sub,neg_eq_zero,mul_eq_zero,or_iff_left h]

/-- Squared real quadratures of amplitudes in the two parity sectors. -/
theorem signedContrast (x y v w : ℝ) :
    ((x+v)^2+(y+w)^2)/4 - ((x-v)^2+(y-w)^2)/4 = x*v+y*w := by ring

theorem bothRates (x y v w : ℝ) :
    ((x+v)^2+(y+w)^2)/4 + ((x-v)^2+(y-w)^2)/4 = (x^2+y^2+v^2+w^2)/2 := by ring

theorem chanceAfterDelay (good bad : ℝ) (mass : 0 < good+bad)
    (washed : good-bad=0) : good/(good+bad) = 1/2 := by
  rw [div_eq_div_iff mass.ne' (by norm_num : (2:ℝ) ≠ 0)]
  linarith

/-- Late failures of the second inspection plus those of the first. -/
theorem twoLookCost (a b : ℝ) :
    (a+b)^2 ≤ 2*(a^2+b^2) := by nlinarith [sq_nonneg (a-b)]

/-- An endpoint plus m-1 interior slots in an averaged uniform path. -/
theorem waitingCost (n m : ℝ) (h : 0 < n) :
    3/(2*n)+(m-1)/n=(m+1/2)/n := by
  field_simp
  ring

end
end RelayGap

#print axioms RelayGap.adjacentMinor
#print axioms RelayGap.onePort
#print axioms RelayGap.twoPorts
#print axioms RelayGap.signedContrast
#print axioms RelayGap.bothRates
#print axioms RelayGap.chanceAfterDelay
#print axioms RelayGap.twoLookCost
#print axioms RelayGap.waitingCost
