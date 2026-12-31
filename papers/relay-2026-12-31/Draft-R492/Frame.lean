import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Frame492

theorem diagonal (p q d : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (diff : d=p-q) :
    d^2 ≤ |d*(p+q)| := by
  rcases le_total 0 d with h|h
  · exact le_trans (by nlinarith [mul_nonneg h hq]) (le_abs_self (d*(p+q)))
  · exact le_trans (by nlinarith [mul_nonneg (neg_nonneg.mpr h) hp])
      (neg_le_abs (d*(p+q)))

theorem gram {I : Type} (s : Finset I) (p q d : I → ℝ) (u : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (diff : ∀ i ∈ s, d i = p i-q i)
    (trace : (∑ i ∈ s, |d i*(p i+q i)|) ≤ u) :
    (∑ i ∈ s, (d i)^2) ≤ u := by
  exact (Finset.sum_le_sum (fun i hi =>
    diagonal _ _ _ (hp i hi) (hq i hi) (diff i hi))).trans trace

theorem bin (x d q r c : ℝ) (pos : 0 ≤ c)
    (node : d^2 ≤ q*r) (tay : |x| ≤ c*d^2) :
    |x| ≤ c*q*r := by
  nlinarith [mul_le_mul_of_nonneg_left node pos]

theorem statistics {I : Type} (s : Finset I) (p q d : I → ℝ) (B : ℝ)
    (hp : (∑ i ∈ s, (p i)^2) ≤ 1) (hq : (∑ i ∈ s, (q i)^2) ≤ 1)
    (hd : (∑ i ∈ s, (d i)^2) ≤ B) :
    ((∑ i ∈ s, (p i+q i)*d i)/2)^2 ≤ B := by
  have h : (∑ i ∈ s, (p i+q i)^2) ≤ 4 := by
    calc
      _ ≤ ∑ i ∈ s, ((p i)^2+(p i)^2+((q i)^2+(q i)^2)) := by
        apply Finset.sum_le_sum
        intro i _
        nlinarith [sq_nonneg (p i-q i)]
      _ ≤ 4 := by simp only [Finset.sum_add_distrib]; linarith
  have hn : 0 ≤ (∑ i ∈ s, (d i)^2) := Finset.sum_nonneg (fun i _ => sq_nonneg _)
  nlinarith [Finset.sum_mul_sq_le_sq_mul_sq s (fun i => p i + q i) d,
    mul_le_mul_of_nonneg_right h hn]

theorem fourth (s c d e : ℝ) (norm : s^2+c^2=1)
    (gap : 2*d^2=s^2) (loss : 8*e=(1-c)^2) :
    d^2+4*e=1-c := by
  nlinarith

end Frame492

#print axioms Frame492.diagonal
#print axioms Frame492.gram
#print axioms Frame492.bin
#print axioms Frame492.statistics
#print axioms Frame492.fourth
