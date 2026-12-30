import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Timing and two conditional probabilities.
    The input is a row bound and a spectral expansion. -/
namespace Record415

theorem spectralFloor {ι : Type*} [Fintype ι] (w g : ι → ℝ) (k : ℝ)
    (weights : ∀ i, 0 ≤ w i) (floor : ∀ i, k ≤ g i) :
    k * (∑ i, w i) ≤ ∑ i, w i*g i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ =>
    (mul_comm k (w i)).le.trans (mul_le_mul_of_nonneg_left (floor i) (weights i))

theorem exactBudget (p q u v c k : ℝ) :
    (1-k)*p*q*(p+q)-c*(p+q)^2 =
      (q^2*u+p^2*v-2*p*q*c-k*(p*q*(p+q)))+
      q^2*(p-u-c)+p^2*(q-v-c) := by ring

theorem recordBound {ι : Type*} [Fintype ι] (w g : ι → ℝ) (p q u v c k : ℝ)
    (hp : 0 < p) (hq : 0 < q)
    (row : u+c ≤ p) (col : v+c ≤ q)
    (weights : ∀ i, 0 ≤ w i) (floor : ∀ i, k ≤ g i)
    (mass : ∑ i, w i = p*q*(p+q))
    (expansion : ∑ i, w i*g i = q^2*u+p^2*v-2*p*q*c) :
    c/p+c/q ≤ 1-k := by
  have h := spectralFloor w g k weights floor
  rw [mass, expansion] at h
  have hb := add_nonneg (add_nonneg (sub_nonneg.mpr h)
    (mul_nonneg (sq_nonneg q) (show 0 ≤ p-u-c by linarith)))
    (mul_nonneg (sq_nonneg p) (show 0 ≤ q-v-c by linarith))
  rw [← exactBudget] at hb
  have hm : c*(p+q) ≤ (1-k)*p*q := by
    apply le_of_mul_le_mul_right _ (add_pos hp hq)
    linarith
  field_simp
  linarith

theorem biasedClock (p q u v c d k : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (row : u+c ≤ p) (col : v+c ≤ q)
    (spectral : k*(p*q*(p+q)) ≤ q^2*u+p^2*v-p*q*(c+d)) :
    3*(c/p+c/q) ≤ 4*(1-k) := by
  have h1 := mul_le_mul_of_nonneg_left row (sq_nonneg q)
  have h2 := mul_le_mul_of_nonneg_left col (sq_nonneg p)
  have h3 := mul_nonneg (mul_nonneg hp.le hq.le) hd
  have h4 := mul_nonneg hc (sq_nonneg (p-q))
  have h : 3*c*(p+q) ≤ 4*(1-k)*p*q := by
    apply le_of_mul_le_mul_right _ (add_pos hp hq)
    linarith
  field_simp
  linarith

end Record415

#print axioms Record415.spectralFloor
#print axioms Record415.exactBudget
#print axioms Record415.recordBound
#print axioms Record415.biasedClock
