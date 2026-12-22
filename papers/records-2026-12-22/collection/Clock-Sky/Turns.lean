import Mathlib

namespace Turns
-- Products in any associative operator algebra. Equality of the two local
-- quarter-turns on a vector is the positive-sector condition.
variable {R M : Type*} [Ring R] [AddCommGroup M] [Module R M]

theorem agree (A B : R) (ha : A * A = -1) (x : M) :
    (- (A * B)) • x = x ↔ A • x = B • x := by
  constructor
  · intro h
    calc
      A • x = A • ((-(A*B)) • x) := by rw [h]
      _ = B • x := by rw [← mul_smul, mul_neg, ← mul_assoc, ha, neg_one_mul, neg_neg]
  · intro h
    rw [neg_smul, mul_smul, ← h, ← mul_smul, ha, neg_one_smul, neg_neg]

theorem chain (A B C : R) (hb : B*B = -1) :
    (-(A*B)) * (-(B*C)) = -(A*C) := by
  rw [neg_mul_neg, mul_assoc, ← mul_assoc B B C, hb, neg_one_mul, mul_neg]

theorem involution (A B : R) (ha : A*A = -1) (hb : B*B = -1) (h : B*A = A*B) :
    (-(A*B)) * (-(A*B)) = 1 := by
  rw [neg_mul_neg, mul_assoc, ← mul_assoc B A B, h, mul_assoc A B B, hb,
    mul_neg_one, mul_neg, ha, neg_neg]

theorem mixedTurn (A B : R) (ha : A*A = -1) (hb : B*B = -1) (h : B*A = A*B) :
    (A + B) * (A + B) + (1+1+1+1) = (1 + A * B) + (1 + A * B) := by
  rw [add_mul, mul_add, mul_add, ha, hb, h]
  abel

theorem defect (a b m : ℝ) :
    (a+b)^2 - (a^2+b^2+2*a*b*m) = 4*a*b*((1-m)/2) := by ring

theorem coherence (c s m : ℝ) (h : c^2+s^2 = 1) :
    c^2 + m*s^2 = 1 - 2*((1-m)/2)*s^2 := by linarith

-- Sharp width from a two-site first layer and at most one step at either end.
theorem span (d w : ℕ) (head : w ≤ 2) (lo hi i j : ℤ)
    (h : hi - lo < (w : ℤ)) (left : lo - (d : ℤ) ≤ i)
    (right : j ≤ hi + d) : j - i < 2 * ((d : ℤ) + 1) := by omega

theorem interval_cost {k : ℕ} (e : Fin k → ℝ) (h : ∀ i, 1/2 ≤ e i) :
    (k : ℝ)/2 ≤ ∑ i, e i := by
  have h' := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  simpa [div_eq_mul_inv] using h'

theorem independent_gain (p : ℕ → ℝ) (h : p 0 = 1)
    (step : ∀ k, p (k+1) = p k / 2) (n : ℕ) : p n = (1/2:ℝ)^n := by
  induction n with
  | zero => simp [h]
  | succ n ih => rw [step, ih, pow_succ]; ring

#print axioms agree
#print axioms chain
#print axioms involution
#print axioms mixedTurn
#print axioms defect
#print axioms coherence
#print axioms span
#print axioms interval_cost
#print axioms independent_gain
end Turns
