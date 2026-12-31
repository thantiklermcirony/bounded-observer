import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Forecast487

def A (c : ℝ) := 8*c+12*c^2
def B (c : ℝ) := 16*c*(1+c)^2
def r (c x : ℝ) :=
  1 - (8*x^4 - 8*x^2 + 1) - A c * (1 - (2*x^2-1)) + B c * (1-x)

theorem factor (c x : ℝ) :
    r c x = 8*(1-x)*(x-c)^2*(1+x+2*c) := by
  unfold r A B
  ring

theorem bounds (c x : ℝ) (hc : 1/3 ≤ c) (lo : -1 ≤ x) (hi : x ≤ 1) :
    0 ≤ r c x ∧ r c x ≤ 2*B c := by
  constructor
  · rw [factor]
    exact mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) (by linarith))
      (sq_nonneg _)) (by linarith)
  · have b : 0 ≤ B c := mul_nonneg (by linarith) (sq_nonneg _)
    have z : 0 ≤ 2*A c - 8*x^2 := by
      unfold A
      nlinarith [mul_nonneg (show 0 ≤ 1-x by linarith) (show 0 ≤ 1+x by linarith),
        sq_nonneg (c-1/3)]
    have e : 2*B c - r c x = (1+x)*(B c + (1-x)*(2*A c - 8*x^2)) := by
      unfold r
      ring
    apply sub_nonneg.mp
    rw [e]
    exact mul_nonneg (by linarith) (add_nonneg b (mul_nonneg (by linarith) z))

variable {I : Type} [Fintype I]

theorem forecast (c y0 y1 y2 y4 : ℝ) (hc : 1/3 ≤ c)
    (x u v : I → ℝ) (lo : ∀ i, -1 ≤ x i) (hi : ∀ i, x i ≤ 1)
    (pu : ∀ i, 0 ≤ u i) (pv : ∀ i, 0 ≤ v i) (mass : ∑ i, v i = y0 / 2)
    (first : ∑ i, (u i-v i)*(1-x i) = y1-y0)
    (second : ∑ i, (u i-v i)*(1-(2*(x i)^2-1)) = y2-y0)
    (fourth : ∑ i, (u i-v i)*(1-(8*(x i)^4-8*(x i)^2+1)) = y4-y0) :
    y0 + A c * (y2-y0) - B c*y1 ≤ y4 := by
  have h : 0 ≤ ∑ i, ((u i-v i)*r c (x i) + 2*B c*v i) := by
    apply Finset.sum_nonneg
    intro i _
    obtain ⟨a,b⟩ := bounds c (x i) hc (lo i) (hi i)
    nlinarith [mul_nonneg (pu i) a, mul_nonneg (pv i) (sub_nonneg.mpr b)]
  have e (i : I) : (u i-v i)*r c (x i) =
      (u i-v i)*(1-(8*(x i)^4-8*(x i)^2+1)) -
      A c*((u i-v i)*(1-(2*(x i)^2-1))) + B c*((u i-v i)*(1-x i)) := by
    unfold r
    ring
  simp only [e, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    first, second, fourth, mass] at h
  linarith

theorem roots (c x : ℝ) (hc : 1/3 ≤ c) (lo : -1 ≤ x) (z : r c x = 0) :
    x = 1 ∨ x = c := by
  rw [factor] at z
  have h := (mul_eq_zero.mp z).resolve_right (by linarith)
  rcases mul_eq_zero.mp h with h|h
  · left; linarith
  · right; nlinarith

def K (c : ℝ) := 4*c*(3+4*c)
def q (c x : ℝ) := 8*x^3 - (4+2*A c)*x + B c
def d (c x l : ℝ) := 2*B c - r c x - 2*K c*x - 2*l
def t (c x : ℝ) := 8*(x^2+c*x+c^2) - (4+2*A c)

theorem division (c x : ℝ) : q c x - K c = (x-c)*t c x := by
  unfold q K B t
  unfold A
  ring

theorem residue (c x l : ℝ) (hl : (16*c^2+8*c-l)*(1+c) = 1) :
    8*(1+x+2*c)*d c x l =
      (1+x)*(t c x)^2 + 16*c*(K c-l)*(1-x) := by
  unfold d r t K
  unfold A B
  linear_combination 16*(1+x)*hl

theorem penalty (c x l : ℝ) (hc : 1/3 ≤ c) (lo : -1 ≤ x) (hi : x ≤ 1)
    (hl : (16*c^2+8*c-l)*(1+c) = 1) :
    0 ≤ d c x l ∧ (1-x^2)*(q c x-K c)^2 ≤ r c x*d c x l := by
  have g : 0 ≤ K c-l := by
    have pos : 0 ≤ 16*c^2+8*c-l := by
      by_contra! h
      have hn := mul_neg_of_neg_of_pos h (show 0 < 1+c by linarith)
      linarith
    unfold K
    linarith
  have h := residue c x l hl
  have j : 0 ≤ 16*c*(K c-l)*(1-x) := mul_nonneg
    (mul_nonneg (by linarith) g) (by linarith)
  constructor
  · have a := mul_nonneg (show 0 ≤ 1+x by linarith) (sq_nonneg (t c x))
    by_contra! hneg
    have hn := mul_neg_of_pos_of_neg (show 0 < 8*(1+x+2*c) by linarith) hneg
    linarith
  · rw [division,factor]
    have b : (1+x)*t c x^2 ≤ 8*(1+x+2*c)*d c x l := by linarith
    have a := mul_le_mul_of_nonneg_left b
      (mul_nonneg (show 0 ≤ 1-x by linarith) (sq_nonneg (x-c)))
    convert a using 1 <;> ring


end Forecast487

#print axioms Forecast487.division
#print axioms Forecast487.residue
#print axioms Forecast487.penalty
#print axioms Forecast487.factor
#print axioms Forecast487.bounds
#print axioms Forecast487.forecast
#print axioms Forecast487.roots
