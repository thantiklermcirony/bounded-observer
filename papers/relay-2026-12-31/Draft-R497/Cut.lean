import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Cut497

theorem split (x y z : ℝ) (h : x ≤ y + (x + z)/8) (hz : z ≤ y+x) :
    x ≤ 3/2*y := by
  linarith

theorem iterate (D : ℕ → ℝ) (e : ℝ) (h0 : D 0 = 0)
    (step : ∀ j, D (j+1) ≤ D j + e) (n : ℕ) : D n ≤ n*e := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Nat.cast_succ]
    linarith [step n]

theorem commute (k r y c loss : ℝ) (kr : 0 ≤ r)
    (ks : y ≤ k) (readout : c ≤ 7*k*r + 2*loss)
    (transfer : loss ≤ 17*y*r) :
    c ≤ 41*k*r := by
  nlinarith [mul_le_mul_of_nonneg_right ks kr]

theorem exclude (k r θ c g : ℝ) (hk : 0 < k) (hr : 0 < r)
    (h : r ≤ θ) (gap : 50*k*θ ≤ g)
    (floor : g ≤ c) (ceiling : c ≤ 41*k*r) : False := by
  nlinarith [mul_le_mul_of_nonneg_left h hk.le]

theorem absorb (u y err : ℝ) (localBound : u*y ≤ u/2*y + err) :
    u*y ≤ 2*err := by
  linarith

theorem endpoint (k C θ x y w : ℝ) (hk : 1 ≤ k) (ht : 0 ≤ θ)
    (first : x ≤ 10*k*θ) (second : y ≤ 10*k*θ)
    (middle : w ≤ (100*k^2+4*C)*θ) :
    x+w+y ≤ (4*C+120*k^2)*θ := by
  have hm := mul_le_mul_of_nonneg_right (show k ≤ k^2 by nlinarith) ht
  linarith

end Cut497

#print axioms Cut497.split
#print axioms Cut497.iterate
#print axioms Cut497.commute
#print axioms Cut497.exclude
#print axioms Cut497.absorb
#print axioms Cut497.endpoint
