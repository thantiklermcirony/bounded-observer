import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A visit with unknown time. The p and b lists are the launch weights and
    the squared busy projections of the occupied energy directions. -/
namespace Visit415

theorem residual (p b d : ℝ) :
    b * (d^2*p*b - 2*d*p + (1-b+p)) =
    p*(d*b-1)^2+(b-p)*(1-b) := by ring

theorem scalar (p b d : ℝ) (p0 : 0 ≤ p) (pb : p ≤ b) (b1 : b ≤ 1) :
    2*d*p ≤ d^2*(p*b) + (1-b+p) := by
  rcases (p0.trans pb).eq_or_lt with hz | hb
  · have hp : p = 0 := by linarith
    rw [hp]
    linarith
  have h := residual p b d
  have hn : 0 ≤ p*(d*b-1)^2+(b-p)*(1-b) :=
    add_nonneg (mul_nonneg p0 (sq_nonneg _))
      (mul_nonneg (sub_nonneg.mpr pb) (sub_nonneg.mpr b1))
  rw [← h] at hn
  have ht := nonneg_of_mul_nonneg_right hn hb
  linarith

theorem visitBound {ι : Type*} [Fintype ι] (p b : ι → ℝ) (r : ℝ)
    (r0 : 0 ≤ r)
    (hp : ∀ i, 0 ≤ p i) (pb : ∀ i, p i ≤ b i) (hb : ∀ i, b i ≤ 1)
    (total : ∑ i, p i = 1) (space : ∑ i, (1-b i) ≤ r) :
    ∑ i, p i*(1-b i) ≤ r/(r+1) := by
  have h := Finset.sum_le_sum (s := Finset.univ)
    (fun i _ => scalar (p i) (b i) (r+1) (hp i) (pb i) (hb i))
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, total] at h
  simp only [mul_sub, mul_one, Finset.sum_sub_distrib, total]
  have pos : 0 < r+1 := by linarith
  rw [le_div_iff₀ pos]
  apply le_of_mul_le_mul_right _ pos
  linarith

end Visit415

#print axioms Visit415.residual
#print axioms Visit415.scalar
#print axioms Visit415.visitBound
