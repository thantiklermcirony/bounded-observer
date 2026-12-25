import Tilt
import Mathlib.Tactic.FieldSimp

open Tilt
open scoped RealInnerProductSpace
namespace Front

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Each step updates a weighted norm. The step maps and rates may vary. -/
theorem path (x : ℕ → E) (L : ℕ → Op E) (r : ℕ → ℝ)
    (pos : ∀ j, 0 ≤ r j) (change : ∀ j, x (j+1)=L j (x j))
    (cost : ∀ j, cap (L j) (r j)) (n : ℕ) :
    ‖x n‖ ≤ (∏ j ∈ Finset.range n, r j) * ‖x 0‖ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [change, Finset.prod_range_succ]
    exact (cost n (x n)).trans ((mul_le_mul_of_nonneg_left ih (pos n)).trans_eq (by ring))

theorem detect (x : ℕ → E) (L : ℕ → Op E) (r : ℕ → ℝ)
    (pos : ∀ j, 0 ≤ r j) (change : ∀ j, x (j+1)=L j (x j))
    (cost : ∀ j, cap (L j) (r j)) (n : ℕ)
    {k η : ℝ} (live : 0 ≤ k) (start : ‖x 0‖ ≤ 1)
    (read : η ≤ k * ‖x n‖) :
    η ≤ k*(∏ j ∈ Finset.range n, r j) := by
  have f := path x L r pos change cost n
  have g : 0 ≤ ∏ j ∈ Finset.range n, r j := Finset.prod_nonneg (fun i _ => pos i)
  exact read.trans (mul_le_mul_of_nonneg_left
    (f.trans (mul_le_of_le_one_right g start)) live)

theorem optimize {q p n : ℝ} (d m : ℝ) (qp : 0<q) (pp : 0<p) (nn : 0<n) :
    let t := q*(d-m)/(p*n)
    t*d - (m*t+n*(p/q)*t^2/2)= q*(d-m)^2/(2*p*n) := by
  dsimp
  field_simp
  ring

theorem excludes {b q p n d m : ℝ} (qp : 0<q) (nn : 0<n) (dd : 0<d) (bb : 0 ≤ b)
    (prob : p ≤ 1) (slots : m ≤ d/2)
    (cost : q*(d-m)^2 ≤ 2*p*n*b) :
    q*d^2 ≤ 8*n*b := by
  have h : d^2 ≤ 4*(d-m)^2 := by nlinarith [mul_nonneg dd.le (sub_nonneg.mpr slots)]
  have g := mul_le_mul_of_nonneg_left h qp.le
  have z := mul_le_mul_of_nonneg_right prob (mul_nonneg nn.le bb)
  linarith

theorem productLower (q : ℕ → ℝ) (nonneg : ∀ i, 0 ≤ q i) (valid : ∀ i, q i ≤ 1)
    (n : ℕ) : 1 - (∑ i ∈ Finset.range n, q i) ≤ ∏ i ∈ Finset.range n, (1-q i) := by
  induction n with
  | zero => simp
  | succ n h =>
    rw [Finset.sum_range_succ,Finset.prod_range_succ]
    have g := mul_le_mul_of_nonneg_right h (sub_nonneg.mpr (valid n))
    have z := mul_nonneg (Finset.sum_nonneg (s:=Finset.range n) (fun i _ => nonneg i)) (nonneg n)
    linarith

theorem witnesses (q : ℕ → ℝ) (nonneg : ∀ i, 0 ≤ q i) (valid : ∀ i, q i ≤ 1)
    (n : ℕ) (threshold bias : ℝ) (small : ∀ i < n, q i ≤ threshold)
    (budget : n*threshold ≤ 1-bias) :
    bias ≤ ∏ i ∈ Finset.range n, (1-q i) := by
  have h := Finset.sum_le_sum (s:=Finset.range n) (fun i hi => small i (Finset.mem_range.mp hi))
  simp [nsmul_eq_mul] at h
  exact le_trans (by linarith) (productLower q nonneg valid n)

end Front
#print axioms Front.path
#print axioms Front.detect
#print axioms Front.optimize
#print axioms Front.excludes
#print axioms Front.productLower
#print axioms Front.witnesses
