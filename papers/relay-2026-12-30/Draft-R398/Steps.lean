import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Linarith

/-! R398. Support in a transition graph and the vanishing operator moments.
All hypotheses here are algebraic. V is the half tick and J its inverse.
For projections, the reverse-side support condition is the adjoint of
the forward-side condition. The spectral argument is separate. -/
namespace Steps398

variable {R : Type*} [Ring R]

theorem through (P X F Y : R) (h : P * X * F = 0) (hy : F * Y = Y) :
    P * X * Y = 0 := by
  calc
    _ = P * X * (F * Y) := by rw [hy]
    _ = _ := by rw [← mul_assoc, h, zero_mul]

theorem between (Q B X A Y : R) (hb : Q * B = Q)
    (ha : A * Y = Y) (h : B * X * A = 0) : Q * X * Y = 0 := by
  have hz := through B X A Y h ha
  calc
    _ = Q * B * X * Y := by rw [hb]
    _ = _ := by rw [mul_assoc Q B, mul_assoc Q, hz, mul_zero]

theorem evenMoment (P H F V : R) (r k : ℕ)
    (h : P * H^r * F = 0)
    (ht : F * (V^(2*k) * P) = V^(2*k) * P) :
    P * H^r * (V^(2*k) * P) = 0 :=
  through P (H^r) F _ h ht

theorem oddMoment (P H A B V J : R) (r k : ℕ)
    (hinv : J * V = 1) (hc : Commute J H)
    (hb : P * J * B = P * J) (h : B * H^r * A = 0)
    (ht : A * (V^(2*k+2) * P) = V^(2*k+2) * P) :
    P * H^r * (V^(2*k+1) * P) = 0 := by
  have e := between (P * J) B (H^r) A _ hb ht h
  have q : J * V^(2*k+2) = V^(2*k+1) := by
    rw [pow_succ' V (2*k+1), ← mul_assoc, hinv, one_mul]
  rw [mul_assoc P J, (hc.pow_right r).eq, ← mul_assoc P, mul_assoc,
      ← mul_assoc J, q] at e
  exact e

theorem markOrthogonal (P F V : R) (h : P * F = 0)
    (ht : F * (V * P) = V * P) : P * (V * P) = 0 := by
  have z : P * 1 * F = 0 := by rwa [mul_one]
  simpa using through P 1 F (V*P) z ht

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem stepSupport (X : Matrix ι ι R) (height : ι → ℕ)
    (h : ∀ i j, height i + 1 < height j → X i j = 0)
    (r : ℕ) (i j : ι) (hd : height i + r < height j) :
    (X^r) i j = 0 := by
  induction r generalizing j with
  | zero =>
    have hn : i ≠ j := by
      intro he
      subst j
      omega
    simp [hn]
  | succ r ih =>
    rw [pow_succ, Matrix.mul_apply]
    apply Finset.sum_eq_zero
    intro k _
    by_cases high : height i + r < height k
    · rw [ih k high, zero_mul]
    · have gap : height k + 1 < height j := by omega
      rw [h k j gap, mul_zero]

theorem lineDistance (X : Matrix ι ι R) (height : ι → ℕ)
    (h : ∀ i j, height i + 1 < height j → X i j = 0)
    (m r : ℕ) (i j : ι) (start : height i = 0) (finish : m ≤ height j)
    (hr : r < m) : (X^r) i j = 0 := by
  apply stepSupport X height h
  omega

end Steps398

#print axioms Steps398.through
#print axioms Steps398.between
#print axioms Steps398.evenMoment
#print axioms Steps398.oddMoment
#print axioms Steps398.markOrthogonal
#print axioms Steps398.stepSupport
#print axioms Steps398.lineDistance
