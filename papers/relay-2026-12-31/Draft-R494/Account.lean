import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Account494

theorem chain (w d t : ℕ → ℝ)
    (tail : ∀ j, d j + t (j+1)*w (j+1) ≤ t j*w j) (n : ℕ) :
    (∑ j ∈ Finset.range n, d j) + t n*w n ≤ t 0*w 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [tail n]

theorem upper (w d v r f next B : ℝ) (hw : 0 ≤ w)
    (one : d ≤ w*f) (step : next = w*r) (control : f+r*v ≤ B) :
    d + v*next ≤ B*w := by
  rw [step]
  nlinarith [mul_le_mul_of_nonneg_left control hw]

theorem attain (w v r f B : ℝ) (control : f+r*v=B) :
    w*f+v*(w*r)=B*w := by
  rw [← control]
  ring

theorem reserve (v w b d r : ℝ) (hb : 0 ≤ b) (keep : r ≤ w)
    (terminal : d+b*w ≤ v) : d ≤ v-b*r := by
  linarith [mul_le_mul_of_nonneg_left keep hb]

theorem squareBudget (d w : ℕ → ℝ) (hw : w 0 = 1)
    (step : ∀ i, (d i)^2 + (w (i+1))^2 ≤ (w i)^2) (n : ℕ) :
    (∑ i ∈ Finset.range n, (d i)^2)+(w n)^2 ≤ 1 := by
  induction n with
  | zero => simp [hw]
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [step n]

theorem trials (d w : ℕ → ℝ) (hw : w 0 = 1)
    (step : ∀ i, (d i)^2 + (w (i+1))^2 ≤ (w i)^2) (n : ℕ) :
    (∑ i ∈ Finset.range n, d i)^2 ≤ n*(1-(w n)^2) := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.range n) (fun _ => (1 : ℝ)) d
  simp only [one_mul, one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h
  exact h.trans (mul_le_mul_of_nonneg_left (by linarith [squareBudget d w hw step n]) (Nat.cast_nonneg n))

end Account494

#print axioms Account494.chain
#print axioms Account494.upper
#print axioms Account494.attain
#print axioms Account494.reserve
#print axioms Account494.squareBudget
#print axioms Account494.trials
